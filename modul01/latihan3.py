# ==========================================
# Latihan 3: Percabangan if-else
# Tujuan: Memakai operator modulus (%) untuk cek genap/ganjil
# ==========================================

angka = int(input("Masukkan sebuah angka: "))

# Modulus (%) menghasilkan SISA BAGI
#   4 % 2 = 0  -> genap
#   5 % 2 = 1  -> ganjil
if angka % 2 == 0:
    print(angka, "adalah bilangan genap")
else:
    print(angka, "adalah bilangan ganjil")

# ==========================================
# CONTOH OUTPUT (input: 12):
#   Masukkan sebuah angka: 12
#   12 adalah bilangan genap
#
# CONTOH OUTPUT (input: 7):
#   Masukkan sebuah angka: 7
#   7 adalah bilangan ganjil
#
# ⚠️ INGAT:
#   =  untuk MENGISI nilai      (contoh: angka = 10)
#   == untuk MEMBANDINGKAN nilai (contoh: if angka == 10:)
#
# TUGAS:
# 1. Uji dengan angka 0, angka negatif (-4), dan angka besar (1001).
# 2. Jangan lupa tanda titik dua (:) di akhir baris if dan else!
# ==========================================