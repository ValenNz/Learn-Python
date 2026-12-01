# ==========================================
# latihan4.py - Pencarian Linier Berpenanda
# ==========================================

def cari_posisi(data, target):
    """Mencari posisi target dalam list
    Mengembalikan indeks jika ditemukan, -1 jika tidak
    """
    posisi = -1
    i = 0
    while i < len(data) and posisi == -1:
        if data[i] == target:
            posisi = i
        i = i + 1
    return posisi

buku = ["Laskar Pelangi", "Bumi", "Dilan", "Negeri 5 Menara", "Pulang"]
judul = input("Cari judul buku: ")
hasil = cari_posisi(buku, judul)

if hasil == -1:
    print("Buku", judul, "tidak tersedia")
else:
    print("Buku", judul, "ada di rak nomor", hasil + 1)

# ==========================================
# CONTOH OUTPUT 1 (input: "Dilan"):
# Cari judul buku: Dilan
# Buku Dilan ada di rak nomor 3
#
# CONTOH OUTPUT 2 (input: "Hujan"):
# Cari judul buku: Hujan
# Buku Hujan tidak tersedia
#
# CATATAN:
# - Variabel 'posisi' adalah PENANDA (sentinel)
# - Bernilai -1 selama data belum ditemukan
# - Berubah menjadi indeks saat data ditemukan
# - Perulangan berhenti begitu penanda berubah
# ==========================================