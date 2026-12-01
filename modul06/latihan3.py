# ==========================================
# latihan3.py - Bubble Sort dan Insertion Sort
# ==========================================

def gelembung(data):
    """Bubble sort dengan penanda ada_tukar"""
    n = len(data)
    for i in range(n - 1):
        ada_tukar = False
        for j in range(n - 1 - i):
            if data[j] > data[j + 1]:
                data[j], data[j + 1] = data[j + 1], data[j]
                ada_tukar = True
        print("  Putaran", i + 1, ":", data)
        if not ada_tukar:
            break

def sisip(data):
    """Insertion sort: sisipkan elemen ke tempat yang tepat"""
    for i in range(1, len(data)):
        kunci = data[i]
        j = i - 1
        while j >= 0 and data[j] > kunci:
            data[j + 1] = data[j]
            j = j - 1
        data[j + 1] = kunci
        print("  Putaran", i, ":", data)

angka = [5, 1, 4, 2, 8]

print("Bubble sort:")
a = list(angka)
gelembung(a)

print("\nInsertion sort:")
b = list(angka)
sisip(b)

print("\nKeduanya sama dengan sorted():", a == sorted(angka) and b == sorted(angka))

# ==========================================
# OUTPUT:
# Bubble sort:
#   Putaran 1 : [1, 4, 2, 5, 8]
#   Putaran 2 : [1, 2, 4, 5, 8]
#   Putaran 3 : [1, 2, 4, 5, 8]
#
# Insertion sort:
#   Putaran 1 : [1, 5, 4, 2, 8]
#   Putaran 2 : [1, 4, 5, 2, 8]
#   Putaran 3 : [1, 2, 4, 5, 8]
#   Putaran 4 : [1, 2, 4, 5, 8]
#
# Keduanya sama dengan sorted(): True
#
# UJI COBA: Ubah angka = [1, 2, 3, 4, 5]
# -> Bubble sort: 1 putaran saja (berhenti karena tidak ada tukar)
# -> Insertion sort: tetap 4 putaran (tapi tanpa pergeseran)
#
# KESIMPULAN: Bubble sort lebih unggul untuk data yang SUDAH TERURUT
# ==========================================