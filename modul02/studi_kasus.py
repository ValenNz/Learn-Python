# ==========================================
# STUDI KASUS: Rekap Nilai Kuis Kelas
# Lengkap dengan validasi input & tantangan tambahan (nilai terendah)
# ==========================================

# 1. Inisialisasi variabel
total = 0
lulus = 0
remedial = 0
tidak_lulus = 0
tertinggi = 0
terendah = 100          # Inisialisasi dengan nilai tertinggi yang mungkin

# 2. Baca jumlah mahasiswa
jumlah_mahasiswa = int(input("Jumlah mahasiswa: "))

# 3. Perulangan utama sebanyak jumlah mahasiswa
for i in range(1, jumlah_mahasiswa + 1):
    # 4. Baca nilai mahasiswa ke-i
    nilai = int(input(f"Nilai mahasiswa ke-{i}: "))
    
    # 5. Validasi: minta ulang jika nilai di luar rentang 0-100
    while nilai < 0 or nilai > 100:
        print("Nilai harus 0-100, coba lagi")
        nilai = int(input(f"Nilai mahasiswa ke-{i}: "))
    
    # 6. Percabangan bertingkat untuk menentukan kategori
    if nilai >= 60:
        if nilai >= 85:
            kategori = "Lulus Sangat Baik"
        else:
            kategori = "Lulus"
        lulus += 1
    else:
        if nilai >= 40:
            kategori = "Remedial"
            remedial += 1
        else:
            kategori = "Tidak Lulus"
            tidak_lulus += 1
    
    print("Kategori:", kategori)
    
    # 7. Update total dan nilai tertinggi
    total += nilai
    if nilai > tertinggi:
        tertinggi = nilai
    
    # 8. Update nilai terendah (TANTANGAN TAMBAHAN)
    if nilai < terendah:
        terendah = nilai

# 9. Hitung rata-rata (hindari division by zero)
if jumlah_mahasiswa > 0:
    rata_rata = total / jumlah_mahasiswa
else:
    rata_rata = 0

# 10. Tampilkan rekap akhir
print("\n=== REKAP KUIS ===")
print(f"Rata-rata   : {rata_rata:.1f}")
print(f"Tertinggi   : {tertinggi}")
print(f"Terendah    : {terendah}")      # Tantangan tambahan
print(f"Lulus       : {lulus}")
print(f"Remedial    : {remedial}")
print(f"Tidak lulus: {tidak_lulus}")

# ==========================================
# UJI COBA:
# Input: jumlah_mahasiswa = 5
#        nilai = 80, 55, 120 (invalid → ulang → 90), 60, 30
#
# Output yang diharapkan:
#   Jumlah mahasiswa: 5
#   Nilai mahasiswa ke-1: 80
#   Kategori: Lulus
#   Nilai mahasiswa ke-2: 55
#   Kategori: Remedial
#   Nilai mahasiswa ke-3: 120
#   Nilai harus 0-100, coba lagi
#   Nilai mahasiswa ke-3: 90
#   Kategori: Lulus Sangat Baik
#   Nilai mahasiswa ke-4: 60
#   Kategori: Lulus
#   Nilai mahasiswa ke-5: 30
#   Kategori: Tidak Lulus
#
#   === REKAP KUIS ===
#   Rata-rata   : 63.0
#   Tertinggi   : 90
#   Terendah    : 30
#   Lulus       : 3
#   Remedial    : 1
#   Tidak lulus: 1
#
# CATATAN:
# - Rata-rata = (80 + 55 + 90 + 60 + 30) / 5 = 315 / 5 = 63.0
# - Nilai 120 tidak dihitung karena invalid, diganti 90
# ==========================================