# ==========================================
# Latihan 4: break dan continue
# Tujuan: Mengendalikan jalannya perulangan
# ==========================================

print("Bilangan ganjil dari 1 sampai 10 (berhenti jika bertemu 8)")
for i in range(1, 11):
    if i == 8:
        break           # Hentikan perulangan jika i = 8
    
    if i % 2 == 0:
        continue        # Lewati angka genap, lanjut ke iterasi berikutnya
    
    print(i)

print("Perulangan selesai")

# ==========================================
# Output yang diharapkan:
#   Bilangan ganjil dari 1 sampai 10 (berhenti jika bertemu 8)
#   1
#   3
#   5
#   7
#   Perulangan selesai
#
# TUGAS:
# 1. Angka berapa saja yang dilewati oleh continue?
#    Jawaban: 2, 4, 6 (angka genap sebelum 8)
#
# 2. Pada angka berapa break menghentikan perulangan?
#    Jawaban: 8 (angka 8 tidak dicetak, perulangan langsung selesai)
#
# 3. Mengapa angka 9 tidak muncul?
#    Jawaban: Karena break di angka 8 menghentikan seluruh perulangan
# ==========================================