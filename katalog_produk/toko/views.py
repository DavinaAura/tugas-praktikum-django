from django.shortcuts import render

PRODUK_LIST = [
    {
        'id': 1,
        'nama': 'Laptop Gaming ASUS ROG',
        'harga': 15000000,
        'harga_fmt': 'Rp15.000.000',
        'kategori': 'Elektronik',
        'stok': 10,
        'deskripsi': 'Laptop gaming bertenaga tinggi dengan prosesor Intel Core i7 generasi terbaru, RAM 16GB DDR5, dan GPU NVIDIA RTX 4060. Cocok untuk gaming, desain grafis, dan pemrograman.',
        'gambar_emoji': '💻',
    },
    {
        'id': 2,
        'nama': 'Mouse Wireless Logitech MX Master',
        'harga': 750000,
        'harga_fmt': 'Rp750.000',
        'kategori': 'Aksesori',
        'stok': 25,
        'deskripsi': 'Mouse nirkabel premium dengan sensor 4000 DPI, tombol yang dapat dikustomisasi, baterai tahan hingga 70 hari, dan desain ergonomis untuk produktivitas maksimal.',
        'gambar_emoji': '🖱️',
    },
    {
        'id': 3,
        'nama': 'Mechanical Keyboard Keychron K2',
        'harga': 1200000,
        'harga_fmt': 'Rp1.200.000',
        'kategori': 'Aksesori',
        'stok': 15,
        'deskripsi': 'Keyboard mekanikal compact tenkeyless dengan switch Gateron Red, backlit RGB, kompatibel Windows dan Mac, serta koneksi Bluetooth 5.1 maupun kabel USB-C.',
        'gambar_emoji': '⌨️',
    },
    {
        'id': 4,
        'nama': 'Monitor LED Samsung 27"',
        'harga': 3500000,
        'harga_fmt': 'Rp3.500.000',
        'kategori': 'Elektronik',
        'stok': 8,
        'deskripsi': 'Monitor IPS 27 inci resolusi Full HD 1080p dengan refresh rate 165Hz, panel IPS dengan 99% sRGB color gamut, port HDMI dan DisplayPort, serta fitur AMD FreeSync.',
        'gambar_emoji': '🖥️',
    },
    {
        'id': 5,
        'nama': 'Headset Gaming HyperX Cloud II',
        'harga': 900000,
        'harga_fmt': 'Rp900.000',
        'kategori': 'Audio',
        'stok': 20,
        'deskripsi': 'Headset gaming dengan suara surround virtual 7.1, driver 53mm premium, bantalan memori telinga yang nyaman, dan mikrofon noise-cancelling yang dapat dilepas.',
        'gambar_emoji': '🎧',
    },
]

def home(request):
    total_produk = len(PRODUK_LIST)
    return render(request, 'toko/home.html', {
        'total_produk': total_produk,
        'produk_unggulan': PRODUK_LIST[:3],
    })

def daftar_produk(request):
    return render(request, 'toko/produk.html', {
        'produk_list': PRODUK_LIST,
        'total': len(PRODUK_LIST),
    })

def detail_produk(request, id):
    produk = next((p for p in PRODUK_LIST if p['id'] == id), None)
    produk_lain = [p for p in PRODUK_LIST if p['id'] != id][:3]
    return render(request, 'toko/detail.html', {
        'produk': produk,
        'produk_lain': produk_lain,
    })

def kontak(request):
    return render(request, 'toko/kontak.html')
