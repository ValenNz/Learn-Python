# ==========================================
# Latihan 4: Akumulator dan Pencacah
# Tujuan: Mengolah data produksi harian 10 hari
# ==========================================

TARGET = 50
HARI = 10

# Inisialisasi variabel
total = 0          # Akumulator: mengumpulkan total produksi
di_bawah = 0       # Pencacah: menghitung hari di bawah target

for hari in range(1, HARI + 1):
    produksi = int(input(f"Produksi hari ke-{hari}: "))
    total = total + produksi
    if produksi < TARGET:
        di_bawah = di_bawah + 1

print("Total produksi:", total)
print("Rata-rata per hari:", total / HARI)
print("Hari di bawah target:", di_bawah)

# ==========================================
# Data uji: 48, 52, 39, 61, 55, 44, 58, 36, 63, 50
# Output yang diharapkan:
#   Total produksi: 506
#   Rata-rata per hari: 50.6
#   Hari di bawah target: 4
#
# TUGAS: Ubah TARGET = 55, perkirakan "Hari di bawah target"
#        Jawab: variabel mana akumulator, mana pencacah?
# ==========================================