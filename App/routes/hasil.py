"""
routes/hasil.py
Route untuk menampilkan hasil diagnosis.
"""

from flask import Blueprint, render_template, redirect, url_for, flash, session
from config.database import get_db
from helpers.auth_helper import login_required

hasil_bp = Blueprint("hasil", __name__)


@hasil_bp.route("/hasil/<int:id_sesi>")
@login_required
def tampilkan(id_sesi: int):
    """
    Tampilkan halaman hasil diagnosis untuk satu sesi.
    Hanya bisa diakses oleh pemilik sesi.
    """
    db  = get_db()
    cur = db.cursor(dictionary=True)

    # Ambil hasil diagnosis beserta info sesi
    cur.execute(
        """SELECT h.*, s.waktu_mulai, s.waktu_selesai
            FROM hasil_diagnosis h
            JOIN sesi_konsultasi s ON h.id_sesi = s.id_sesi
            WHERE h.id_sesi = %s AND s.id_user = %s""",
        (id_sesi, session["id_user"])
    )
    hasil = cur.fetchone()

    if not hasil:
        flash("Hasil tidak ditemukan atau bukan milik Anda.", "danger")
        cur.close()
        return redirect(url_for("riwayat.index"))

    # Ambil detail jawaban per dimensi untuk ditampilkan
    cur.execute(
        """SELECT d.nama_dimensi, d.kode_dimensi,
                  g.pertanyaan, g.kode_gejala,
                  j.cf_user
           FROM jawaban_sesi j
           JOIN gejala g ON j.id_gejala = g.id_gejala
           JOIN dimensi d ON g.id_dimensi = d.id_dimensi
           WHERE j.id_sesi = %s
           ORDER BY g.urutan""",
        (id_sesi,)
    )
    jawaban = cur.fetchall()
    cur.close()

    # Kelompokkan jawaban per dimensi
    per_dimensi = {}
    for j in jawaban:
        kode = j["kode_dimensi"]
        if kode not in per_dimensi:
            per_dimensi[kode] = {
                "nama": j["nama_dimensi"],
                "gejala": []
            }
        per_dimensi[kode]["gejala"].append(j)

    # Warna dan label per tingkat
    meta_tingkat = {
        "P1": {"warna": "success", "ikon": "✓", "label": "Entertainment-Social"},
        "P2": {"warna": "warning", "ikon": "⚠",  "label": "Intense-Personal"},
        "P3": {"warna": "danger",  "ikon": "!",  "label": "Borderline-Pathological"},
    }

    return render_template(
        "hasil/hasil.html",
        hasil        = hasil,
        per_dimensi  = per_dimensi,
        meta_tingkat = meta_tingkat,
    )
