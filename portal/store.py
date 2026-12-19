"""Persistent branding and one-time owner bootstrap for a single installation."""
import json
import sqlite3
import secrets
import hashlib
import hmac
import time
from contextlib import closing
from branding import validate

class Store:
    def __init__(self, path):
        self.path = path
        with closing(self.connect()) as db, db:
            db.execute("CREATE TABLE IF NOT EXISTS owner (id INTEGER PRIMARY KEY CHECK(id=1), username TEXT NOT NULL, salt BLOB NOT NULL, digest BLOB NOT NULL)")
            db.execute("CREATE TABLE IF NOT EXISTS branding (id INTEGER PRIMARY KEY CHECK(id=1), profile TEXT NOT NULL)")

            db.execute("CREATE TABLE IF NOT EXISTS sessions (token TEXT PRIMARY KEY, expires INTEGER NOT NULL)")
            db.execute("CREATE TABLE IF NOT EXISTS login_attempts (id INTEGER PRIMARY KEY CHECK(id=1), window INTEGER NOT NULL, attempts INTEGER NOT NULL)")

    def reserve_login(self, now=None):
        now = int(time.time() if now is None else now)
        with closing(self.connect()) as db, db:
            db.execute("BEGIN IMMEDIATE")
            row = db.execute("SELECT window, attempts FROM login_attempts WHERE id=1").fetchone()
            start, count = row if row and now < row[0]+60 else (now, 0)
            if count >= 10:
                return False
            db.execute("INSERT OR REPLACE INTO login_attempts VALUES (1, ?, ?)", (start, count+1))
            return True

    def new_session(self):
        token = secrets.token_urlsafe(32)
        now = int(time.time())
        with closing(self.connect()) as db, db:
            db.execute("DELETE FROM sessions WHERE expires <= ?", (now,))
            db.execute("INSERT INTO sessions VALUES (?, ?)", (hashlib.sha256(token.encode()).hexdigest(), now+28800))
        return token

    def session_valid(self, token):
        if not isinstance(token, str):
            return False
        with closing(self.connect()) as db:
            return db.execute("SELECT 1 FROM sessions WHERE token=? AND expires>?", (hashlib.sha256(token.encode()).hexdigest(), int(time.time()))).fetchone() is not None

    def revoke_session(self, token):
        if isinstance(token, str):
            with closing(self.connect()) as db, db:
                db.execute("DELETE FROM sessions WHERE token=?", (hashlib.sha256(token.encode()).hexdigest(),))

    def connect(self):
        return sqlite3.connect(self.path, timeout=10)

    @staticmethod
    def digest(password, salt):
        return hashlib.scrypt(password.encode(), salt=salt, n=32768, r=8, p=1, maxmem=64*1024*1024)

    def bootstrap(self, username, password):
        if not isinstance(username, str) or not 1 <= len(username.strip()) <= 100 or not isinstance(password, str) or not 12 <= len(password) <= 256:
            raise ValueError("Invalid owner credentials")
        salt = secrets.token_bytes(32)
        digest = self.digest(password, salt)
        with closing(self.connect()) as db, db:
            cursor = db.execute("INSERT OR IGNORE INTO owner VALUES (1, ?, ?, ?)", (username.strip(), salt, digest))
            return cursor.rowcount == 1

    def authenticate(self, username, password):
        if not isinstance(password, str) or len(password) > 256:
            return False
        with closing(self.connect()) as db:
            row = db.execute("SELECT username, salt, digest FROM owner WHERE id=1").fetchone()
        if row is None:
            return False
        return hmac.compare_digest(self.digest(password, row[1]), row[2]) and username == row[0]

    def save_branding(self, profile):
        validate(profile)
        with closing(self.connect()) as db, db:
            db.execute("INSERT INTO branding VALUES (1, ?) ON CONFLICT(id) DO UPDATE SET profile=excluded.profile", (json.dumps(profile),))

    def load_branding(self):
        with closing(self.connect()) as db:
            row = db.execute("SELECT profile FROM branding WHERE id=1").fetchone()
        return validate(json.loads(row[0])) if row else None
