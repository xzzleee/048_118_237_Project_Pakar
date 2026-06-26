"""
database.py
Helper untuk koneksi MySQL.
Setiap request Flask mendapat koneksi sendiri dan ditutup otomatis setelah selesai.
"""

import mysql.connector
from mysql.connector import Error
from flask import g, current_app


def get_db():
    """
    Ambil koneksi database untuk request ini.
    Jika belum ada, buat koneksi baru dan simpan di flask.g.
    flask.g otomatis dibersihkan setelah setiap request selesai.
    """
    if "db" not in g:
        try:
            g.db = mysql.connector.connect(
                host     = current_app.config["DB_HOST"],
                port     = current_app.config["DB_PORT"],
                user     = current_app.config["DB_USER"],
                password = current_app.config["DB_PASSWORD"],
                database = current_app.config["DB_NAME"],
                charset  = "utf8mb4",
            )
        except Error as e:
            raise RuntimeError(f"Gagal terhubung ke database: {e}")
    return g.db


def close_db(e=None):
    """Tutup koneksi database di akhir setiap request."""
    db = g.pop("db", None)
    if db is not None and db.is_connected():
        db.close()


def init_app(app):
    """Daftarkan close_db ke teardown context Flask."""
    app.teardown_appcontext(close_db)
