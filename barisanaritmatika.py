class BarisanAritmatika:
    def __init__(self, a1, beda):
        self.a1 = a1
        self.beda = beda

    def suku_ke(self, n):
        return self.a1 + (n - 1) * self.beda


# --- Input dari terminal ---
a1 = int(input("Masukkan suku pertama (a1): "))
beda = int(input("Masukkan beda (b): "))
n = int(input("Masukkan suku ke-n yang ingin dicari: "))

# --- Objek & hasil ---
barisan = BarisanAritmatika(a1, beda)
hasil = barisan.suku_ke(n)

print(f"\nSuku pertama (a1): {a1}")
print(f"Beda (b): {beda}")
print(f"Suku ke-{n}: {hasil}")

