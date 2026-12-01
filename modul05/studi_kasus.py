# ==========================================
# studi_kasus.py - Rekap Nilai Kelas (LENGKAP)
# ==========================================

# ==========================================
# DEFINISI FUNGSI
# ==========================================

def hitung_rata(data):
    """Menghitung rata-rata dari list nilai (pola akumulator)"""
    total = 0
    for x in data:
        total = total + x
    return total / len(data)

def cari_tertinggi(data):
    """Mencari nilai tertinggi beserta indeksnya (pola nilai ekstrem)
    Mengembalikan tuple (nilai, indeks)
    """
    tertinggi = data[0]
    idx_tertinggi = 0
    
    for i in range(len(data)):
        if data[i] > tertinggi:
            tertinggi = data[i]
            idx_tertinggi = i
    
    return (tertinggi, idx_tertinggi)

def cari_nama(daftar, target):
    """Mencari nama dalam list (pencarian linier berpenanda)
    Mengembalikan indeks jika ditemukan, -1 jika tidak
    """
    posisi = -1
    i = 0
    while i < len(daftar) and posisi == -1:
        if daftar[i] == target:
            posisi = i
        i = i + 1
    return posisi

# TANTANGAN TAMBAHAN
def hitung_lulus(data):
    """Mengembalikan tuple (jumlah_lulus, jumlah_remedial)"""
    lulus = 0
    remedial = 0
    for x in data:
        if x >= 70:
            lulus += 1
        else:
            remedial += 1
    return (lulus, remedial)

# ==========================================
# PROGRAM UTAMA
# ==========================================

# 1. Baca jumlah mahasiswa
jumlah = int(input("Jumlah mahasiswa: "))

# 2. Siapkan dua list kosong yang sejajar
nama = []
nilai = []

# 3. Isi list dengan perulangan
for i in range(jumlah):
    n = input("Nama: ")
    nl = float(input("Nilai: "))
    nama.append(n)
    nilai.append(nl)

# 4. Hitung dan cetak rata-rata kelas
rata = hitung_rata(nilai)
print(f"\nRata-rata kelas: {round(rata, 2)}")

# 5. Cari nilai tertinggi dengan unpacking tuple
tinggi, idx = cari_tertinggi(nilai)
print(f"Nilai tertinggi: {tinggi} oleh {nama[idx]}")

# 6. Telusuri list untuk mencari mahasiswa remedial
print("Perlu remedial (nilai < 70):")
ada_remedial = False
for i in range(len(nilai)):
    if nilai[i] < 70:
        print(f"- {nama[i]} ({nilai[i]})")
        ada_remedial = True
if not ada_remedial:
    print("- tidak ada")

# 7. Cari nama mahasiswa
print()
cari = input("Cari nama mahasiswa: ")
hasil = cari_nama(nama, cari)
if hasil == -1:
    print(f"{cari} tidak terdaftar")
else:
    print(f"{cari} mendapat nilai {nilai[hasil]}")

# 8. TANTANGAN: Tampilkan persentase kelulusan
lulus, remedial = hitung_lulus(nilai)
persen = (lulus / jumlah) * 100
print(f"\nPersentase kelulusan: {round(persen, 2)}% ({lulus} dari {jumlah} mahasiswa)")

# ==========================================
# CONTOH OUTPUT:
# Jumlah mahasiswa: 4
# Nama: Rani
# Nilai: 85
# Nama: Dimas
# Nilai: 62
# Nama: Sinta
# Nilai: 91
# Nama: Bayu
# Nilai: 68
#
# Rata-rata kelas: 76.5
# Nilai tertinggi: 91.0 oleh Sinta
# Perlu remedial (nilai < 70):
# - Dimas (62.0)
# - Bayu (68.0)
#
# Cari nama mahasiswa: Sinta
# Sinta mendapat nilai 91.0
#
# Persentase kelulusan: 50.0% (2 dari 4 mahasiswa)
#
# UJI COBA:
# 1. Masukkan jumlah mahasiswa = 0
#    -> Error: ZeroDivisionError di hitung_rata
#    -> Solusi: tambahkan validasi if len(data) == 0
#
# 2. Masukkan semua nilai < 70
#    -> "Perlu remedial" menampilkan semua nama
#    -> Persentase kelulusan: 0%
#
# 3. Cari nama yang tidak ada
#    -> "tidak terdaftar"
# ==========================================