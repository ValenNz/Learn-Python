# ==========================================
# Latihan 1: Fungsi Tanpa Nilai Kembalian
# Tujuan: Membuat prosedur yang dipanggil berkali-kali
#         dan fungsi yang memanggil fungsi lain
# ==========================================

def cetak_garis(panjang):
    """Mencetak garis '=' sepanjang parameter 'panjang'"""
    print("=" * panjang)

def kartu_nama(nama, prodi):
    """Mencetak kartu nama dengan memanggil fungsi cetak_garis"""
    cetak_garis(30)
    print("Nama :", nama)
    print("Prodi:", prodi)
    cetak_garis(30)

# Pemanggilan fungsi
kartu_nama("Rani", "Sistem Informasi")
kartu_nama("Dimas", "Sistem Informasi")

# ==========================================
# OUTPUT YANG DIHARAPKAN:
# ==============================
# Nama : Rani
# Prodi: Sistem Informasi
# ==============================
# ==============================
# Nama : Dimas
# Prodi: Sistem Informasi
# ==============================
#
# TUGAS:
# 1. Ubah argumen cetak_garis(30) menjadi cetak_garis(20)
#    di dalam fungsi kartu_nama.
#    Berapa baris kode yang perlu diubah agar kedua kartu ikut berubah?
#    -> Jawaban: hanya 1 baris (di dalam fungsi kartu_nama)
#
# 2. Mengapa fungsi kartu_nama tidak punya return?
#    -> Karena tugasnya hanya MENAMPILKAN ke layar,
#       bukan MENGIRIM nilai ke bagian lain program.
#
# CATATAN:
# - Fungsi tanpa return disebut "prosedur" atau "fungsi void"
# - Secara teknis, ia tetap mengembalikan None
# ==========================================
