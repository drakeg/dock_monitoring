import json
import secrets
import os
from pathlib import Path
from flask import Flask, request, session, redirect, url_for, render_template, abort
from store import Store
from monitoring import snapshot

def create_app(database=None, secret=None):
    app = Flask(__name__)
    database = database or "/data/portal.db"
    if secret is None:
        path = Path(database).with_suffix(".secret")
        try:
            fd = os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
            with os.fdopen(fd, "w") as f:
                f.write(secrets.token_hex(32))
        except FileExistsError:
            pass
        secret = path.read_text()
    app.config.update(SECRET_KEY=secret, SESSION_COOKIE_HTTPONLY=True,
                      SESSION_COOKIE_SAMESITE="Strict", SESSION_COOKIE_SECURE=True,
                      MAX_CONTENT_LENGTH=16384)
    store = Store(database)
    default = dict(companyName="Infrastructure", productName="Management Portal",
                   primaryColor="#234B70", accentColor="#159A80", supportEmail="support@example.invalid")

    @app.before_request
    def csrf():
        if request.method == "POST":
            if not session.get("csrf") or not secrets.compare_digest(session["csrf"], request.form.get("csrf", "")):
                abort(400)

    def page(view, **kwargs):
        session.setdefault("csrf", secrets.token_hex(32))
        return render_template("portal.html", view=view, brand=store.load_branding() or default, **kwargs)

    @app.route("/login", methods=["GET", "POST"])
    def login():
        if request.method == "POST":
            if not store.reserve_login():
                return page("login", error="Too many attempts. Try again in one minute."), 429, {"Retry-After": "60"}
            if store.authenticate(request.form.get("username"), request.form.get("password")):
                store.revoke_session(session.get("owner"))
                session.clear()
                session["owner"] = store.new_session()
                return redirect(url_for("dashboard"))
            return page("login", error="Invalid credentials"), 401
        return page("login")

    @app.get("/")
    def dashboard():
        if not store.session_valid(session.get("owner")):
            return redirect(url_for("login"))
        return page("dashboard", metrics=snapshot())

    @app.route("/branding", methods=["GET", "POST"])
    def branding():
        if not store.session_valid(session.get("owner")):
            abort(403)
        if request.method == "POST":
            try:
                store.save_branding({key: request.form.get(key) for key in default})
            except ValueError:
                return page("branding", error="Invalid branding settings"), 400
            return redirect(url_for("branding"))
        return page("branding")

    @app.post("/logout")
    def logout():
        store.revoke_session(session.get("owner"))
        session.clear()
        return redirect(url_for("login"))

    @app.get("/healthz")
    def health():
        return {"status": "ok"}

    return app
