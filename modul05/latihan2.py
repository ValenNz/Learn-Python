# ==========================================
# latihan2.py - Mengubah Isi List
# ==========================================

keranjang = []
print("Keranjang awal:", keranjang)

keranjang.append("roti")
keranjang.append("susu")
keranjang.append("telur")
print("Setelah append:", keranjang)

keranjang.insert(1, "keju")
print("Setelah insert:", keranjang)

keranjang[0] = "roti gandum"
print("Setelah diubah:", keranjang)

keranjang.remove("susu")
print("Setelah remove:", keranjang)

terakhir = keranjang.pop()
print("Diambil dengan pop:", terakhir)
print("Keranjang akhir :", keranjang)
print("Jumlah barang   :", len(keranjang))

# ==========================================
# OUTPUT:
# Keranjang awal: []
# Setelah append: ['roti', 'susu', 'telur']
# Setelah insert: ['roti', 'keju', 'susu', 'telur']
# Setelah diubah: ['roti gandum', 'keju', 'susu', 'telur']
# Setelah remove: ['roti gandum', 'keju', 'telur']
# Diambil dengan pop: telur
# Keranjang akhir : ['roti gandum', 'keju']
# Jumlah barang   : 2
#
# CATATAN:
# - remove("susu") -> menghapus berdasarkan nilai
# - pop() -> menghapus elemen terakhir dan mengembalikan nilainya
# ==========================================