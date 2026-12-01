# ==========================================
# Latihan 7: Mengelompokkan Masalah
# Tujuan: Menguraikan masalah menjadi sub-masalah dan pola
# ==========================================

# ==========================================
# ANALISIS MASALAH (ditulis sebagai komentar di awal file):
# 
# Sub-masalah 1: Suhu tertinggi + urutan pencatatannya
#   → Pola: Nilai Ekstrem
#   → Variabel: tertinggi = None, urutan_tertinggi = 0
#
# Sub-masalah 2: Berapa kali suhu > 80
#   → Pola: Pencacah + Penyaringan
#   → Variabel: banyak_lebih_80 = 0
#
# Sub-masalah 3: Rata-rata suhu yang > 80
#   → Pola: Akumulator + Pencacah (di dalam if penyaringan)
#   → Variabel: total_lebih_80 = 0, banyak_lebih_80 (sudah ada)
# ==========================================

JUMLAH_PENCATATAN = 8
BATAS_SUHU = 80

# Inisialisasi semua variabel SEBELUM perulangan
tertinggi = None
urutan_tertinggi = 0
banyak_lebih_80 = 0
total_lebih_80 = 0

for i in range(1, JUMLAH_PENCATATAN + 1):
    suhu = int(input(f"Suhu pencatatan ke-{i}: "))
    
    # Pola Nilai Ekstrem: cari suhu tertinggi
    if tertinggi is None or suhu > tertinggi:
        tertinggi = suhu
        urutan_tertinggi = i
    
    # Pola Penyaringan + Akumulator/Pencacah: hanya suhu > 80
    if suhu > BATAS_SUHU:
        total_lebih_80 = total_lebih_80 + suhu
        banyak_lebih_80 = banyak_lebih_80 + 1

# Tampilkan hasil SETELAH perulangan selesai
print(f"Suhu tertinggi: {tertinggi} (pencatatan ke-{urutan_tertinggi})")

# Penanganan kasus tidak ada suhu > 80
if banyak_lebih_80 == 0:
    print("Tidak ada suhu yang melebihi 80")
else:
    rata = round(total_lebih_80 / banyak_lebih_80, 2)
    print(f"Suhu melebihi 80: {banyak_lebih_80} kali")
    print(f"Rata-rata suhu yang melebihi 80: {rata}")

# ==========================================
# Data uji 1: 72, 85, 91, 68, 80, 77, 88, 95
# Output:
#   Suhu tertinggi: 95 (pencatatan ke-8)
#   Suhu melebihi 80: 4 kali
#   Rata-rata suhu yang melebihi 80: 89.75
#
# Data uji 2: 60, 55, 79, 70, 62, 65, 50, 71
# Output:
#   Suhu tertinggi: 79 (pencatatan ke-3)
#   Tidak ada suhu yang melebihi 80
#
# TUGAS: Mengapa suhu 80 pada pencatatan ke-5 TIDAK dihitung?
#        → Karena syaratnya "melebihi 80" (> 80), bukan "minimal 80" (>= 80)
# ==========================================