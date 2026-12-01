# ==========================================
# Latihan 2: Input dari Pengguna
# Tujuan: Memakai input(), konversi tipe data, dan operasi aritmatika
# ==========================================

# ⚠️ ATURAN EMAS: input() SELALU menghasilkan str,
#    meskipun pengguna mengetik angka!

nama = input("Masukkan nama: ")              # tetap str (teks)
umur = int(input("Masukkan umur: "))         # str dikonversi menjadi int

print("Halo,", nama)
print("Tahun depan usiamu", umur + 1, "tahun")

# ==========================================
# CONTOH OUTPUT (input: Dimas, 19):
#   Masukkan nama: Dimas
#   Masukkan umur: 19
#   Halo, Dimas
#   Tahun depan usiamu 20 tahun
#
# KONVERSI TIPE DATA (CASTING):
# - int()   -> mengubah str menjadi bilangan bulat
# - float() -> mengubah str menjadi bilangan desimal
# - str()   -> mengubah angka menjadi teks
#
# TUGAS:
# 1. Hapus int() pada baris umur, lalu jalankan.
#    Amati error: TypeError (str tidak bisa dijumlah dengan int)
# 2. Ubah umur + 1 menjadi umur - 1 untuk melihat usia tahun lalu.
# ==========================================