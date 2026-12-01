umur = int(input("Masukkan umur: "))
kartu_pelajar = input("Punya kartu pelajar? (ya/tidak): ")

if umur >= 17:
    print("Umur memenuhi syarat nonton film 17+")
    if kartu_pelajar == "ya":
        print("Tiket: harga pelajar Rp30.000")
    else:
        print("Tiket: harga umum Rp45.000")
else:
    print("Maaf, film ini khusus usia 17 tahun ke atas")