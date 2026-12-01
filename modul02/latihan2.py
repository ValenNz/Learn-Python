# ==========================================
# Latihan 2: Perulangan for dengan range()
# Tujuan: Memahami cara kerja for dan range()
# ==========================================

print("Menghitung dari 1 sampai 5")
for i in range(1, 6):
    print("Angka:", i)

print()  # Baris kosong sebagai pemisah

print("Tabel perkalian 3")
for i in range(1, 6):
    print("3 x", i, "=", 3 * i)

# ==========================================
# Output yang diharapkan:
#   Menghitung dari 1 sampai 5
#   Angka: 1
#   Angka: 2
#   Angka: 3
#   Angka: 4
#   Angka: 5
#
#   Tabel perkalian 3
#   3 x 1 = 3
#   3 x 2 = 6
#   3 x 3 = 9
#   3 x 4 = 12
#   3 x 5 = 15
#
# TUGAS: Ubah range(1, 6) menjadi range(1, 11),
#        jalankan ulang, dan amati perubahannya.
# ==========================================