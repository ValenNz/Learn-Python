# ==========================================
# Latihan 2: Kondisi Batas (VERSI PERBAIKAN)
# ==========================================

n = int(input("Jumlah 1 sampai n, n = "))
total = 0
i = 1
while i <= n:       # ✅ DIPERBAIKI: i <= n
    total = total + i
    i = i + 1
print("Jumlah:", total)

# ==========================================
# Output yang diharapkan:
# n = 5 → Jumlah: 15
# n = 1 → Jumlah: 1
# n = 0 → Jumlah: 0 (karena kondisi 1 <= 0 langsung False, loop tidak jalan)
# ==========================================