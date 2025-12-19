data_mahasiswa = []
jumlah = int(input("Masukkan Jumlah Mahasiswa : "))
for i in range(jumlah):
    print(f"Mahasiswa {i+1}")
    nama = input("Nama   : ")
    umur = input("Umur   : ")
    alamat = input("Alamat : ")
    data_mahasiswa.append([nama, umur, alamat])
    print()

print()
print("=====Data Mahasiswa===")
for i in range(len(data_mahasiswa)):
    print(f"Mahasiswa {i+1}")
    print("Nama   : ", data_mahasiswa[i][0])
    print("Umur   : ", data_mahasiswa[i][1],"tahun")
    print("Alamat : ", data_mahasiswa[i][2]) 
    print() 

