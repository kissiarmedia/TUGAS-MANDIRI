class BelahKetupat:
    def __init__(self, diagonal1, diagonal2):
        self.diagonal1 = diagonal1
        self.diagonal2 = diagonal2

    def hitung_luas(self):
        return (self.diagonal1 * self.diagonal2) / 2


# --- Input dari terminal ---
d1 = float(input("Masukkan panjang diagonal 1: "))
d2 = float(input("Masukkan panjang diagonal 2: "))

# --- Objek & hasil ---
belah_ketupat = BelahKetupat(d1, d2)
luas = belah_ketupat.hitung_luas()

print(f"\nDiagonal 1: {d1}")
print(f"Diagonal 2: {d2}")
print(f"Luas belah ketupat: {luas}")
