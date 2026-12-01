# ==========================================
# Latihan 5: Penyaringan
# Tujuan: Hanya memproses data yang memenuhi syarat
# ==========================================

TARGET = 50
HARI = 10

# Inisialisasi variabel (hanya untuk data yang lolos)
total_lolos = 0
banyak_lolos = 0

for hari in range(1, HARI + 1):
    produksi = int(input(f"Produksi hari ke-{hari}: "))
    # Pola Penyaringan: hanya data >= TARGET yang diproses
    if produksi >= TARGET:
        total_lolos = total_lolos + produksi       # Akumulator
        banyak_lolos = banyak_lolos + 1            # Pencacah

# Penanganan kasus tidak ada data yang lolos
if banyak_lolos == 0:
    print("Tidak ada hari yang mencapai target.")
else:
    rata = round(total_lolos / banyak_lolos, 2)
    print("Hari mencapai target:", banyak_lolos)
    print("Total unit pada hari tersebut:", total_lolos)
    print("Rata-rata unit pada hari tersebut:", rata)

# ==========================================
# Data uji: 48, 52, 39, 61, 55, 44, 58, 36, 63, 50
# Output (TARGET=50):
#   Hari mencapai target: 6
#   Total unit: 339
#   Rata-rata: 56.5
#
# Ubah TARGET=100 → "Tidak ada hari yang mencapai target."
#
# TUGAS: Apa yang terjadi jika blok "if banyak_lolos == 0" dihapus
#        dan TARGET = 100? → ZeroDivisionError!
# ==========================================