import os

# Struktur folder
folders = [
    "app",
    "app/routes",
    "frontend"
]

# Struktur file
files = {
    "app/main.py": "",
    "app/database.py": "",
    "app/models.py": "",
    "app/schemas.py": "",
    "app/crud.py": "",
    "app/routes/events.py": "",
    "app/routes/participants.py": "",
    "frontend/index.html": "",
    "create_db.sql": "",
    "requirements.txt": ""
}

# Buat folder
for folder in folders:
    os.makedirs(folder, exist_ok=True)

# Buat file kosong
for file_path, content in files.items():
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(content)

print("✅ Struktur proyek FastAPI berhasil dibuat!")
