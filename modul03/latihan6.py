tertinggi = 0
for bulan in range(1, 7):
    laba = int(input(f"Laba bulan {bulan} (juta): "))
    if laba > tertinggi:
        tertinggi = laba
print("Laba tertinggi:", tertinggi, "juta")