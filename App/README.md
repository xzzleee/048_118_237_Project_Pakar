# Sistem Pakar Parasocial Relationship
Sistem pakar berbasis web untuk mengidentifikasi tingkat parasocial relationship
menggunakan metode Certainty Factor.

---

## Struktur Proyek

```
parasocial_app/
│
├── app.py                      ← Entry point, jalankan ini
├── inference_engine.py         ← Logika CF (salin dari file sebelumnya)
├── requirements.txt
│
├── config/
│   ├── config.py               ← Konfigurasi Flask & database
│   └── database.py             ← Helper koneksi MySQL
│
├── routes/
│   ├── auth.py                 ← Register, login, logout
│   ├── konsultasi.py           ← Sesi tanya jawab gejala
│   ├── hasil.py                ← Halaman hasil diagnosis
│   └── riwayat.py              ← Riwayat sesi pengguna
│
├── helpers/
│   └── auth_helper.py          ← Hash password, decorator login_required
│
├── templates/
│   ├── base.html               ← Template induk (navbar, layout)
│   ├── auth/
│   │   ├── login.html
│   │   └── register.html
│   ├── konsultasi/
│   │   ├── mulai.html
│   │   ├── pertanyaan.html
│   │   └── selesai.html
│   ├── hasil/
│   │   └── hasil.html
│   └── riwayat/
│       └── riwayat.html
│
└── static/
    ├── css/
    │   └── style.css
    └── js/
        └── main.js
```

---

## Instalasi

### 1. Siapkan database
```sql
-- Jalankan DDL skema database terlebih dahulu
-- Kemudian jalankan seed data:
source seed_knowledge_base.sql
-- atau:
python seed_db.py
```

### 2. Install dependensi Python
```bash
pip install -r requirements.txt
```

### 3. Sesuaikan konfigurasi database
Buka `config/config.py` dan sesuaikan:
```python
DB_USER     = "root"       # username MySQL kamu
DB_PASSWORD = ""           # password MySQL kamu
DB_NAME     = "parasocial_expert_system"
```

### 4. Salin inference_engine.py ke folder proyek
```bash
cp /path/to/inference_engine.py ./inference_engine.py
```

### 5. Jalankan aplikasi
```bash
python app.py
```

Buka browser dan akses: **http://localhost:5000**

---

## Alur Pengguna

```
Buka website
    │
    ▼
Register / Login
    │
    ▼
Halaman mulai konsultasi
    │
    ▼
30 pertanyaan gejala (satu per halaman)
    │
    ▼
Halaman konfirmasi selesai
    │
    ▼
Proses inference engine CF
    │
    ▼
Halaman hasil diagnosis (P1 / P2 / P3)
    │
    ▼
Riwayat sesi (bisa diakses kapan saja)
```

---

## Skala Jawaban Pengguna

| Nilai CF | Label |
|----------|-------|
| 0.0 | Tidak yakin sama sekali |
| 0.2 | Sedikit yakin |
| 0.4 | Cukup yakin |
| 0.6 | Yakin |
| 0.8 | Sangat yakin |

---

## Referensi Utama
- Shortliffe & Buchanan (1975) — Formula Certainty Factor
- McCutcheon et al. (2002) — Celebrity Attitude Scale
- Kusumadewi (2003) — Implementasi CF dalam Sistem Pakar
