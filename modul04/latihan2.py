# ==========================================
# Latihan 2: Fungsi dengan return
# Tujuan: Membuat fungsi yang mengembalikan nilai,
#         lalu memakai nilai tersebut dalam perhitungan
# ==========================================

def celsius_ke_fahrenheit(c):
    """Mengkonversi suhu Celsius ke Fahrenheit"""
    return c * 9 / 5 + 32

def luas_persegi_panjang(p, l):
    """Menghitung luas persegi panjang"""
    return p * l

# Konversi suhu
suhu = float(input("Suhu (Celsius): "))
f = celsius_ke_fahrenheit(suhu)
print("Fahrenheit:", f)

# Hitung luas dua ruangan
luas_kamar = luas_persegi_panjang(4, 3)
luas_dapur = luas_persegi_panjang(3, 2)
print("Luas kamar:", luas_kamar)
print("Luas dapur:", luas_dapur)
print("Total luas:", luas_kamar + luas_dapur)

# ==========================================
# CONTOH OUTPUT (input: 30):
# Suhu (Celsius): 30
# Fahrenheit: 86.0
# Luas kamar: 12
# Luas dapur: 6
# Total luas: 18
#
# PERTANYAAN:
# Mengapa hasil kedua pemanggilan luas_persegi_panjang
# dapat langsung dijumlahkan?
# -> Karena fungsi memakai return (bukan print),
#    sehingga hasilnya bisa disimpan di variabel
#    dan digunakan dalam operasi aritmatika.
#
# UJI COBA:
# Ubah return menjadi print di fungsi luas_persegi_panjang.
# Apa yang terjadi pada baris "Total luas"?
# -> Error: TypeError karena print() mengembalikan None
# ==========================================