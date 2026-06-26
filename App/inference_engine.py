"""
inference_engine.py (VERSI FINAL)
Inference Engine Certainty Factor — Sistem Pakar Parasocial Relationship

Alur perhitungan:
  Untuk setiap tingkat (P1, P2, P3):
    1. Hitung CF_gejala = CF_user × CF_pakar_gejala (30 gejala)
    2. Gabungkan ke-30 CF_gejala secara bertahap:
       CF_combine = CF_old + CF_new × (1 - CF_old)
    3. Hasil = CF_combine tingkat tersebut
  Pilih tingkat dengan CF_combine tertinggi → diagnosis
"""
# LABEL DAN TEKS HASIL

LABEL_TINGKAT = {
    "P1": "Entertainment-Social",
    "P2": "Intense-Personal",
    "P3": "Borderline-Pathological",
}

INTERPRETASI = {
    "P1": (
        "Tingkat parasocial relationship Anda berada pada level Entertainment-Social (Ringan). "
        "Anda menikmati konten idola sebagai hiburan dan topik sosial. Hubungan ini bersifat "
        "fungsional dan tidak mengganggu kehidupan sehari-hari."
    ),
    "P2": (
        "Tingkat parasocial relationship Anda berada pada level Intense-Personal (Sedang). "
        "Anda merasa memiliki ikatan emosional yang kuat dan personal dengan idola. "
        "Hubungan ini mulai berdampak pada aspek emosional kehidupan Anda."
    ),
    "P3": (
        "Tingkat parasocial relationship Anda berada pada level Borderline-Pathological (Berat). "
        "Terdapat pola pikir dan perilaku obsesif yang berdampak serius pada kehidupan Anda. "
        "Sangat disarankan untuk berkonsultasi dengan psikolog atau konselor profesional."
    ),
}

REKOMENDASI = {
    "P1": (
        "1. Pertahankan keseimbangan antara menikmati konten idola dan aktivitas lain.\n"
        "2. Manfaatkan kegemaran ini untuk membangun komunitas dan pertemanan yang positif.\n"
        "3. Tetap kritis dan realistis dalam memandang idola sebagai manusia biasa."
    ),
    "P2": (
        "1. Evaluasi seberapa besar waktu dan energi yang dialokasikan untuk idola.\n"
        "2. Pastikan hubungan nyata (keluarga, teman) tetap menjadi prioritas utama.\n"
        "3. Tetapkan anggaran yang wajar untuk pengeluaran terkait idola.\n"
        "4. Pertimbangkan berbicara dengan orang yang dipercaya tentang perasaan ini."
    ),
    "P3": (
        "1. Segera konsultasikan kondisi ini kepada psikolog atau konselor profesional.\n"
        "2. Batasi paparan terhadap konten idola secara bertahap.\n"
        "3. Perkuat kembali hubungan sosial yang nyata dengan keluarga dan teman.\n"
        "4. Cari bantuan dalam mengelola keuangan jika sudah terdampak.\n"
        "5. Ingat bahwa kesehatan mental Anda jauh lebih penting dari apapun."
    ),
}

# FUNGSI PERHITUNGAN CF

def hitung_cf_gejala(cf_user: float, cf_pakar_gejala: float) -> float:
    """
    Langkah 1: Hitung CF gejala.
    CF_gejala = CF_user × CF_pakar_gejala

    Contoh:
      CF_user = 0.6, CF_pakar_gejala (P2) = 0.8
      CF_gejala = 0.6 × 0.8 = 0.48
    """
    return round(cf_user * cf_pakar_gejala, 4)


def kombinasi_cf(cf_lama: float, cf_baru: float) -> float:
    """
    Langkah 2: Gabungkan dua nilai CF.
    CF_combine = CF_old + CF_new × (1 - CF_old)

    Contoh:
      CF_lama = 0.48, CF_baru = 0.42
      Hasil = 0.48 + 0.42 × (1 - 0.48) = 0.698
    """
    return round(cf_lama + cf_baru * (1 - cf_lama), 4)


def gabungkan_cf_list(cf_list: list) -> float:
    """
    Gabungkan semua CF secara bertahap (sequential).
    Mengembalikan 0.0 jika list kosong.
    """
    if not cf_list:
        return 0.0
    hasil = cf_list[0]
    for cf in cf_list[1:]:
        hasil = kombinasi_cf(hasil, cf)
    return round(hasil, 4)

# INFERENCE ENGINE

class InferenceEngine:

    def __init__(self, conn):
        self.conn = conn

    def _get_jawaban(self, id_sesi: int) -> dict:
        """
        Ambil semua jawaban pengguna.
        Return: {id_gejala: cf_user, ...}
        """
        cur = self.conn.cursor(dictionary=True)
        cur.execute(
            "SELECT id_gejala, cf_user FROM jawaban_sesi WHERE id_sesi = %s",
            (id_sesi,)
        )
        rows = cur.fetchall()
        cur.close()
        return {row["id_gejala"]: float(row["cf_user"]) for row in rows}

    def _get_gejala(self) -> list:
        """
        Ambil semua gejala beserta nilai CF_pakar per tingkat.
        Return: list of dict
        """
        cur = self.conn.cursor(dictionary=True)
        cur.execute(
            """SELECT id_gejala, kode_gejala, pertanyaan,
                      cf_p1, cf_p2, cf_p3
               FROM gejala
               ORDER BY urutan"""
        )
        gejala_list = cur.fetchall()
        cur.close()
        return gejala_list

    # Inti perhitungan

    def _hitung_cf_per_tingkat(self, gejala_list: list, jawaban: dict) -> dict:
        cf_kelompok = {"P1": [], "P2": [], "P3": []}

        for gejala in gejala_list:
            cf_user = jawaban.get(gejala["id_gejala"], 0.0)

            # Tentukan tingkat dengan cf_pakar tertinggi
            cf_values = {
                "P1": float(gejala["cf_p1"]),
                "P2": float(gejala["cf_p2"]),
                "P3": float(gejala["cf_p3"]),
            }
            tingkat_tertinggi = max(cf_values, key=cf_values.get)
            cf_pakar_gejala   = cf_values[tingkat_tertinggi]

            # Hitung CF_gejala dan masukkan ke tingkat yang sesuai
            cf_gejala = hitung_cf_gejala(cf_user, cf_pakar_gejala)
            if cf_gejala > 0:
                cf_kelompok[tingkat_tertinggi].append(cf_gejala)

        # Gabungkan per tingkat
        return {
            tingkat: gabungkan_cf_list(cf_list)
            for tingkat, cf_list in cf_kelompok.items()
        }

    def _tentukan_diagnosis(self, cf_per_tingkat: dict) -> dict:
        """Pilih tingkat dengan CF tertinggi."""
        tingkat_terpilih = max(cf_per_tingkat, key=cf_per_tingkat.get)
        return {
            "tingkat":  tingkat_terpilih,
            "cf_akhir": cf_per_tingkat[tingkat_terpilih],
        }

    def _simpan_hasil(self, id_sesi: int, diagnosis: dict, cf_per_tingkat: dict):
        cur = self.conn.cursor()
        tingkat = diagnosis["tingkat"]

        cur.execute(
            """INSERT INTO hasil_diagnosis
               (id_sesi, tingkat_hasil, cf_akhir, cf_p1, cf_p2, cf_p3,
                interpretasi, rekomendasi)
               VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
               ON DUPLICATE KEY UPDATE
                 tingkat_hasil = VALUES(tingkat_hasil),
                 cf_akhir      = VALUES(cf_akhir),
                 cf_p1         = VALUES(cf_p1),
                 cf_p2         = VALUES(cf_p2),
                 cf_p3         = VALUES(cf_p3),
                 interpretasi  = VALUES(interpretasi),
                 rekomendasi   = VALUES(rekomendasi)
            """,
            (
                id_sesi,
                tingkat,
                diagnosis["cf_akhir"],
                cf_per_tingkat.get("P1", 0.0),
                cf_per_tingkat.get("P2", 0.0),
                cf_per_tingkat.get("P3", 0.0),
                INTERPRETASI.get(tingkat, ""),
                REKOMENDASI.get(tingkat, ""),
            ),
        )

        cur.execute(
            """UPDATE sesi_konsultasi
               SET status = 'selesai', waktu_selesai = NOW()
               WHERE id_sesi = %s""",
            (id_sesi,)
        )

        self.conn.commit()
        cur.close()

    # ── Entry point utama ──────────────────────────────────────────

    def diagnose(self, id_sesi: int) -> dict:
        try:
            # 1. Ambil jawaban pengguna
            jawaban = self._get_jawaban(id_sesi)
            if not jawaban:
                return {
                    "sukses": False,
                    "pesan":  "Tidak ada jawaban ditemukan untuk sesi ini.",
                    "diagnosis": None,
                }

            # 2. Ambil semua gejala dari database
            gejala_list = self._get_gejala()

            # 3. Hitung CF per tingkat
            cf_per_tingkat = self._hitung_cf_per_tingkat(gejala_list, jawaban)

            # 4. Tentukan diagnosis
            diagnosis = self._tentukan_diagnosis(cf_per_tingkat)

            # 5. Simpan hasil
            self._simpan_hasil(id_sesi, diagnosis, cf_per_tingkat)

            # 6. Return hasil
            tingkat = diagnosis["tingkat"]
            return {
                "sukses": True,
                "pesan":  "Diagnosis berhasil.",
                "diagnosis": {
                    "tingkat":      tingkat,
                    "label":        LABEL_TINGKAT.get(tingkat, "-"),
                    "cf_akhir":     diagnosis["cf_akhir"],
                    "cf_p1":        cf_per_tingkat.get("P1", 0.0),
                    "cf_p2":        cf_per_tingkat.get("P2", 0.0),
                    "cf_p3":        cf_per_tingkat.get("P3", 0.0),
                    "interpretasi": INTERPRETASI.get(tingkat, ""),
                    "rekomendasi":  REKOMENDASI.get(tingkat, ""),
                },
            }

        except Exception as e:
            return {
                "sukses": False,
                "pesan":  f"Error saat inferensi: {str(e)}",
                "diagnosis": None,
            }
