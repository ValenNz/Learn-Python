# ==========================================
# Latihan 5: Pengenalan Rekursi
# Tujuan: Membuat fungsi rekursif sederhana
#         dan mengenali base case + recursive case
# ==========================================

def faktorial(n):
    """Menghitung n! (n faktorial) secara rekursif
    Contoh: 5! = 5 × 4 × 3 × 2 × 1 = 120
    """
    # Base case: kondisi berhenti
    if n == 0:
        return 1
    
    # Recursive case: memanggil diri sendiri dengan n-1
    return n * faktorial(n - 1)

def hitung_mundur(n):
    """Menghitung mundur dari n sampai 0 secara rekursif"""
    # Base case
    if n == 0:
        print("Mulai!")
    else:
        # Recursive case
        print(n)
        hitung_mundur(n - 1)

# Uji fungsi
print("5! =", faktorial(5))
hitung_mundur(3)

# ==========================================
# OUTPUT YANG DIHARAPKAN:
# 5! = 120
# 3
# 2
# 1
# Mulai!
#
# TUGAS:
# 1. Tandai base case pada kedua fungsi:
#    - faktorial: if n == 0: return 1
#    - hitung_mundur: if n == 0: print("Mulai!")
#
# 2. Tandai recursive case pada kedua fungsi:
#    - faktorial: return n * faktorial(n - 1)
#    - hitung_mundur: hitung_mundur(n - 1)
#
# 3. Coba HAPUS base case pada hitung_mundur,
#    lalu jalankan dengan hitung_mundur(3).
#    Amati pesan error yang muncul:
#    -> RecursionError: maximum recursion depth exceeded
#
# PENJELASAN REKURSI FAKTORIAL(5):
# faktorial(5) = 5 * faktorial(4)
#              = 5 * 4 * faktorial(3)
#              = 5 * 4 * 3 * faktorial(2)
#              = 5 * 4 * 3 * 2 * faktorial(1)
#              = 5 * 4 * 3 * 2 * 1 * faktorial(0)
#              = 5 * 4 * 3 * 2 * 1 * 1
#              = 120
# ==========================================