# ==================================
# DATA MAHASISWA
# ==================================

mahasiswa = [
    {
        
    }
    ]
# ==================================
# MENU UTAMA
# ==================================

def menu_utama():
    print("=" * 45)
    print("     APLIKASI MANAJEMEN DATA MAHASISWA")
    print("=" * 45)

    print("1. Tambah Data")
    print("2. Hapus Data")
    print("3. Edit Data")
    print("4. Cari Data")
    print("5. Tampil Semua Data")
    print("6. Rekomendasi Donor Darah")
    print("7. Siapa Akan Ulang Tahun?")
    print("8. Exit")

    print("=" * 45)
# ==================================
# PROGRAM UTAMA
# ==================================

while True:

    menu_utama()

    pilihan = input("Pilihan menu: ")

    if pilihan == "1":
        print("Menu Tambah Data")

    elif pilihan == "2":
        print("Menu Hapus Data")

    elif pilihan == "3":
        print("Menu Edit Data")

    elif pilihan == "4":
        print("Menu Cari Data")

    elif pilihan == "5":
        print("Menu Tampil Semua Data")

    elif pilihan == "6":
        print("Menu Rekomendasi Donor Darah")

    elif pilihan == "7":
        print("Menu Siapa Akan Ulang Tahun?")

    elif pilihan == "8":
        print("Terima kasih telah menggunakan aplikasi!")
        break

    else:
        print("Pilihan tidak valid!")

    input("\nTekan Enter untuk kembali ke menu...")