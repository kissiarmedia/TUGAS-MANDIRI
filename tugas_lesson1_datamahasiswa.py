data_siswa = []

while True:
    print("--------------------------------------------")
    print("Menu Aplikasi Data Siswa LinkedList Python")
    print("--------------------------------------------")
    print("1. Input Data Siswa")
    print("2. Tampilkan Data Siswa")
    print("3. Update Data Siswa")
    print("4. Hapus Data Siswa")
    print("5. Author")
    print("6. Keluar Aplikasi")

    pilih = int(input("Masukkan pilihan anda : "))

    if pilih == 1:
        print("\n=== INPUT DATA SISWA ===")
        while True:
            nama = input("Masukkan Nama : ")
            nim = input("Masukkan NIM  : ")
            data_siswa.append({"nama": nama, "nim": nim})
            print("Data berhasil disimpan!")
            print()
            lagi = input("Tambah data lagi? (y/n): ").lower()
            if lagi != "y":
                break

    elif pilih == 2:
        print("\n=== TAMPILKAN DATA SISWA ===")
        if len(data_siswa) == 0:
            print("Belum ada data siswa tersimpan.")
            print()
        else:
            for i, s in enumerate(data_siswa):
                print(f"{i+1}. {s['nama']} - {s['nim']}")

    elif pilih == 3:
        print("\n=== UPDATE DATA SISWA ===")
        if len(data_siswa) == 0:
            print("Tidak ada data untuk diupdate.")
            print()
        else:
            for i, s in enumerate(data_siswa):
                print(f"{i+1}. {s['nama']} - {s['nim']}")
            tampil = int(input("Masukkan nomor data yang ingin diupdate: "))
            if 1 <= tampil <= len(data_siswa):
                nama_baru = input("Masukkan Nama baru : ")
                nim_baru = input("Masukkan NIM baru : ")
                data_siswa[tampil-1]["nama"] = nama_baru
                data_siswa[tampil-1]["nim"] = nim_baru
                print("Data berhasil diupdate!")
                print()
            else:
                print("Nomor tidak ditemukan.")
                print()

    elif pilih == 4:
        print("\n=== HAPUS DATA SISWA ===")
        if len(data_siswa) == 0:
            print("Tidak ada data untuk dihapus.")
            print()
        else:
            for i, s in enumerate(data_siswa):
                print(f"{i+1}. {s['nama']} - {s['nim']}")
            tampil = int(input("Masukkan nomor data yang ingin dihapus: "))
            if 1 <= tampil <= len(data_siswa):
                data_siswa.pop(tampil-1)
                print("Data berhasil dihapus!")
                print()
            else:
                print("Nomor tidak ditemukan.")
                print()

    elif pilih == 5:
        print("\nAuthor: Kissi Siregar 💙")
        print("Tugas Pemrograman Dasar - Lesson 1")

    elif pilih == 6:
        print("\nTerima kasih! Program selesai.")
        break

    else:
        print("\nPilihan Tidak Valid. Coba Lagi.")

        