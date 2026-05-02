# Website Katalog Produk - DeaTechStore Indonesia

## Identitas
- **Nama**: Dea Zasqia Pasaribu Malau
- **NPM**: 2308107010004
- **Mata Kuliah**: Tugas 3 Praktikum PPL A

## Deskripsi Program

Website katalog produk elektronik sederhana yang dibangun menggunakan framework **Django**. Website ini menampilkan daftar produk elektronik beserta detail spesifikasinya, serta menyediakan halaman informasi toko.

## Halaman Website

| URL | Halaman | Deskripsi |
|-----|---------|-----------|
| `/` | Homepage | Halaman utama dengan hero section dan produk unggulan |
| `/produk/` | Daftar Produk | Menampilkan semua 5 produk dalam bentuk kartu |
| `/produk/<id>/` | Detail Produk | Detail lengkap produk berdasarkan ID (1-5) |
| `/kontak/` | Kontak | Informasi kontak dan jam operasional toko |

## Fitur

- 5 produk elektronik (data hardcoded, tanpa database)
- Routing menggunakan Django URL dispatcher
- Template HTML dengan tampilan modern (dark theme)
- Navigasi antar halaman
- Halaman 404 untuk produk tidak ditemukan
- Responsive untuk mobile dan desktop

## Cara Menjalankan

### Persyaratan
- Python 3.8+
- Django 4.x+

### Instalasi

```bash
# 1. Install Django
pip install django

# 2. Masuk ke folder proyek
cd katalog_produk

# 3. Jalankan server development
python manage.py runserver

# 4. Buka browser dan akses
# http://127.0.0.1:8000/
```

## Struktur Proyek

```
katalog_produk/
├── katalog_produk/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── produk/
│   ├── views.py        # Logic & data produk
│   ├── urls.py         # Routing /produk/
│   └── templates/
│       └── produk/
│           ├── base.html
│           ├── homepage.html
│           ├── daftar_produk.html
│           ├── detail_produk.html
│           └── kontak.html
├── manage.py
└── README.md
```

## Teknologi

- **Backend**: Python + Django
- **Template Engine**: Django Template Language
- **Data**: Hardcoded Python list (tidak menggunakan database)
- **Frontend**: HTML5 + CSS3 (tanpa library eksternal)