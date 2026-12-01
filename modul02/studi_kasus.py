# 1. Inisialisasi variabel penampung
total_nilai = 0
tertinggi = 0
terendah = float('inf')  # Nilai awal tak hingga agar nilai pertama pasti lebih kecil
jumlah_lulus = 0
jumlah_remedial = 0
jumlah_tidak_lulus = 0

# 2. Input jumlah mahasiswa
jumlah_mahasiswa = int(input("Jumlah mahasiswa: "))
print("-" * 30)

# 3. Perulangan utama sebanyak jumlah mahasiswa
for i in range(1, jumlah_mahasiswa + 1):
    # 4. Validasi input menggunakan while
    nilai = float(input(f"Nilai mahasiswa ke-{i}: "))
    while nilai < 0 or nilai > 100:
        print("⚠️ Nilai harus 0-100, coba lagi!")
        nilai = float(input(f"Nilai mahasiswa ke-{i}: "))
    
    # 5. Percabangan Bertingkat untuk kategori
    if nilai >= 60:
        if nilai >= 85:
            kategori = "Lulus Sangat Baik"
        else:
            kategori = "Lulus"
        jumlah_lulus += 1
    else:
        if nilai >= 40:
            kategori = "Remedial"
            jumlah_remedial += 1
        else:
            kategori = "Tidak Lulus"
            jumlah_tidak_lulus += 1
            
    print(f"Kategori: {kategori}")
    
    # 6. Update statistik
    total_nilai += nilai
    if nilai > tertinggi:
        tertinggi = nilai
    if nilai < terendah:
        terendah = nilai

# 7. Hitung rata-rata (hindari division by zero)
if jumlah_mahasiswa > 0:
    rata_rata = total_nilai / jumlah_mahasiswa
else:
    rata_rata = 0

# 8. Tampilkan Rekap Akhir
print("\n" + "=" * 30)
print("=== REKAP KUIS KELAS ===")
print(f"Rata-rata   : {rata_rata:.1f}")
print(f"Tertinggi   : {tertinggi:g}")
print(f"Terendah    : {terendah:g}") # Tantangan tambahan terpenuhi
print(f"Lulus       : {jumlah_lulus} mahasiswa")
print(f"Remedial    : {jumlah_remedial} mahasiswa")
print(f"Tidak Lulus : {jumlah_tidak_lulus} mahasiswa")
print("=" * 30)