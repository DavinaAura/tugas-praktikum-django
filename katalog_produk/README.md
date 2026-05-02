# Website Katalog Produk — TechStore

## Identitas Mahasiswa
- **Nama**: Davina Aura
- **NIM**: 2308107010052
- **Mata Kuliah**: Praktikum Proyek Prangkat Lunak
- **Tugas**: Tugas 3 — Django

---

## Deskripsi Program

Website ini adalah katalog produk sederhana berbasis **Django** yang menampilkan daftar produk teknologi beserta detail masing-masing produk. Data produk disimpan secara hardcoded di `views.py` dan tanpa menggunakan database.

---

## Halaman yang Tersedia

| URL | Halaman | Keterangan |
|-----|---------|------------|
| `/` | Homepage | Halaman selamat datang & produk unggulan |
| `/produk/` | Daftar Produk | Menampilkan semua produk (5 produk) |
| `/produk/<id>/` | Detail Produk | Detail produk berdasarkan ID (1–5) |
| `/kontak/` | Kontak | Informasi kontak dan jam operasional |

---

## Struktur Proyek

```
katalog_produk/
├── manage.py
├── README.md
├── katalog/
│   ├── settings.py       # Konfigurasi Django
│   ├── urls.py           # URL routing utama
│   └── wsgi.py
└── toko/
    ├── views.py          # Logika tiap halaman + data produk
    ├── urls.py           # URL routing aplikasi toko
    └── templates/
        └── toko/
            ├── base.html     # Layout dasar (navbar, footer)
            ├── home.html     # Halaman beranda
            ├── produk.html   # Daftar produk
            ├── detail.html   # Detail produk
            └── kontak.html   # Halaman kontak
```

---

## Cara Menjalankan

### 1. Install Django
```bash
pip install django
```

### 2. Masuk ke folder proyek
```bash
cd katalog_produk
```

### 3. Jalankan server
```bash
python manage.py runserver
```

### 4. Buka di browser
```
http://127.0.0.1:8000/
```

---

## Fitur
- 4 halaman dengan URL berbeda
- Routing menggunakan `urls.py`
- Konten ditampilkan dengan Django Templates
- Data produk hardcoded (tidak perlu database)
- Desain responsif dengan CSS

