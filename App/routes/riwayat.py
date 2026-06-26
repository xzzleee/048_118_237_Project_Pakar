"""
routes/riwayat.py
Route untuk melihat riwayat semua sesi konsultasi pengguna.
"""

from flask import Blueprint, render_template, session
from config.database import get_db
from helpers.auth_helper import login_required

riwayat_bp = Blueprint("riwayat", __name__)


@riwayat_bp.route("/riwayat")
@login_required
def index():
    """
    Tampilkan semua sesi konsultasi milik pengguna yang sedang login,
    diurutkan dari yang terbaru.
    """
    db  = get_db()
    cur = db.cursor(dictionary=True)

    cur.execute(
        """SELECT s.id_sesi, s.waktu_mulai, s.waktu_selesai, s.status,
                  h.tingkat_hasil, h.cf_akhir
           FROM sesi_konsultasi s
           LEFT JOIN hasil_diagnosis h ON s.id_sesi = h.id_sesi
           WHERE s.id_user = %s
           ORDER BY s.waktu_mulai DESC""",
        (session["id_user"],)
    )
    sesi_list = cur.fetchall()
    cur.close()

    meta_tingkat = {
        "P1": {"warna": "success", "label": "Entertainment-Social"},
        "P2": {"warna": "warning", "label": "Intense-Personal"},
        "P3": {"warna": "danger",  "label": "Borderline-Pathological"},
    }

    return render_template(
        "riwayat/riwayat.html",
        sesi_list    = sesi_list,
        meta_tingkat = meta_tingkat,
    )
