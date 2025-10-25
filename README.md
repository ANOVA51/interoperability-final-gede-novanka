# Campus Event Registration API

Proyek ini merupakan sistem pendaftaran event kampus berbasis **FastAPI + MySQL**, dengan frontend sederhana berbasis **HTML + JavaScript (Fetch API)**.

---

## Fitur Utama

| Fitur | Deskripsi |
|-------|------------|
| 📦 Database | Menggunakan MySQL untuk menyimpan data event dan peserta |
| 🔁 CRUD Event | Admin dapat menambah, mengubah, dan menghapus event |
| 🧾 Pendaftaran Peserta | User dapat mendaftar ke event yang tersedia |
| 🔐 Autentikasi Token | Hanya admin yang dapat melakukan operasi CRUD event |
| 🌐 Frontend | Tampilan sederhana dengan Fetch API untuk interaksi API |
| 📄 Dokumentasi | Swagger UI otomatis + README.md manual |

---

## ⚙️ Instalasi & Konfigurasi

### 1️⃣ Clone project dan install dependency
```bash
pip install fastapi uvicorn sqlalchemy pymysql
```

### 2️⃣ Konfigurasi Database
Edit `database.py` dan sesuaikan koneksi MySQL-mu:
```python
DATABASE_URL = "mysql+pymysql://root@localhost:3306/campusevent_db"
```

### 3️⃣ Jalankan Server
```bash
uvicorn main:app --reload
```

Server akan berjalan di:  
👉 `http://127.0.0.1:8000`

---

## 🧠 Struktur Proyek

```
📁 project_root/
│
├── main.py               # Inisialisasi FastAPI
├── database.py           # Koneksi dan session database
├── models.py             # Definisi tabel SQLAlchemy
├── schemas.py            # Skema data (Pydantic)
├── crud.py               # Fungsi CRUD
├── auth.py               # Token admin sederhana
│
├── routes/
│   ├── events.py         # Endpoint event
│   └── participants.py   # Endpoint peserta
│
├── frontend/
│   ├── index.html        # Tampilan web
│   └── script.js         # Logika frontend (Fetch API)
│
└── README.md             # Dokumentasi proyek
```

---

## Endpoint API

### Event (CRUD untuk Admin)
| Method | Endpoint | Deskripsi | Butuh Token |
|--------|-----------|------------|--------------|
| GET | `/events` | Ambil semua event | ❌ |
| GET | `/events/{id}` | Ambil 1 event berdasarkan ID | ❌ |
| POST | `/events` | Tambah event baru | ✅ |
| PUT | `/events/{id}` | Update event | ✅ |
| DELETE | `/events/{id}` | Hapus event | ✅ |

> Token dikirim melalui header:
> ```
> Authorization: Bearer admin
> ```

---

### Peserta (User)
| Method | Endpoint | Deskripsi | Butuh Token |
|--------|-----------|------------|--------------|
| GET | `/participants` | Ambil daftar peserta | ❌ |
| POST | `/register` | Tambahkan peserta baru | ❌ |

Contoh body pendaftaran peserta:
```json
{
  "name": "Nova",
  "email": "nova@gmail.com",
  "event_id": 1
}
```

---

## 🧑‍💻 Autentikasi Admin

Token admin diatur di file `auth.py`:
```python
ADMIN_TOKEN = "admin"
```

Gunakan token tersebut di header Authorization saat melakukan operasi CRUD event:
```
Authorization: Bearer admin
```

---

## Frontend

Buka `frontend/index.html` di browser.  
Fitur yang tersedia:
- Lihat daftar event
- Tambah, ubah, hapus event (admin)
- Daftar sebagai peserta
- Lihat daftar peserta

---

## Dokumentasi API Otomatis

Swagger UI:
> [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

Redoc:
> [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc)

---

## 🏁 Status Akhir

| Poin Penilaian | Status | Keterangan |
|----------------|---------|------------|
| 1. Database & Koneksi API | ✅ | Lengkap |
| 2. CRUD Event | ✅ | Lengkap |
| 3. Pendaftaran Peserta | ✅ | Lengkap |
| 4. Frontend | ✅ | Lengkap |
| 5. Autentikasi | ✅ | Menggunakan Bearer Token |
| 6. Dokumentasi | ✅ | Swagger + README.md |

---

**Dibuat oleh:**  
✨ *Nova – Tugas Proyek FastAPI Semester 4*  
📅 *2025*
