# ==========================================
# studi_kasus.py - Peringkat Nilai Akhir Mahasiswa (LENGKAP)
# ==========================================

def hitung_akhir(baris):
    """Menghitung nilai akhir dari [uts, tugas, uas]
    Bobot: UTS 30%, Tugas 30%, UAS 40%
    """
    return round(baris[0] * 0.3 + baris[1] * 0.3 + baris[2] * 0.4, 2)

def hitung_rata(data):
    """Menghitung rata-rata (pola akumulator)"""
    total = 0
    for x in data:
        total += x
    return total / len(data)

def cari_indeks_maks(data, mulai):
    """Mencari indeks nilai terbesar dari indeks 'mulai' sampai akhir
    (pola nilai ekstrem)
    """
    idx_maks = mulai
    for i in range(mulai + 1, len(data)):
        if data[i] > data[idx_maks]:
            idx_maks = i
    return idx_maks

def tukar(data, i, j):
    """Menukar elemen pada indeks i dan j (plan penukaran)"""
    data[i], data[j] = data[j], data[i]

def urutkan_peringkat(nama, akhir):
    """Selection sort menurun untuk kedua list secara paralel
    Setiap kali nilai ditukar, nama juga ditukar
    """
    n = len(akhir)
    for i in range(n - 1):
        idx_maks = i
        for j in range(i + 1, n):
            if akhir[j] > akhir[idx_maks]:
                idx_maks = j
        if idx_maks != i:
            tukar(akhir, i, idx_maks)
            tukar(nama, i, idx_maks)  # WAJIB: nama ikut ditukar!

# TANTANGAN TAMBAHAN
def rata_per_komponen(komponen):
    """Menghitung rata-rata per kolom (penelusuran bersarang)
    Mengembalikan list [rata_UTS, rata_tugas, rata_UAS]
    """
    hasil = []
    for j in range(len(komponen[0])):
        total = 0
        for i in range(len(komponen)):
            total += komponen[i][j]
        hasil.append(round(total / len(komponen), 2))
    return hasil

# ==========================================
# PROGRAM UTAMA
# ==========================================

# 1. Baca jumlah mahasiswa
jumlah = int(input("Jumlah mahasiswa: "))

# 2. Siapkan list kosong
nama = []
komponen = []

# 3. Baca data setiap mahasiswa
for i in range(jumlah):
    print(f"\nMahasiswa ke-{i + 1}")
    n = input("Nama: ")
    uts = float(input("UTS: "))
    tugas = float(input("Tugas: "))
    uas = float(input("UAS: "))
    
    nama.append(n)
    komponen.append([uts, tugas, uas])

# 4. Hitung nilai akhir untuk setiap mahasiswa
akhir = []
for baris in komponen:
    akhir.append(hitung_akhir(baris))

# 5. Urutkan peringkat (selection sort menurun)
urutkan_peringkat(nama, akhir)

# 6. Tampilkan peringkat
print("\nPeringkat kelas:")
for i in range(len(nama)):
    print(f"{i + 1}. {nama[i]} {akhir[i]}")

# 7. Rata-rata kelas
rata_kelas = hitung_rata(akhir)
print(f"Rata-rata kelas: {round(rata_kelas, 2)}")

# 8. Mahasiswa remedial
print("Perlu remedial (nilai akhir < 70):")
ada_remedial = False
for i in range(len(akhir)):
    if akhir[i] < 70:
        print(f"- {nama[i]} ({akhir[i]})")
        ada_remedial = True
if not ada_remedial:
    print("- tidak ada")

# 9. TANTANGAN: Rata-rata per komponen
print("\n--- TANTANGAN: Rata-rata per Komponen ---")
rata_komp = rata_per_komponen(komponen)
print(f"Rata-rata UTS   : {rata_komp[0]}")
print(f"Rata-rata Tugas : {rata_komp[1]}")
print(f"Rata-rata UAS   : {rata_komp[2]}")

# ==========================================
# CONTOH OUTPUT:
# Jumlah mahasiswa: 4
#
# Mahasiswa ke-1
# Nama: Rani
# UTS: 85
# Tugas: 90
# UAS: 88
#
# Mahasiswa ke-2
# Nama: Dimas
# UTS: 60
# Tugas: 70
# UAS: 62
#
# Mahasiswa ke-3
# Nama: Sinta
# UTS: 92
# Tugas: 88
# UAS: 95
#
# Mahasiswa ke-4
# Nama: Bayu
# UTS: 70
# Tugas: 65
# UAS: 72
#
# Peringkat kelas:
# 1. Sinta 92.0
# 2. Rani 87.7
# 3. Bayu 69.3
# 4. Dimas 63.8
# Rata-rata kelas: 78.2
# Perlu remedial (nilai akhir < 70):
# - Bayu (69.3)
# - Dimas (63.8)
#
# --- TANTANGAN: Rata-rata per Komponen ---
# Rata-rata UTS   : 76.75
# Rata-rata Tugas : 78.25
# Rata-rata UAS   : 79.25
#
# PENJELASAN PERHITUNGAN:
# Rani: 85*0.3 + 90*0.3 + 88*0.4 = 25.5 + 27 + 35.2 = 87.7
# Dimas: 60*0.3 + 70*0.3 + 62*0.4 = 18 + 21 + 24.8 = 63.8
# Sinta: 92*0.3 + 88*0.3 + 95*0.4 = 27.6 + 26.4 + 38 = 92.0
# Bayu: 70*0.3 + 65*0.3 + 72*0.4 = 21 + 19.5 + 28.8 = 69.3
#
# UJI COBA:
# 1. Masukkan jumlah mahasiswa = 0
#    -> Error: ZeroDivisionError di hitung_rata
#    -> Solusi: tambahkan validasi if len(akhir) == 0
#
# 2. Masukkan semua nilai < 70
#    -> Semua mahasiswa perlu remedial
#
# 3. Masukkan semua nilai sama
#    -> Peringkat tetap sesuai urutan input (stabil)
# ==========================================