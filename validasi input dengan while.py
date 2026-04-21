angka = int(input("Masukkan angka positif: "))
while angka < 0:
    print("Tidak boleh negatif!")
    angka = int(input("Masukkan angka positif: "))
print("Angka yang benar:", angka)