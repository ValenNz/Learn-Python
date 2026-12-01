# ==========================================
# Latihan 4: Percabangan if-elif-else
# Tujuan: Menentukan kategori nilai ujian dengan kondisi bertingkat
# ==========================================

nilai = int(input("Masukkan nilai ujian (0-100): "))

# ⚠️ URUTAN PENTING: cek dari nilai TERBESAR dulu!
#    Program berhenti mengecek begitu ada kondisi yang True.
if nilai >= 85:
    kategori = "A"
elif nilai >= 70:
    kategori = "B"
elif nilai >= 55:
    kategori = "C"
else:
    kategori = "D"

print("Kategori nilai kamu:", kategori)

# ==========================================
# CONTOH OUTPUT (input: 78):
#   Masukkan nilai ujian (0-100): 78
#   Kategori nilai kamu: B
#
# TABEL KATEGORI:
#   85 - 100 -> A
#   70 - 84  -> B
#   55 - 69  -> C
#   0  - 54  -> D
#
# UJI KONDISI BATAS (wajib dicoba!):
#   85 -> A    70 -> B    55 -> C    54 -> D
#   84 -> B    69 -> C    0  -> D    100 -> A
#
# TUGAS:
# 1. Tukar urutan menjadi "if nilai >= 55" paling atas.
#    Masukkan nilai 90. Mengapa hasilnya jadi C, bukan A?
# 2. Jelaskan mengapa kita tidak perlu menulis "elif nilai >= 70 and nilai < 85".
# ==========================================