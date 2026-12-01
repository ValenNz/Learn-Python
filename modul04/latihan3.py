# ==========================================
# Latihan 3: return di Dalam Percabangan
# Tujuan: Membuat fungsi yang mengembalikan nilai berbeda
#         sesuai kondisi, termasuk fungsi boolean
# ==========================================

def nilai_huruf(nilai):
    """Menentukan nilai huruf berdasarkan nilai numerik"""
    if nilai >= 85:
        return "A"
    elif nilai >= 70:
        return "B"
    elif nilai >= 55:
        return "C"
    return "D"  # Tidak perlu else, karena ini sudah kondisi terakhir

def lulus(nilai):
    """Memeriksa apakah nilai memenuhi syarat kelulusan (>= 55)"""
    return nilai >= 55  # Langsung mengembalikan True/False

# Proses 3 mahasiswa
for i in range(3):
    n = int(input("Nilai: "))
    
    # Fungsi lulus() bisa langsung dipakai sebagai kondisi if
    # karena ia mengembalikan nilai boolean
    if lulus(n):
        status = "Lulus"
    else:
        status = "Tidak lulus"
    
    print(n, "->", nilai_huruf(n), "|", status)

# ==========================================
# CONTOH OUTPUT (input: 90, 72, 40):
# Nilai: 90
# 90 -> A | Lulus
# Nilai: 72
# 72 -> B | Lulus
# Nilai: 40
# 40 -> D | Tidak lulus
#
# PERTANYAAN:
# Mengapa fungsi lulus dapat langsung dipakai sebagai kondisi if?
# -> Karena fungsi mengembalikan nilai boolean (True/False),
#    yang merupakan tipe data yang dibutuhkan oleh if.
#
# UJI COBA:
# 1. Coba masukkan nilai 55, 85, 84, 70, 69, 54
# 2. Bandingkan dengan tabel:
#    85+ -> A (Lulus)
#    70-84 -> B (Lulus)
#    55-69 -> C (Lulus)
#    <55 -> D (Tidak lulus)
# ==========================================