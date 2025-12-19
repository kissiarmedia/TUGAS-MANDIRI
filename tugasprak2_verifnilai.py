# Program Verifikasi Data Inputan
# Bisa mendeteksi integer, float, complex, hexadecimal, dan string

umur = input("Masukkan Umur Kamu : ")

# coba ubah ke integer
try:
    angka = int(umur)
    print("Data ini adalah angka integer. Angka =", angka)
    print()

# kalau bukan integer, cek apakah float
except ValueError:
    try:
        angka = float(umur)
        print("Data ini adalah data float. Angka =", angka)
        print()

    # kalau bukan float, cek apakah complex
    except ValueError:
        try:
            angka = complex(umur)
            print("Data ini adalah data complex. Angka =", angka)
            print()

        # kalau bukan complex, cek apakah hexadecimal
        except ValueError:
            try:
                if umur.startswith(("0x", "0X")):  # format hexa di Python
                    angka = int(umur, 16)
                    print("Data ini adalah data hexadecimal. Angka =", angka)
                    print()
                else:
                    raise ValueError
            except ValueError:
                # kalau semua gagal, berarti string
                print("Data yang anda inputkan adalah tipe string", type(umur).__name__)
                print()


                

