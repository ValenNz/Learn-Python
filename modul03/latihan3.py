# ==========================================
# Latihan 3: Masukan Berpenanda (Sentinel)
# Tujuan: Pola baca dua kali + penanganan data kosong
# ==========================================

total = 0
banyak = 0

# Pembacaan PERTAMA sebelum while (untuk inisialisasi kondisi)
durasi = int(input("Waktu proses (menit, -1 selesai): "))

while durasi != -1:
    total = total + durasi
    banyak = banyak + 1
    # Pembacaan BERIKUTNYA di akhir blok (untuk data berikutnya)
    durasi = int(input("Waktu proses (menit, -1 selesai): "))

# Penanganan kasus data kosong (hindari ZeroDivisionError)
if banyak == 0:
    print("Belum ada data yang dimasukkan.")
else:
    print("Banyak data:", banyak)
    print("Rata-rata:", round(total / banyak, 2), "menit")

# ==========================================
# TUGAS:
# 1. Jalankan dengan input: 12, 15, 10, -1 → rata-rata 12.33
# 2. Jalankan langsung -1 → "Belum ada data yang dimasukkan."
# 3. Pindahkan input di akhir blok ke awal blok, jelaskan hasilnya
# ==========================================