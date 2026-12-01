# ==========================================
# A. CONTOH OPERATOR ARITMATIKA
# ==========================================
a = 10
b = 3

print("--- Operator Aritmatika ---")
print(f"a = {a}, b = {b}\n")

print("Penjumlahan (+)     :", a + b)    # 13
print("Pengurangan (-)     :", a - b)    # 7
print("Perkalian (*)       :", a * b)    # 30
print("Pembagian (/)       :", a / b)    # 3.333... (selalu float)
print("Pembagian Bulat (//):", a // b)   # 3 (dibulatkan ke bawah)
print("Modulus/Sisa Bagi (%):", a % b)   # 1 (sisa dari 10 dibagi 3)
print("Perpangkatan (**)   :", a ** b)   # 1000 (10 pangkat 3)

# 💡 Aplikasi Modulus: Cek Genap/Ganjil
angka_ujian = 12
if angka_ujian % 2 == 0:
    print(f"\n{angka_ujian} adalah bilangan GENAP (sisa bagi 0)")
else:
    print(f"\n{angka_ujian} adalah bilangan GANJIL (sisa bagi 1)")


# ==========================================
# B. CONTOH OPERATOR PENUGASAN (ASSIGNMENT)
# ==========================================
print("\n--- Operator Penugasan ---")
skor = 10
print(f"Skor awal: {skor}")

skor += 5   # Sama dengan: skor = skor + 5
print(f"Setelah skor += 5 : {skor}")  # Output: 15

skor -= 2   # Sama dengan: skor = skor - 2
print(f"Setelah skor -= 2 : {skor}")  # Output: 13

skor *= 2   # Sama dengan: skor = skor * 2
print(f"Setelah skor *= 2 : {skor}")  # Output: 26


# ==========================================
# C. CONTOH OPERATOR PERBANDINGAN (COMPARISON)
# ==========================================
print("\n--- Operator Perbandingan ---")
nilai = 75
batas_lulus = 60

print(f"nilai = {nilai}, batas_lulus = {batas_lulus}\n")

print("Apakah nilai == 75?       :", nilai == 75)        # True (Sama dengan)
print("Apakah nilai != 80?       :", nilai != 80)        # True (Tidak sama dengan)
print("Apakah nilai > batas_lulus?:", nilai > batas_lulus) # True (Lebih besar)
print("Apakah nilai < 50?        :", nilai < 50)         # False (Lebih kecil)
print("Apakah nilai >= 75?       :", nilai >= 75)        # True (Lebih besar sama dengan)
print("Apakah nilai <= 60?       :", nilai <= 60)        # False (Lebih kecil sama dengan)

# ⚠️ PERINGATAN PENTING:
# tanda '=' digunakan untuk MEMBERI NILAI (assignment)
# tanda '==' digunakan untuk MEMBANDINGKAN NILAI (comparison)
# Contoh kesalahan umum: if nilai = 60:  <-- SALAH! Akan menyebabkan SyntaxError
# Contoh yang benar  : if nilai == 60:  <-- BENAR