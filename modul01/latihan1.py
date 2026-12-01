# ==========================================
# Latihan 1: Deklarasi Variabel dan Tipe Data
# Tujuan: Membuat variabel dan memeriksa tipe datanya
# ==========================================

# Deklarasi variabel (Python tidak perlu menulis tipe data secara eksplisit)
nama = "Aurora"              # str   -> teks
umur = 21                    # int   -> bilangan bulat
tinggi_badan = 165.0         # float -> bilangan desimal
adalah_mahasiswa = True      # bool  -> nilai logika True/False

# print() -> menampilkan keluaran ke layar
print(nama, umur, tinggi_badan, adalah_mahasiswa)

# type() -> memeriksa tipe data sebuah variabel
print(type(nama))
print(type(umur))
print(type(tinggi_badan))
print(type(adalah_mahasiswa))

# ==========================================
# OUTPUT YANG DIHARAPKAN:
#   Aurora 21 165.0 True
#   <class 'str'>
#   <class 'int'>
#   <class 'float'>
#   <class 'bool'>
#
# CATATAN PENTING:
# - Variabel  : nilai yang bisa diubah selama program berjalan
# - Konstanta : nilai yang tidak diubah, ditulis KAPITAL (contoh: PI = 3.14)
# - Python case-sensitive: 'nama', 'Nama', dan 'NAMA' adalah 3 variabel berbeda
# - Python tidak punya tipe 'char'; satu huruf seperti "A" tetap bertipe str
#
# TUGAS:
# 1. Ubah umur menjadi "21" (dengan tanda kutip), lalu jalankan.
#    Apa tipe datanya sekarang? Mengapa berbeda?
# 2. Tambahkan variabel huruf = "A", lalu cetak type(huruf).
# ==========================================