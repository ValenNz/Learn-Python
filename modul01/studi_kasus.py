# 1. Input data mahasiswa
nama = input("Masukkan nama mahasiswa: ") 

# 2. Validasi input menggunakan try-except agar program tidak error
try:
    nilai_akhir = float(input("Masukkan nilai akhir (0-100): "))
except ValueError:
    print("Input tidak valid! Nilai harus berupa angka.")
    exit() # Menghentikan program jika input salah

# 3. Cek apakah nilai berada dalam rentang 0-100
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

    # 6. Menampilkan hasil menggunakan f-string
    # :g berfungsi membuang .0 pada nilai bulat (misal: 72.0 menjadi 72)
    print(f"\n{nama} dengan nilai akhir {nilai_akhir:g} (Grade {grade}) dinyatakan {status}")