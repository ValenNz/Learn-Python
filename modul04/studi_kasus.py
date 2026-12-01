# ==========================================
# STUDI KASUS: Kalkulator Nilai Akhir Mahasiswa
# Lengkap dengan validasi input dan tantangan tambahan
# ==========================================

# ==========================================
# DEFINISI FUNGSI
# ==========================================

def nilai_valid(n):
    """Memeriksa apakah nilai berada di rentang 0-100
    Mengembalikan True jika valid, False jika tidak
    """
    return 0 <= n <= 100

def baca_nilai(label):
    """Membaca nilai dari pengguna dan mengulang selama tidak valid
    Parameter:
        label: teks prompt yang ditampilkan ke pengguna
    Mengembalikan: nilai float yang sudah valid (0-100)
    """
    while True:
        nilai = float(input(label))
        if nilai_valid(nilai):
            return nilai
        print("Nilai harus 0 sampai 100.")

def nilai_akhir(tugas, uts, uas):
    """Menghitung nilai akhir sesuai bobot:
    Tugas 30%, UTS 30%, UAS 40%
    """
    return tugas * 0.3 + uts * 0.3 + uas * 0.4

def nilai_huruf(na):
    """Menentukan nilai huruf berdasarkan Nilai Akhir (NA)
    NA >= 85 -> A
    70 <= NA < 85 -> B
    55 <= NA < 70 -> C
    NA < 55 -> D
    """
    if na >= 85:
        return "A"
    elif na >= 70:
        return "B"
    elif na >= 55:
        return "C"
    else:
        return "D"

def rata_rata(total, banyak):
    """TANTANGAN TAMBAHAN:
    Menghitung rata-rata dengan aman terhadap pembagian dengan nol
    Jika banyak == 0, mengembalikan 0
    """
    if banyak == 0:
        return 0
    return total / banyak

# ==========================================
# PROGRAM UTAMA
# ==========================================

# Baca jumlah mahasiswa
jumlah_mahasiswa = int(input("Jumlah mahasiswa: "))

# Inisialisasi variabel untuk rekap akhir
jumlah_lulus = 0
total_na = 0  # Untuk menghitung rata-rata NA seluruh kelas

# Proses setiap mahasiswa
for i in range(jumlah_mahasiswa):
    print(f"\nMahasiswa ke-{i + 1}")
    nama = input("Nama: ")
    
    # Baca nilai dengan validasi (memanggil fungsi baca_nilai)
    tugas = baca_nilai("Nilai tugas: ")
    uts = baca_nilai("Nilai UTS: ")
    uas = baca_nilai("Nilai UAS: ")
    
    # Hitung nilai akhir dan huruf
    na = nilai_akhir(tugas, uts, uas)
    huruf = nilai_huruf(na)
    
    # Tampilkan hasil per mahasiswa
    # round(na, 2) untuk membulatkan ke 2 angka desimal
    print(f"{nama} -> NA: {round(na, 1)} | Huruf: {huruf}")
    
    # Hitung jumlah yang lulus (NA >= 55)
    if na >= 55:
        jumlah_lulus += 1
    
    # Akumulator untuk rata-rata NA kelas
    total_na += na

# Tampilkan rekap akhir
print(f"\nJumlah lulus: {jumlah_lulus} dari {jumlah_mahasiswa}")

# TANTANGAN TAMBAHAN: rata-rata NA seluruh kelas
rata_na_kelas = rata_rata(total_na, jumlah_mahasiswa)
print(f"Rata-rata NA kelas: {round(rata_na_kelas, 2)}")

# ==========================================
# CONTOH OUTPUT:
# Jumlah mahasiswa: 2
#
# Mahasiswa ke-1
# Nama: Rani
# Nilai tugas: 80
# Nilai UTS: 75
# Nilai UAS: 90
# Rani -> NA: 82.5 | Huruf: B
#
# Mahasiswa ke-2
# Nama: Dimas
# Nilai tugas: 60
# Nilai UTS: 120
# Nilai harus 0 sampai 100.
# Nilai UTS: 50
# Nilai UAS: 45
# Dimas -> NA: 51.0 | Huruf: D
#
# Jumlah lulus: 1 dari 2
# Rata-rata NA kelas: 66.75
#
# PENJELASAN PERHITUNGAN:
# Rani: 80*0.3 + 75*0.3 + 90*0.4 = 24 + 22.5 + 36 = 82.5 (B, Lulus)
# Dimas: 60*0.3 + 50*0.3 + 45*0.4 = 18 + 15 + 18 = 51.0 (D, Tidak Lulus)
# Rata-rata: (82.5 + 51.0) / 2 = 66.75
#
# UJI COBA:
# 1. Masukkan jumlah mahasiswa = 0
#    -> Program tidak error, rata-rata = 0 (aman karena fungsi rata_rata)
#
# 2. Masukkan nilai di luar 0-100
#    -> Program meminta ulang sampai valid
#
# 3. Masukkan semua mahasiswa dengan nilai < 55
#    -> Jumlah lulus: 0 dari N
# ==========================================