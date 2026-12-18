from datetime import date, datetime, timedelta

data_mahasiswa = [
    {"NIM": "M001", "Nama": "Andi", "Prodi": "PTIK", "Tanggal Lahir": "20-12-2006"},
    {"NIM": "M002", "Nama": "Budi", "Prodi": "PTIK", "Tanggal Lahir": "25-12-2006"},
    {"NIM": "M003", "Nama": "Citra", "Prodi": "PTIK", "Tanggal Lahir": "03-01-2007"},
]

def buat_ulang_tahun(lahir, tahun):
    hari = lahir.day
    bulan = lahir.month
    kabisat = tahun % 4 == 0 and (tahun % 100 != 0 or tahun % 400 == 0)

    if hari == 29 and bulan == 2 and not kabisat:
        hari = 28

    return date(tahun, bulan, hari)

def menu_ulang_tahun():
    hari_ini = date(2026, 12, 14)
    batas = hari_ini + timedelta(days=14)
    jumlah = 0

    print("Mahasiswa yang akan berulang tahun:")
    print("Tanggal Hari Ini:", hari_ini.strftime("%d-%m-%Y"))
    print("Periode Ulang Tahun:", hari_ini.strftime("%d-%m-%Y"), "sampai", batas.strftime("%d-%m-%Y"))

    for sisa in range(15):
        for Mahasiswa in data_mahasiswa:
            lahir = datetime.strptime(Mahasiswa["Tanggal Lahir"], "%d-%m-%Y").date()

            ultah = buat_ulang_tahun(lahir, hari_ini.year)
            if ultah < hari_ini:
                ultah = buat_ulang_tahun(lahir, hari_ini.year + 1)

            if (ultah - hari_ini).days == sisa:
                jumlah += 1
                print(str(jumlah) + ".", Mahasiswa["Nama"])
                print("  NIM:", Mahasiswa["NIM"])
                print("  Prodi:", Mahasiswa["Prodi"])
                print("  Tanggal Lahir:", lahir.strftime("%d-%m-%Y"))
                print("  Ulang Tahun:", ultah.strftime("%d-%m-%Y"))
                print("  Usia:", ultah.year - lahir.year, "tahun")
                print("  Sisa Hari:", sisa, "hari lagi")

    if jumlah == 0:
        print("Tidak ada Mahasiswa yang akan berulang tahun dalam 14 hari ke depan.")
    else:
        print("Jumlah Mahasiswa yang akan berulang tahun dalam 14 hari ke depan:", jumlah)
menu_ulang_tahun()