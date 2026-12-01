# ==========================================
# latihan1.py - List Dua Dimensi dan Penelusuran Bersarang
# ==========================================

penjualan = [
    [12, 8, 15, 10], # baris 0
    [9, 14, 11, 7], # baris 1
    [13, 6, 12, 16]
]
produk = ["Kopi", "Teh", "Susu", "Roti"]

print("Hari 2, Susu:", penjualan[1][2]) # 11
print("Jumlah hari :", len(penjualan)) # 3
print("Jumlah produk:", len(penjualan[0])) # 4

penjualan[2][1] = 8
print("Baris 3 setelah koreksi:", penjualan[2]) # [13, 8, 12, 16]

print("\nPenjualan per hari:")
for i in range(len(penjualan)):
    total_hari = 0
    for n in penjualan[i]:
        total_hari += n
    print("Hari", i + 1, ":", total_hari)

print("\nPenjualan per produk:")
for j in range(len(produk)):
    total_produk = 0
    for i in range(len(penjualan)):
        total_produk += penjualan[i][j]
    print(produk[j], ":", total_produk)

# ==========================================
# OUTPUT:
# Hari 2, Susu: 11
# Jumlah hari : 3
# Jumlah produk: 4
# Baris 3 setelah koreksi: [13, 8, 12, 16]
#
# Penjualan per hari:
# Hari 1 : 45
# Hari 2 : 41
# Hari 3 : 49
#
# Penjualan per produk:
# Kopi : 34
# Teh : 30
# Susu : 38
# Roti : 33
#
# PERTANYAAN: Mengapa jumlah seluruh hari (135) sama dengan
#             jumlah seluruh produk (135)?
# -> Karena keduanya menjumlahkan SEMUA elemen di tabel,
#    hanya urutannya berbeda (per baris vs per kolom)
# ==========================================