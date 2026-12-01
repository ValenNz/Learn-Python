# ==========================================
# STUDI KASUS: Rekap Produksi Harian Lini Perakitan
# ==========================================

# ==========================================
# ANALISIS SUB-MASALAH & POLA:
#
# 1. Total produksi & rata-rata per hari
#    → Pola: Akumulator + Pencacah
#    → Variabel: total_produksi = 0, banyak_hari = 0
#
# 2. Hari mencapai target (>= 100)
#    → Pola: Pencacah + Penyaringan
#    → Variabel: hari_mencapai_target = 0
#    → Tambahan (tantangan): total_target = 0
#
# 3. Produksi tertinggi + nomor hari
#    → Pola: Nilai Ekstrem
#    → Variabel: tertinggi = None, hari_tertinggi = 0
#
# 4. Produksi terendah + nomor hari
#    → Pola: Nilai Ekstrem
#    → Variabel: terendah = None, hari_terendah = 0
# ==========================================

# Konstanta
TARGET = 100
PENANDA = -1

# Inisialisasi variabel
banyak_hari = 0
total_produksi = 0
hari_mencapai_target = 0
total_target = 0          # Tambahan untuk tantangan: total hari yang mencapai target

tertinggi = None
hari_tertinggi = 0
terendah = None
hari_terendah = 0

# Baca data PERTAMA sebelum while
produksi = int(input(f"Produksi hari ke-{banyak_hari + 1} (-1 untuk selesai): "))

while produksi != PENANDA:
    banyak_hari += 1
    
    # Pola 1: Akumulator (total produksi)
    total_produksi += produksi
    
    # Pola 2: Penyaringan + Pencacah (hari mencapai target)
    if produksi >= TARGET:
        hari_mencapai_target += 1
        total_target += produksi    # Tambahan untuk tantangan
    
    # Pola 3: Nilai Ekstrem (tertinggi)
    if tertinggi is None or produksi > tertinggi:
        tertinggi = produksi
        hari_tertinggi = banyak_hari
    
    # Pola 4: Nilai Ekstrem (terendah)
    if terendah is None or produksi < terendah:
        terendah = produksi
        hari_terendah = banyak_hari
    
    # Baca data BERIKUTNYA di akhir blok
    produksi = int(input(f"Produksi hari ke-{banyak_hari + 1} (-1 untuk selesai): "))

# Tampilkan hasil
print("\n=== REKAP PRODUKSI ===")
if banyak_hari == 0:
    print("Belum ada data produksi.")
else:
    rata_rata = total_produksi / banyak_hari
    print(f"Banyak hari              : {banyak_hari}")
    print(f"Total produksi           : {total_produksi}")
    print(f"Rata-rata per hari       : {rata_rata:.2f}")
    print(f"Hari mencapai target ({TARGET}): {hari_mencapai_target}")
    print(f"Tertinggi                : {tertinggi} unit (hari ke-{hari_tertinggi})")
    print(f"Terendah                 : {terendah} unit (hari ke-{hari_terendah})")
    
    # ==========================================
    # TANTANGAN TAMBAHAN:
    # Rata-rata produksi HANYA dari hari yang mencapai target
    # ==========================================
    print("\n--- STATISTIK HARI MENCAPAI TARGET ---")
    if hari_mencapai_target == 0:
        print("Tidak ada hari yang mencapai target.")
    else:
        rata_target = total_target / hari_mencapai_target
        print(f"Total produksi hari mencapai target : {total_target}")
        print(f"Rata-rata produksi hari target      : {rata_target:.2f}")

# ==========================================
# Data uji 1: 120, 95, 70, 100, 80, -1
# Output:
#   Banyak hari              : 5
#   Total produksi           : 465
#   Rata-rata per hari       : 93.00
#   Hari mencapai target (100): 2
#   Tertinggi                : 120 unit (hari ke-1)
#   Terendah                 : 70 unit (hari ke-3)
#   --- STATISTIK HARI MENCAPAI TARGET ---
#   Total produksi hari mencapai target : 220
#   Rata-rata produksi hari target      : 110.00
#
# Data uji 2: langsung -1
# Output:
#   === REKAP PRODUKSI ===
#   Belum ada data produksi.
# ==========================================