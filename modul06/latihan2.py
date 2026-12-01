# ==========================================
# latihan2.py - Plan Penukaran dan Selection Sort
# ==========================================

def tukar(data, i, j):
    """Menukar elemen pada indeks i dan j dengan variabel bantu"""
    bantu = data[i]
    data[i] = data[j]
    data[j] = bantu

def urutkan_naik(data):
    """Selection sort: cari elemen terkecil, tukar ke depan"""
    n = len(data)
    for i in range(n - 1):
        idx_min = i
        for j in range(i + 1, n):
            if data[j] < data[idx_min]:
                idx_min = j
        if idx_min != i:
            tukar(data, i, idx_min)
        print("Putaran", i + 1, ":", data)

waktu = [42.5, 38.0, 45.2, 36.8, 40.1]
print("Awal :", waktu)
urutkan_naik(waktu)
print("Urut naik:", waktu)

# Verifikasi dengan sorted()
print("Sama dengan sorted():", waktu == sorted(waktu))

# ==========================================
# OUTPUT:
# Awal : [42.5, 38.0, 45.2, 36.8, 40.1]
# Putaran 1 : [36.8, 38.0, 45.2, 42.5, 40.1]
# Putaran 2 : [36.8, 38.0, 45.2, 42.5, 40.1]
# Putaran 3 : [36.8, 38.0, 40.1, 42.5, 45.2]
# Putaran 4 : [36.8, 38.0, 40.1, 42.5, 45.2]
# Urut naik: [36.8, 38.0, 40.1, 42.5, 45.2]
# Sama dengan sorted(): True
#
# PERTANYAAN: Mengapa Putaran 2 dan 4 tidak berubah?
# -> Karena idx_min == i (elemen terkecil sudah di posisi yang benar)
# ==========================================