"""Persistent branding and one-time owner bootstrap for a single installation."""
import json
import sqlite3
import secrets
import hashlib
import hmac
from contextlib import closing
from branding import validate

class Store:
    def __init__(self, path):
        self.path = path
        with closing(self.connect()) as db, db:
            db.execute("CREATE TABLE IF NOT EXISTS owner (id INTEGER PRIMARY KEY CHECK(id=1), username TEXT NOT NULL, salt BLOB NOT NULL, digest BLOB NOT NULL)")
            db.execute("CREATE TABLE IF NOT EXISTS branding (id INTEGER PRIMARY KEY CHECK(id=1), profile TEXT NOT NULL)")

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
