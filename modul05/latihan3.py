# ==========================================
# latihan3.py - Mengisi List dari Input
# ==========================================

n = int(input("Jumlah hari: "))
suhu = []

for i in range(n):
    s = float(input("Suhu hari ke-" + str(i + 1) + ": "))
    suhu.append(s)

# Penelusuran pertama: hitung rata-rata
total = 0
for s in suhu:
    total = total + s
rata = total / len(suhu)

# Penelusuran kedua: hitung hari di atas rata-rata
di_atas = 0
for s in suhu:
    if s > rata:
        di_atas = di_atas + 1

print("Data suhu          :", suhu)
print("Rata-rata          :", round(rata, 2))
print("Hari di atas rata-rata:", di_atas)

# ==========================================
# CONTOH OUTPUT (input: 5, 31, 29.5, 33, 30, 28):
# Jumlah hari: 5
# Suhu hari ke-1: 31
# Suhu hari ke-2: 29.5
# Suhu hari ke-3: 33
# Suhu hari ke-4: 30
# Suhu hari ke-5: 28
# Data suhu          : [31.0, 29.5, 33.0, 30.0, 28.0]
# Rata-rata          : 30.3
# Hari di atas rata-rata: 2
#
# PERTANYAAN: Mengapa data perlu disimpan di list?
# -> Karena rata-rata harus diketahui dulu sebelum menghitung
#    hari di atas rata-rata. Tanpa list, data harus dimasukkan dua kali!
# ==========================================