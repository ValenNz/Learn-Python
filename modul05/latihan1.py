# ==========================================
# latihan1.py - Membuat dan Mengakses List
# ==========================================

mapel = ["Alpro", "Matdis", "PTI", "Bahasa Inggris", "Agama"]

print("Mata kuliah pertama:", mapel[0])
print("Mata kuliah terakhir:", mapel[-1])
print("Jumlah mata kuliah :", len(mapel))

print("Tiga pertama :", mapel[0:3])
print("Dua terakhir :", mapel[-2:])

if "Alpro" in mapel:
    print("Alpro ada di jadwal semester ini")

# ==========================================
# OUTPUT:
# Mata kuliah pertama: Alpro
# Mata kuliah terakhir: Agama
# Jumlah mata kuliah : 5
# Tiga pertama : ['Alpro', 'Matdis', 'PTI']
# Dua terakhir : ['Bahasa Inggris', 'Agama']
# Alpro ada di jadwal semester ini
#
# TUGAS: Ganti mapel[-1] menjadi mapel[5]
#        -> IndexError: list index out of range
#        Mengapa? Karena indeks valid adalah 0-4, bukan 5
# ==========================================