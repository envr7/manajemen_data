from datetime import datetime

def cari_nim(data_mahasiswa, nim):
    for mahasiswa in data_mahasiswa:
        if mahasiswa["NIM"].lower() == nim.lower():
            return mahasiswa
    return None               

def input_teks(label):
    while True:
        nilai = input(label + " : ").strip()
        if nilai != "":
            return nilai
        print(label, "tidak boleh kosong.")


def input_tanggal(label):
    while True:
        nilai = input(label + " (DD-MM-YYYY) : ").strip()
        try:
            datetime.strptime(nilai, "%d-%m-%Y")
            return nilai
        except ValueError:
            print("Format tanggal salah. Contoh: 20-12-2006")


def input_gender():
    while True:
        nilai = input("Gender (L/P) : ").strip().upper()
        if nilai == "L" or nilai == "P":
            return nilai
        print("Gender hanya boleh L atau P.")

def input_nomor_hp():
    while True:
        nilai = input("Nomor HP : ").strip()
        if nilai.isdigit() and len(nilai) >= 10:
            return nilai
        print("Nomor HP harus berupa angka minimal 10 digit.")

def input_golongan_darah():
    while True:
        nilai = input("Golongan darah : ").strip().upper()
        if nilai in ["A", "B", "AB", "O"]:
            return nilai
        print("Golongan darah hanya boleh A, B, AB, atau O.")
        
def input_angka_positif(label):
    while True:
        try:
            nilai = int(input(label + " : "))
            if nilai > 0:
                return nilai
            print(label, "harus lebih dari 0.")
        except ValueError:
            print(label, "harus berupa angka.")

def tambah_data(data_mahasiswa):
    print("\n=== TAMBAH DATA MAHASISWA ===")

    while True:                                  
        nim = input_teks("NIM")
        if cari_nim(data_mahasiswa, nim) is None:
            break
        print("NIM sudah terdaftar, gunakan NIM lain.")

    mahasiswa = {}
    mahasiswa["NIM"] = nim
    mahasiswa["Nama"] = input_teks("Nama")
    mahasiswa["Alamat"] = input_teks("Alamat")
    mahasiswa["Tanggal Lahir"] = input_tanggal("Tanggal lahir")
    mahasiswa["Gender"] = input_gender()
    mahasiswa["Nomor HP"] = input_nomor_hp()
    mahasiswa["Golongan Darah"] = input_golongan_darah()
    mahasiswa["Tinggi Badan"] = input_angka_positif("Tinggi badan (cm)")
    mahasiswa["Berat Badan"] = input_angka_positif("Berat badan (kg)")

    data_mahasiswa.append(mahasiswa)             
    print("Data mahasiswa berhasil ditambahkan.")

def hapus_data(data_mahasiswa):
    print("\n=== HAPUS DATA MAHASISWA ===")
    nim = input("Masukkan NIM: ").strip()
    mahasiswa = cari_nim(data_mahasiswa, nim)

    if mahasiswa is None:
        print("Data dengan NIM", nim, "tidak ditemukan.")
        return

    print("Data ditemukan.")
    print("NIM  :", mahasiswa["NIM"])
    print("Nama :", mahasiswa["Nama"])

    while True:
        yakin = input("Yakin ingin menghapus data? (y/n): ").strip().lower()
        if yakin == "y" or yakin == "n":
            break
        print("Jawab dengan y atau n.")

    if yakin == "y":
        data_mahasiswa.remove(mahasiswa)
        print("Data mahasiswa berhasil dihapus.")
    else:
        print("Penghapusan dibatalkan.")

def edit_data(data_mahasiswa):
    print("\n=== EDIT DATA MAHASISWA ===")
    nim = input("Masukkan NIM: ").strip()
    mahasiswa = cari_nim(data_mahasiswa, nim)

    if mahasiswa is None:
        print("Data dengan NIM", nim, "tidak ditemukan.")
        return

    print("Data ditemukan.")
    print("Nama lama      :", mahasiswa["Nama"])
    print("Alamat lama    :", mahasiswa["Alamat"])
    print("Tanggal lahir  :", mahasiswa["Tanggal Lahir"])
    print("Gender         :", mahasiswa["Gender"])
    print("Nomor HP lama  :", mahasiswa["Nomor HP"])
    print("Golongan darah :", mahasiswa["Golongan Darah"])
    print("Tinggi badan   :", mahasiswa["Tinggi Badan"], "cm")
    print("Berat badan    :", mahasiswa["Berat Badan"], "kg")

    print("\nMasukkan data baru (NIM tidak bisa diubah):")
    mahasiswa["Nama"] = input_teks("Nama")
    mahasiswa["Alamat"] = input_teks("Alamat")
    mahasiswa["Tanggal Lahir"] = input_tanggal("Tanggal lahir")
    mahasiswa["Gender"] = input_gender()
    mahasiswa["Nomor HP"] = input_nomor_hp()
    mahasiswa["Golongan Darah"] = input_golongan_darah()
    mahasiswa["Tinggi Badan"] = input_angka_positif("Tinggi badan (cm)")
    mahasiswa["Berat Badan"] = input_angka_positif("Berat badan (kg)")
    print("Data mahasiswa berhasil diperbarui.")
