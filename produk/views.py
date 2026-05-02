from django.shortcuts import render
from django.http import Http404

PRODUK_LIST = [
    {
        'id': 1,
        'nama': 'Laptop Gaming ASUS ROG',
        'harga': 18500000,
        'kategori': 'Elektronik',
        'stok': 15,
        'deskripsi': 'Laptop gaming performa tinggi dengan prosesor Intel Core i7 generasi terbaru, RAM 16GB DDR5, dan GPU NVIDIA RTX 4060. Ideal untuk gaming, desain grafis, dan multitasking berat.',
        'spesifikasi': {
            'Prosesor': 'Intel Core i7-13700H',
            'RAM': '16GB DDR5',
            'Storage': '512GB NVMe SSD',
            'GPU': 'NVIDIA RTX 4060 8GB',
            'Layar': '15.6" FHD 144Hz',
            'OS': 'Windows 11 Home',
        },
        'emoji': '💻',
        'warna': '#e74c3c',
    },
    {
        'id': 2,
        'nama': 'Smartphone Samsung Galaxy S24',
        'harga': 12999000,
        'kategori': 'Smartphone',
        'stok': 30,
        'deskripsi': 'Smartphone flagship Samsung terbaru dengan kamera 200MP, layar Dynamic AMOLED 2X, dan baterai 4000mAh. Dilengkapi fitur AI Galaxy untuk pengalaman pengguna yang lebih cerdas.',
        'spesifikasi': {
            'Prosesor': 'Snapdragon 8 Gen 3',
            'RAM': '8GB',
            'Storage': '256GB',
            'Kamera': '200MP + 12MP + 10MP',
            'Layar': '6.2" Dynamic AMOLED 2X',
            'Baterai': '4000mAh',
        },
        'emoji': '📱',
        'warna': '#3498db',
    },
    {
        'id': 3,
        'nama': 'Headphone Sony WH-1000XM5',
        'harga': 4999000,
        'kategori': 'Audio',
        'stok': 25,
        'deskripsi': 'Headphone over-ear premium dengan teknologi Active Noise Cancelling terbaik di kelasnya. Nikmati musik tanpa gangguan dengan kualitas suara Hi-Res Audio dan daya tahan baterai hingga 30 jam.',
        'spesifikasi': {
            'Tipe': 'Over-Ear Wireless',
            'ANC': 'Active Noise Cancelling',
            'Driver': '30mm',
            'Baterai': '30 jam',
            'Konektivitas': 'Bluetooth 5.2',
            'Bobot': '250g',
        },
        'emoji': '🎧',
        'warna': '#2ecc71',
    },
    {
        'id': 4,
        'nama': 'Smartwatch Apple Watch Series 9',
        'harga': 7500000,
        'kategori': 'Wearable',
        'stok': 20,
        'deskripsi': 'Smartwatch terdepan dari Apple dengan chip S9 SiP, layar Always-On Retina, dan berbagai fitur kesehatan seperti pemantauan detak jantung, SpO2, dan ECG.',
        'spesifikasi': {
            'Chip': 'Apple S9 SiP',
            'Layar': '45mm Always-On Retina',
            'Kesehatan': 'HR, SpO2, ECG, Suhu',
            'Baterai': '18 jam',
            'Tahan Air': 'WR50',
            'OS': 'watchOS 10',
        },
        'emoji': '⌚',
        'warna': '#9b59b6',
    },
    {
        'id': 5,
        'nama': 'Kamera Mirrorless Sony A7 IV',
        'harga': 32000000,
        'kategori': 'Kamera',
        'stok': 8,
        'deskripsi': 'Kamera mirrorless full-frame 33MP dengan sistem autofokus Real-time Eye AF yang canggih. Sempurna untuk fotografer profesional maupun penggemar fotografi serius.',
        'spesifikasi': {
            'Sensor': 'Full-Frame 33MP BSI-CMOS',
            'Autofokus': 'Real-time Eye AF',
            'Video': '4K 60fps, 10-bit',
            'ISO': '100-51200',
            'Stabilisasi': '5-axis IBIS',
            'Baterai': '580 shots/charge',
        },
        'emoji': '📷',
        'warna': '#f39c12',
    },
]


def homepage(request):
    total_produk = len(PRODUK_LIST)
    kategori_list = list(set([p['kategori'] for p in PRODUK_LIST]))
    context = {
        'total_produk': total_produk,
        'kategori_list': kategori_list,
        'produk_unggulan': PRODUK_LIST[:3],
    }
    return render(request, 'produk/homepage.html', context)


def daftar_produk(request):
    context = {
        'produk_list': PRODUK_LIST,
        'total': len(PRODUK_LIST),
    }
    return render(request, 'produk/daftar_produk.html', context)


def detail_produk(request, id):
    produk = next((p for p in PRODUK_LIST if p['id'] == id), None)
    if produk is None:
        raise Http404("Produk tidak ditemukan")
    produk_lain = [p for p in PRODUK_LIST if p['id'] != id][:3]
    context = {
        'produk': produk,
        'produk_lain': produk_lain,
    }
    return render(request, 'produk/detail_produk.html', context)


def kontak(request):
    context = {
        'nama_toko': 'DeaTechStore Indonesia',
        'alamat': 'Jl. DeaTeknologi No. 42, Banda Aceh, Aceh 23111',
        'email': 'info@deatechstore.id',
        'telepon': '+62 651-12345',
        'whatsapp': '+62 812-3456-7890',
        'jam_operasional': [
            {'hari': 'Senin - Jumat', 'jam': '08.00 - 17.00 WIB'},
            {'hari': 'Sabtu', 'jam': '09.00 - 14.00 WIB'},
            {'hari': 'Minggu & Hari Libur', 'jam': 'Tutup'},
        ],
        'sosmed': {
            'instagram': '@deatechstore.id',
            'twitter': '@deatechstoreid',
            'facebook': 'DeaTechStore Indonesia',
        }
    }
    return render(request, 'produk/kontak.html', context)
