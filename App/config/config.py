"""
config.py
Konfigurasi aplikasi Flask.
Sesuaikan bagian DB_* dengan kredensial MySQL kamu.
"""

import os
import secrets


class Config:
    # ── Secret key untuk session Flask ──────────────────────────
    # Ganti dengan string acak yang panjang di production
    SECRET_KEY = os.environ.get("SECRET_KEY") or secrets.token_hex(32)

    # ── Konfigurasi Database MySQL ───────────────────────────────
    DB_HOST     = os.environ.get("DB_HOST",     "localhost")
    DB_PORT     = int(os.environ.get("DB_PORT", 3306))
    DB_USER     = os.environ.get("DB_USER",     "root")
    DB_PASSWORD = os.environ.get("DB_PASSWORD", "")        # ← sesuaikan
    DB_NAME     = os.environ.get("DB_NAME",     "parasocial_expert_system")

    # ── Pengaturan sesi pengguna ─────────────────────────────────
    SESSION_PERMANENT       = False
    PERMANENT_SESSION_LIFETIME = 3600   # 1 jam (detik)
