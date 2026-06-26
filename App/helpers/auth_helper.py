"""
helpers/auth_helper.py
Fungsi bantu untuk autentikasi: hash password, verifikasi, dan decorator login_required.
"""

import bcrypt
from functools import wraps
from flask import session, redirect, url_for, flash


def hash_password(password: str) -> str:
    """Hash password menggunakan bcrypt sebelum disimpan ke database."""
    return bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")


def check_password(password: str, hashed: str) -> bool:
    """Verifikasi password plaintext terhadap hash di database."""
    return bcrypt.checkpw(password.encode("utf-8"), hashed.encode("utf-8"))


def login_required(f):
    """
    Decorator untuk melindungi route yang membutuhkan login.
    Gunakan di atas fungsi route:

        @app.route("/konsultasi")
        @login_required
        def konsultasi():
            ...
    """
    @wraps(f)
    def decorated(*args, **kwargs):
        if "id_user" not in session:
            flash("Silakan login terlebih dahulu.", "warning")
            return redirect(url_for("auth.login"))
        return f(*args, **kwargs)
    return decorated


def get_current_user():
    """Ambil data user yang sedang login dari session."""
    return {
        "id_user":      session.get("id_user"),
        "nama_lengkap": session.get("nama_lengkap"),
        "email":        session.get("email"),
    }
