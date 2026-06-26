"""
routes/auth.py
Route untuk autentikasi: register, login, logout.
"""

from flask import (
    Blueprint, render_template, request,
    redirect, url_for, session, flash
)
from config.database import get_db
from helpers.auth_helper import hash_password, check_password

auth_bp = Blueprint("auth", __name__)


# ── REGISTER ─────────────────────────────────────────────────────

@auth_bp.route("/register", methods=["GET", "POST"])
def register():
    """Halaman dan proses registrasi akun baru."""

    # Jika sudah login, langsung ke dashboard
    if "id_user" in session:
        return redirect(url_for("konsultasi.index"))

    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")
        konfirm  = request.form.get("konfirmasi_password", "")

        # Validasi sederhana
        errors = []
        if not username:
            errors.append("Username wajib diisi.")
        if len(username) < 5:
            errors.append("Username minimal 5 karakter.")
        if len(password) < 8:
            errors.append("Password minimal 8 karakter.")
        if password != konfirm:
            errors.append("Konfirmasi password tidak cocok.")

        if errors:
            for err in errors:
                flash(err, "danger")
            return render_template("auth/register.html", username=username)

        db  = get_db()
        cur = db.cursor(dictionary=True)

        # Cek email sudah terdaftar
        cur.execute("SELECT id_user FROM users WHERE username = %s", (username,))
        if cur.fetchone():
            flash("Username sudah digunakan. Silakan pilih username lain.", "danger")

        cur.execute(
            "INSERT INTO users (username, password_hash) VALUES (%s, %s)",
            (username, hash_password(password))
        )
        db.commit()
        cur.close()

        flash("Registrasi berhasil! Silakan login.", "success")
        return redirect(url_for("auth.login"))

    return render_template("auth/register.html")


# ── LOGIN ─────────────────────────────────────────────────────────

@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    """Halaman dan proses login."""

    if "id_user" in session:
        return redirect(url_for("konsultasi.index"))

    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")

        if not username or not password:
            flash("Username dan password wajib diisi.", "danger")
            return render_template("auth/login.html", username=username)

        db  = get_db()
        cur = db.cursor(dictionary=True)
        cur.execute(
            "SELECT id_user, username, password_hash, is_active FROM users WHERE username = %s",
            (username,)
        )
        user = cur.fetchone()
        cur.close()

        if not user or not check_password(password, user["password_hash"]):
            flash("Username atau password salah.", "danger")
            return render_template("auth/login.html", username=username)

        if not user["is_active"]:
            flash("Akun ini tidak aktif. Hubungi administrator.", "warning")
            return render_template("auth/login.html", username=username)

        # Simpan data user ke session
        session["id_user"]      = user["id_user"]
        session["username"] = user["username"]

        flash(f"Selamat datang, {user['username']}!", "success")
        return redirect(url_for("konsultasi.index"))

    return render_template("auth/login.html")


# ── LOGOUT ───────────────────────────────────────────────────────

@auth_bp.route("/logout")
def logout():
    """Hapus session dan redirect ke halaman login."""
    session.clear()
    flash("Anda telah berhasil keluar.", "info")
    return redirect(url_for("auth.login"))
