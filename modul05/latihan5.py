# ==========================================
# latihan5.py - Tuple dan Nilai Ekstrem
# ==========================================

def min_maks(data):
    """Mencari nilai terkecil dan terbesar dalam list
    Mengembalikan tuple (terkecil, terbesar)
    """
    terkecil = data[0]
    terbesar = data[0]
    
    for x in data:
        if x < terkecil:
            terkecil = x
        if x > terbesar:
            terbesar = x
    
    return (terkecil, terbesar)

hari = ("Senin", "Selasa", "Rabu", "Kamis", "Jumat")
langkah = [4500, 8200, 3900, 10100, 7600]

# Unpacking tuple: mengambil isi tuple ke variabel terpisah
kecil, besar = min_maks(langkah)
print("Langkah paling sedikit:", kecil)
print("Langkah paling banyak:", besar)

for i in range(len(hari)):
    print(hari[i], ":", langkah[i], "langkah")

# ==========================================
# OUTPUT:
# Langkah paling sedikit: 3900
# Langkah paling banyak: 10100
# Senin : 4500 langkah
# Selasa : 8200 langkah
# Rabu : 3900 langkah
# Kamis : 10100 langkah
# Jumat : 7600 langkah
#
# PERTANYAAN: Mengapa nilai awal terkecil dan terbesar
#             diambil dari elemen pertama, bukan 0?
# -> Agar benar untuk data apa pun, termasuk data negatif!
#
# CATATAN:
# - Tuple digunakan untuk mengembalikan 2 nilai sekaligus
# - Unpacking: kecil, besar = min_maks(langkah)
# - Tuple bersifat immutable (tidak bisa diubah)
# ==========================================