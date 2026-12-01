# ==========================================
# Sub-masalah & Pola:
# 1. Total & rata-rata        -> Akumulator + Pencacah
# 2. Hari mencapai target     -> Pencacah + Penyaringan
# 3. Tertinggi                -> Nilai Ekstrem
# 4. Terendah                 -> Nilai Ekstrem
# ==========================================

TARGET = 100
PENANDA = -1

# Inisialisasi variabel
banyak_hari = 0
total_produksi = 0
hari_mencapai_target = 0
tertinggi = None
terendah = None
hari_tertinggi = 0
hari_terendah = 0

# Baca data pertama SEBELUM while
produksi = int(input(f"Produksi hari ke-{banyak_hari + 1} (-1 untuk selesai): "))

while produksi != PENANDA:
    banyak_hari += 1
    
    # Pola 1: Akumulator (total)
    total_produksi += produksi
    
    # Pola 2: Penyaringan + Pencacah (hari mencapai target)
    if produksi >= TARGET:
        hari_mencapai_target += 1
    
    # Pola 3 & 4: Nilai Ekstrem (tertinggi & terendah)
    if tertinggi is None or produksi > tertinggi:
        tertinggi = produksi
        hari_tertinggi = banyak_hari
    
    if terendah is None or produksi < terendah:
        terendah = produksi
        hari_terendah = banyak_hari
    
    # Baca data berikutnya di AKHIR blok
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

# Tantangan tambahan: rata-rata hanya hari yang mencapai target
if hari_mencapai_target > 0:
    # Perlu akumulator terpisah untuk total produksi hari yang mencapai target
    total_lolos = 0
    for hari in range(1, banyak_hari + 1):
        produksi = int(input(f"Produksi hari ke-{hari}: "))
        if produksi >= TARGET:
            total_lolos += produksi
    rata_lolos = total_lolos / hari_mencapai_target
    print(f"Rata-rata produksi hari mencapai target: {rata_lolos:.2f}")