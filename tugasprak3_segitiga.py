# Program mencetak pola segitiga ketemu segitiga

n = int(input("Masukkan angka : "))

# Bagian segitiga terbalik (atas)
for i in range(n, 0, -1):
    print(" " * (n - i) + "* " * i)

# Bagian segitiga normal (bawah)
for i in range(2, n + 1):
    print(" " * (n - i) + "* " * i)

    