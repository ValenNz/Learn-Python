print("Bilangan ganjil dari 1 sampai 10 (berhenti jika bertemu 8):")
for i in range(1, 11):
    if i == 8:
        break       # Hentikan paksa perulangan jika i = 8
    
    if i % 2 == 0:
        continue    # Lewati angka genap, langsung ke iterasi berikutnya
    
    print(i)

print("Perulangan selesai")
# Output yang muncul hanya: 1, 3, 5, 7