# ==========================================
# Latihan 1: Percabangan Bertingkat (Nested If)
# Tujuan: Memakai if di dalam if untuk keputusan 2 tahap
# ==========================================

umur = int(input("Masukkan umur: "))
kartu_pelajar = input("Punya kartu pelajar? (ya/tidak): ")

if umur >= 17:
    print("Umur memenuhi syarat nonton film 17+")
    if kartu_pelajar == "ya":
        print("Tiket: harga pelajar Rp30000")
    else:
        print("Tiket: harga umum Rp45000")
else:
    print("Maaf, film ini khusus usia 17 tahun ke atas")

# ==========================================
# UJI COBA:
# 1. umur = 20, kartu = "ya"
#    Output:
#      Umur memenuhi syarat nonton film 17+
#      Tiket: harga pelajar Rp30000
#
# 2. umur = 20, kartu = "tidak"
#    Output:
#      Umur memenuhi syarat nonton film 17+
#      Tiket: harga umum Rp45000
#
# 3. umur = 15, kartu = "ya"
#    Output:
#      Maaf, film ini khusus usia 17 tahun ke atas
#
# TUGAS: Jelaskan mengapa pertanyaan kartu pelajar tetap diajukan
#        pada umur 15 tetapi tidak berpengaruh pada hasil.
#        (Petunjuk: perhatikan indentasi dan urutan eksekusi)
# ==========================================