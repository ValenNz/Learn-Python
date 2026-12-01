# ==========================================
# Contoh Operator dalam Python (Materi Tambahan)
# ==========================================

# ---------- A. OPERATOR ARITMATIKA ----------
a = 10
b = 3

print("=== Operator Aritmatika ===")
print(f"a = {a}, b = {b}")
print("Penjumlahan (+)      :", a + b)    # 13
print("Pengurangan (-)      :", a - b)    # 7
print("Perkalian (*)        :", a * b)    # 30
print("Pembagian (/)        :", a / b)    # 3.333... (selalu float)
print("Pembagian bulat (//) :", a // b)   # 3 (dibulatkan ke bawah)
print("Modulus (%)          :", a % b)    # 1 (sisa bagi)
print("Perpangkatan (**)    :", a ** b)   # 1000

# ---------- B. OPERATOR PENUGASAN ----------
print("\n=== Operator Penugasan ===")
skor = 10
print("Skor awal        :", skor)

skor += 5     # sama dengan: skor = skor + 5
print("Setelah += 5     :", skor)   # 15

skor -= 2     # sama dengan: skor = skor - 2
print("Setelah -= 2     :", skor)   # 13

skor *= 2     # sama dengan: skor = skor * 2
print("Setelah *= 2     :", skor)   # 26

skor //= 3    # sama dengan: skor = skor // 3
print("Setelah //= 3    :", skor)   # 8

# ---------- C. OPERATOR PERBANDINGAN ----------
print("\n=== Operator Perbandingan ===")
nilai = 75
batas_lulus = 60

print("nilai == 75         :", nilai == 75)          # True
print("nilai != 80         :", nilai != 80)          # True
print("nilai > batas_lulus :", nilai > batas_lulus)  # True
print("nilai < 50          :", nilai < 50)           # False
print("nilai >= 75         :", nilai >= 75)          # True
print("nilai <= 60         :", nilai <= 60)          # False

# ---------- D. OPERATOR LOGIKA ----------
print("\n=== Operator Logika ===")
# and -> True hanya jika KEDUA kondisi True
# or  -> True jika SALAH SATU kondisi True
# not -> membalik nilai logika
print("nilai > 70 and nilai < 80 :", nilai > 70 and nilai < 80)   # True
print("nilai > 90 or nilai > 70  :", nilai > 90 or nilai > 70)    # True
print("not (nilai > 70)          :", not (nilai > 70))            # False

# ==========================================
# ⚠️ PERINGATAN: gunakan 'and'/'or' untuk menggabungkan kondisi,
#    BUKAN '&'/'|' (itu operator bitwise, hasilnya bisa salah!)
#
# ❌ SALAH : if nilai == 100 & umur == 19:
# ✅ BENAR : if nilai == 100 and umur == 19:
# ==========================================