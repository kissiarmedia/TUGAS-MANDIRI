# Data mata kuliah
matkul = {
    1: {"nama": "Statistik", "sks": 2},
    2: {"nama": "Pancasila", "sks": 2},
    3: {"nama": "Pemrograman", "sks": 3}
}

# Konversi huruf ke bobot
bobot_nilai = {
    "A": 4,
    "B": 3,
    "C": 2,
    "D": 1,
    "E": 0
}

# Mapping angka -> huruf
angka_ke_huruf = {
    "1": "A",
    "2": "B",
    "3": "C",
    "4": "D",
    "5": "E"
}

print("=== INPUT DATA MAHASISWA ===")
nama = input("Tuliskan Nama Anda : ")
npm = input ("NPM                : ")

print("\nIsilah Nilai Mata Kuliah Anda (A/B/C/D/E atau 1-5)")
nilai_mk = {}

for id_mk in matkul:
    nm = matkul[id_mk]["nama"]
    nilai = input(f"{id_mk}. {nm} : ").upper()

    # Validasi input huruf atau angka
    while nilai not in bobot_nilai and nilai not in angka_ke_huruf:
        print("Nilai tidak valid! Masukkan A/B/C/D/E atau 1-5.")
        nilai = input(f"{id_mk}. {nm} : ").upper()

    # Jika input angka, ubah jadi huruf
    if nilai in angka_ke_huruf:
        nilai = angka_ke_huruf[nilai]

    nilai_mk[id_mk] = nilai

# Hitung IP
total_bobot = 0
total_sks = 0

for id_mk in matkul:
    sks = matkul[id_mk]["sks"]
    bobot = bobot_nilai[nilai_mk[id_mk]]
    total_bobot += bobot * sks
    total_sks += sks

ip = total_bobot / total_sks

# OUTPUT
print("\n=== HASIL DATA MAHASISWA ===")
print(f"Nama        : {nama}")
print(f"NPM         : {npm}")
print("\nNilai Mata Kuliah:")

for id_mk in matkul:
    print(f"{id_mk}. {matkul[id_mk]['nama']} : {nilai_mk[id_mk]}")

print(f"\nIP Semester : {ip:.2f}")

# ============================
# SIMPAN KE FILE TXT
# ============================

nama_file = f"khs_232370032.txt"
with open(nama_file, "w") as f:
    f.write("=== KARTU HASIL STUDI (KHS) ===\n")
    f.write(f"Nama : {nama}\n")
    f.write(f"NPM  : {npm}\n\n")
    f.write("Nilai Mata Kuliah:\n")

    for id_mk in matkul:
        f.write(f"{id_mk}. {matkul[id_mk]['nama']} : {nilai_mk[id_mk]}\n")

    f.write(f"\nIP Semester : {ip:.2f}\n")

print(f"\nData berhasil disimpan ke file: {nama_file}")

