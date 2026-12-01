total = 0
# Input pertama di luar loop untuk inisialisasi kondisi
angka = int(input("Masukkan angka (0 untuk berhenti): "))

while angka != 0:
    total = total + angka
    # Input di dalam loop agar variabel 'angka' berubah dan loop bisa berhenti
    angka = int(input("Masukkan angka (0 untuk berhenti): "))

print("Total semua angka:", total)