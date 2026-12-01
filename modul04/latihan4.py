# ==========================================
# Latihan 4: Modul math dan random
# Tujuan: Memakai fungsi bawaan dari modul math dan random
#         di dalam fungsi buatan sendiri
# ==========================================

import math
import random

def jarak(x1, y1, x2, y2):
    """Menghitung jarak antara dua titik (x1,y1) dan (x2,y2)
    Menggunakan rumus: sqrt((x2-x1)^2 + (y2-y1)^2)
    """
    return math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)

def lempar_dadu():
    """Menghasilkan angka acak 1-6 seperti lemparan dadu"""
    return random.randint(1, 6)

# Uji fungsi jarak
print("Jarak A ke B:", jarak(0, 0, 3, 4))
print("Jarak C ke D (dibulatkan ke atas):", math.ceil(jarak(1, 1, 4, 5.5)))

# Uji fungsi lempar dadu
for i in range(3):
    print("Lemparan", str(i + 1) + ":", lempar_dadu())

# ==========================================
# CONTOH OUTPUT (angka lemparan dadu dapat berbeda):
# Jarak A ke B: 5.0
# Jarak C ke D (dibulatkan ke atas): 6
# Lemparan 1: 3
# Lemparan 2: 2
# Lemparan 3: 4
#
# PERTANYAAN:
# Jalankan program beberapa kali.
# Baris mana yang SELALU SAMA?
#   -> Jarak A ke B dan Jarak C ke D (karena inputnya tetap)
# Baris mana yang BERUBAH?
#   -> Lemparan 1, 2, 3 (karena random)
#
# UJI COBA:
# 1. math.sqrt(16) -> 4.0 (akar kuadrat)
# 2. math.ceil(4.2) -> 5 (pembulatan ke atas)
# 3. math.floor(4.8) -> 4 (pembulatan ke bawah)
# 4. math.pi -> 3.141592653589793 (konstanta pi)
# ==========================================