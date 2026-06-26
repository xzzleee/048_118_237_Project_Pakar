"""
routes/konsultasi.py
Route untuk sesi konsultasi: mulai sesi, tampilkan gejala, simpan jawaban.
"""

import secrets
from flask import (
    Blueprint, render_template, request,
    redirect, url_for, session, flash
)
from config.database import get_db
from helpers.auth_helper import login_required
from inference_engine import InferenceEngine

konsultasi_bp = Blueprint("konsultasi", __name__)

# Nilai CF_user yang valid
NILAI_CF_VALID = {0.0, 0.2, 0.4, 0.6, 0.8}


# ── HALAMAN UTAMA / LANDING ───────────────────────────────────────

@konsultasi_bp.route("/")
def index():
    """Halaman beranda — redirect ke konsultasi jika sudah login."""
    if "id_user" in session:
        return redirect(url_for("konsultasi.mulai"))
    return redirect(url_for("auth.login"))


# ── MULAI SESI ────────────────────────────────────────────────────

@konsultasi_bp.route("/konsultasi")
@login_required
def mulai():
    """
    Halaman awal konsultasi.
    Menampilkan penjelasan sebelum pengguna memulai sesi.
    """
    return render_template("konsultasi/mulai.html")


@konsultasi_bp.route("/konsultasi/mulai", methods=["POST"])
@login_required
def buat_sesi():
    """
    Buat sesi konsultasi baru dan redirect ke gejala pertama.
    Satu pengguna bisa memiliki banyak sesi (riwayat tersimpan).
    """
    db  = get_db()
    cur = db.cursor()

    token = secrets.token_urlsafe(32)
    cur.execute(
        """INSERT INTO sesi_konsultasi (id_user, token_sesi, status)
           VALUES (%s, %s, 'berlangsung')""",
        (session["id_user"], token)
    )
    db.commit()
    id_sesi = cur.lastrowid
    cur.close()

    # Simpan id_sesi aktif ke session Flask
    session["id_sesi_aktif"] = id_sesi

    return redirect(url_for("konsultasi.pertanyaan", nomor=1))


# ── TAMPILKAN PERTANYAAN ──────────────────────────────────────────

@konsultasi_bp.route("/konsultasi/pertanyaan/<int:nomor>")
@login_required
def pertanyaan(nomor: int):
    """
    Tampilkan satu gejala per halaman berdasarkan nomor urut.
    Nomor urut = kolom `urutan` di tabel gejala (1–30).
    """
    if "id_sesi_aktif" not in session:
        flash("Sesi tidak ditemukan. Silakan mulai konsultasi baru.", "warning")
        return redirect(url_for("konsultasi.mulai"))

    db  = get_db()
    cur = db.cursor(dictionary=True)

    # Ambil total gejala
    cur.execute("SELECT COUNT(*) AS total FROM gejala")
    total = cur.fetchone()["total"]

    if nomor < 1 or nomor > total:
        cur.close()
        return redirect(url_for("konsultasi.selesai"))

    # Ambil gejala sesuai nomor urut beserta nama dimensinya
    cur.execute(
        """SELECT g.id_gejala, g.kode_gejala, g.pertanyaan, g.urutan,
                  d.nama_dimensi, d.kode_dimensi
           FROM gejala g
           JOIN dimensi d ON g.id_dimensi = d.id_dimensi
           WHERE g.urutan = %s""",
        (nomor,)
    )
    gejala = cur.fetchone()

    # Ambil jawaban sebelumnya (jika user kembali ke halaman ini)
    jawaban_sebelumnya = None
    if gejala:
        cur.execute(
            """SELECT cf_user FROM jawaban_sesi
               WHERE id_sesi = %s AND id_gejala = %s""",
            (session["id_sesi_aktif"], gejala["id_gejala"])
        )
        row = cur.fetchone()
        jawaban_sebelumnya = float(row["cf_user"]) if row else None

    cur.close()

    if not gejala:
        return redirect(url_for("konsultasi.selesai"))

    return render_template(
        "konsultasi/pertanyaan.html",
        gejala             = gejala,
        nomor              = nomor,
        total              = total,
        persen             = round((nomor / total) * 100),
        jawaban_sebelumnya = jawaban_sebelumnya,
    )


# ── SIMPAN JAWABAN ────────────────────────────────────────────────

@konsultasi_bp.route("/konsultasi/jawab", methods=["POST"])
@login_required
def jawab():
    """
    Simpan jawaban pengguna (CF_user) untuk satu gejala,
    lalu redirect ke pertanyaan berikutnya atau halaman selesai.
    """
    if "id_sesi_aktif" not in session:
        return redirect(url_for("konsultasi.mulai"))

    id_gejala = request.form.get("id_gejala", type=int)
    cf_user   = request.form.get("cf_user",   type=float)
    nomor     = request.form.get("nomor",      type=int)
    total     = request.form.get("total",      type=int)

    # Validasi nilai CF_user
    if cf_user is None:
        flash("Jawaban tidak valid. Silakan pilih salah satu opsi.", "danger")
        return redirect(url_for("konsultasi.pertanyaan", nomor=nomor))
    cf_user = round(cf_user, 1)
    if cf_user not in NILAI_CF_VALID or not id_gejala:
        flash("Jawaban tidak valid. Silakan pilih salah satu opsi.", "danger")
        return redirect(url_for("konsultasi.pertanyaan", nomor=nomor))

    db  = get_db()
    cur = db.cursor()

    # Gunakan INSERT ... ON DUPLICATE KEY UPDATE
    # agar jika user kembali dan mengubah jawaban, data tetap konsisten
    cur.execute(
        """INSERT INTO jawaban_sesi (id_sesi, id_gejala, cf_user)
            VALUES (%s, %s, %s)
            ON DUPLICATE KEY UPDATE cf_user = %s""",
        (session["id_sesi_aktif"], id_gejala, cf_user, cf_user)
    )
    db.commit()
    cur.close()

    # Lanjut ke pertanyaan berikutnya atau selesai
    if nomor < total:
        return redirect(url_for("konsultasi.pertanyaan", nomor=nomor + 1))
    return redirect(url_for("konsultasi.selesai"))


# ── SELESAI & PROSES DIAGNOSIS ────────────────────────────────────

@konsultasi_bp.route("/konsultasi/selesai")
@login_required
def selesai():
    """
    Halaman konfirmasi sebelum memproses diagnosis.
    Cek jumlah jawaban — pastikan semua 30 gejala sudah dijawab.
    """
    if "id_sesi_aktif" not in session:
        return redirect(url_for("konsultasi.mulai"))

    id_sesi = session["id_sesi_aktif"]
    db      = get_db()
    cur     = db.cursor(dictionary=True)

    cur.execute(
        "SELECT COUNT(*) AS total_jawaban FROM jawaban_sesi WHERE id_sesi = %s",
        (id_sesi,)
    )
    total_jawaban = cur.fetchone()["total_jawaban"]

    cur.execute("SELECT COUNT(*) AS total_gejala FROM gejala")
    total_gejala = cur.fetchone()["total_gejala"]
    cur.close()

    return render_template(
        "konsultasi/selesai.html",
        total_jawaban = total_jawaban,
        total_gejala  = total_gejala,
        id_sesi       = id_sesi,
    )


@konsultasi_bp.route("/konsultasi/proses", methods=["POST"])
@login_required
def proses():
    """
    Jalankan inference engine CF dan redirect ke halaman hasil.
    """
    if "id_sesi_aktif" not in session:
        return redirect(url_for("konsultasi.mulai"))

    id_sesi = session["id_sesi_aktif"]
    db      = get_db()

    engine = InferenceEngine(db)
    hasil  = engine.diagnose(id_sesi)

    if not hasil["sukses"]:
        flash(f"Gagal memproses diagnosis: {hasil['pesan']}", "danger")
        return redirect(url_for("konsultasi.selesai"))

    # Bersihkan sesi aktif dari session Flask
    session.pop("id_sesi_aktif", None)

    return redirect(url_for("hasil.tampilkan", id_sesi=id_sesi))
