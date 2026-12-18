data_mahasiswa = [
    {"NIM": "M001", "Nama": "Andi", "Prodi": "PTIK", "Tanggal Lahir": "20-12-2006"},
    {"NIM": "M002", "Nama": "Budi", "Prodi": "PTIK", "Tanggal Lahir": "25-12-2006"},
    {"NIM": "M003", "Nama": "Citra", "Prodi": "PTIK", "Tanggal Lahir": "03-01-2007"},
    {"NIM": "M004", "Nama": "Dina", "Prodi": "PTIK", "Tanggal Lahir": "18-12-2006"},
    {"NIM": "M005", "Nama": "Eko", "Prodi": "PTIK", "Tanggal Lahir": "28-12-2006"},
]

def buat_ulang_tahun(lahir, tahun):
    hari = lahir.day
    bulan = lahir.month
    kabisat = tahun % 4 == 0 and (tahun % 100 != 0 or tahun % 400 == 0)

    if hari == 29 and bulan == 2 and not kabisat:
        hari = 28

    return date(tahun, bulan, hari)