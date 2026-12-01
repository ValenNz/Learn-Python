# ==========================================
# Latihan 3: Perulangan while
# Tujuan: Memahami while untuk pengulangan yang ditentukan input pengguna
# ==========================================

total = 0
# Input PERTAMA di luar while (untuk inisialisasi kondisi)
angka = int(input("Masukkan angka (0 untuk berhenti): "))

while angka != 0:
    total = total + angka
    # Input BERIKUTNYA di dalam while (agar variabel 'angka' berubah)
    angka = int(input("Masukkan angka (0 untuk berhenti): "))

print("Total semua angka:", total)

# ==========================================
# UJI COBA:
# Input: 10, 20, 5, 0
# Output yang diharapkan:
#   Masukkan angka (0 untuk berhenti): 10
#   Masukkan angka (0 untuk berhenti): 20
#   Masukkan angka (0 untuk berhenti): 5
#   Masukkan angka (0 untuk berhenti): 0
#   Total semua angka: 35
#
# TUGAS: Hapus baris input kedua di dalam while,
#        jalankan, lalu amati apa yang terjadi.
#        Hentikan dengan Ctrl + C.
#        (Ini akan menyebabkan infinite loop!)
# ==========================================