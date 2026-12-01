# ==========================================
# Latihan 6: Nilai Ekstrem dan Jebakan Inisialisasi
# Tujuan: Mencari laba tertinggi dengan benar (termasuk data negatif)
# ==========================================

# ✅ Cara aman: gunakan None sebagai penanda "belum ada data"
tertinggi = None
bulan_tertinggi = 0

for bulan in range(1, 7):
    laba = int(input(f"Laba bulan {bulan} (juta): "))
    
    # Kondisi: jika tertinggi belum ada ATAU laba saat ini lebih besar
    if tertinggi is None or laba > tertinggi:
        tertinggi = laba
        bulan_tertinggi = bulan

print(f"Laba tertinggi: {tertinggi} juta (bulan ke-{bulan_tertinggi})")

# ==========================================
# Data uji 1 (rugi semua): -5, -3, -8, -2, -9, -4
# Output yang diharapkan:
#   Laba tertinggi: -2 juta (bulan ke-4)
#
# Data uji 2 (positif semua): 10, 25, 15, 30, 20, 5
# Output yang diharapkan:
#   Laba tertinggi: 30 juta (bulan ke-4)
#
# CATATAN: Jangan pernah inisialisasi tertinggi = 0
#          karena akan salah jika semua data negatif!
# ==========================================