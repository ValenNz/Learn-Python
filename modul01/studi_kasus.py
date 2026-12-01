# ==========================================
# STUDI KASUS (VERSI PENGEMBANGAN)
# Tambahan:
#   1. Validasi input non-angka (try-except)
#   2. Validasi rentang nilai 0-100
# ==========================================

# 1. Input nama
nama = input("Masukkan nama mahasiswa: ")

# 2. Input nilai dengan penanganan error
#    try-except mencegah program crash jika user mengetik huruf
try:
    nilai_akhir = float(input("Masukkan nilai akhir (0-100): "))
except ValueError:
    print("Input tidak valid! Nilai harus berupa angka.")
    exit()      # menghentikan program karena data tidak bisa diproses

# 3. Validasi rentang nilai
if nilai_akhir < 0 or nilai_akhir > 100:
    print("Nilai di luar rentang! Masukkan angka antara 0 sampai 100.")
else:
    # 4. Menentukan status kelulusan
    if nilai_akhir >= 60:
        status = "LULUS"
    else:
        status = "TIDAK LULUS"

    # 5. Menentukan grade huruf
    if nilai_akhir >= 85:
        grade = "A"
    elif nilai_akhir >= 70:
        grade = "B"
    elif nilai_akhir >= 55:
        grade = "C"
    else:
        grade = "D"

    # 6. Menampilkan hasil
    print(f"{nama} dengan nilai akhir {nilai_akhir:g} (grade {grade}) dinyatakan {status}")

# ==========================================
# UJI COBA:
# 1. Input: Sinta, 72
#    -> Sinta dengan nilai akhir 72 (grade B) dinyatakan LULUS
#
# 2. Input: Budi, abc
#    -> Input tidak valid! Nilai harus berupa angka.
#
# 3. Input: Ani, 150
#    -> Nilai di luar rentang! Masukkan angka antara 0 sampai 100.
#
# 4. Input: Deni, -5
#    -> Nilai di luar rentang! Masukkan angka antara 0 sampai 100.
#
# TUGAS PENGEMBANGAN LANJUTAN:
#   Ubah validasi rentang memakai while agar program MEMINTA ULANG
#   nilai (bukan berhenti) saat input salah.
#   (Petunjuk: ini akan dipelajari di Modul Praktikum 2!)
# ==========================================