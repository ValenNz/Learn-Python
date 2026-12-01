# 📊 Modul Praktikum 6 : List Dua Dimensi dan Pengurutan


<div align="center">

> *"List dua dimensi adalah cara kita mengajarkan komputer untuk berpikir dalam tabel —*  
> *baris dan kolom, seperti spreadsheet yang hidup di dalam kode.*  
> *Dan pengurutan? Itu adalah seni menyusun kekacauan menjadi keteraturan,*  
> *satu perbandingan pada satu waktu."*

</div>

Selamat datang di sesi praktikum minggu ke-12! 🚀  
Setelah menguasai list satu dimensi di modul sebelumnya, kini Anda akan belajar **list dua dimensi** (seperti tabel Excel di dalam Python) dan **algoritma pengurutan** — fondasi dari ilmu komputer yang akan Anda gunakan seumur hidup sebagai programmer.

---

## 📑 Daftar Isi
1. [List Dua Dimensi](#1-list-dua-dimensi)
2. [Penelusuran Bersarang](#2-penelusuran-bersarang)
3. [Plan Penukaran (Swap)](#3-plan-penukaran-swap)
4. [Bubble Sort](#4-bubble-sort-pengurutan-gelembung)
5. [Selection Sort](#5-selection-sort-pengurutan-pilihan)
6. [Insertion Sort](#6-insertion-sort-pengurutan-sisip)
7. [Panduan Latihan Praktikum](#7-panduan-latihan-praktikum)
8. [Studi Kasus: Peringkat Nilai Akhir](#8-studi-kasus-peringkat-nilai-akhir-mahasiswa)
9. [💡 Tips & Common Errors dari Asprak](#9-tips--common-errors-dari-asprak)

---

## 1. List Dua Dimensi

**List dua dimensi** adalah list yang setiap elemennya adalah list lagi. Bentuk ini cocok untuk data berupa **tabel**: setiap list di dalam mewakili satu **baris**, dan posisi di dalam baris itu adalah **kolom**.

### Contoh: Tabel Nilai 3 Mahasiswa pada 3 Tugas
```python
nilai = [
    [80, 75, 90],   # Baris 0: Mahasiswa 1
    [62, 88, 70],   # Baris 1: Mahasiswa 2
    [95, 85, 78]    # Baris 2: Mahasiswa 3
]
```

| | Kolom 0 | Kolom 1 | Kolom 2 |
| :--- | :---: | :---: | :---: |
| **Baris 0** | 80 | 75 | 90 |
| **Baris 1** | 62 | 88 | 70 |
| **Baris 2** | 95 | 85 | 78 |

### Mengakses Elemen:
```python
print(nilai[1])      # [62, 88, 70]  → seluruh baris 1
print(nilai[1][2])   # 70            → baris 1, kolom 2
print(nilai[-1][-1]) # 78            → elemen terakhir
print(len(nilai))    # 3             → banyak baris
print(len(nilai[0])) # 3             → banyak kolom
```

> 💡 **Ingat:** Indeks pertama = **baris**, indeks kedua = **kolom**.

---

## 2. Penelusuran Bersarang

Untuk mengunjungi **semua elemen**, gunakan **dua perulangan bersarang**: perulangan luar menelusuri baris, perulangan dalam menelusuri kolom.

### Contoh: Mencetak Seluruh Elemen
```python
for i in range(len(nilai)):           # untuk setiap baris
    for j in range(len(nilai[i])):    # untuk setiap kolom
        print(nilai[i][j], end=" ")
    print()  # pindah baris
```

### Jumlah Per Baris vs Per Kolom:
| Operasi | Cara |
| :--- | :--- |
| **Jumlah per baris** | Luar = baris, Dalam = kolom |
| **Jumlah per kolom** | Luar = kolom, Dalam = baris |

```python
# Jumlah per baris
for i in range(len(nilai)):
    jumlah = 0
    for n in nilai[i]:
        jumlah += n
    print("Baris", i, "jumlah", jumlah)

# Jumlah per kolom
for j in range(len(nilai[0])):
    jumlah = 0
    for i in range(len(nilai)):
        jumlah += nilai[i][j]
    print("Kolom", j, "jumlah", jumlah)
```

---

## 3. Plan Penukaran (Swap)

**Plan penukaran** menukar isi dua tempat. Ini adalah **bahan dasar** semua algoritma pengurutan.

### Cara 1: Dengan Variabel Bantu
```python
a = 5
b = 8
bantu = a
a = b
b = bantu
# Sekarang a = 8, b = 5
```

### Cara 2: Penugasan Tuple (Python)
```python
data = [4, 9, 2]
data[0], data[2] = data[2], data[0]
# data sekarang [2, 9, 4]
```

> 💡 **Ingat:** Tanpa variabel bantu, nilai pertama akan hilang saat ditimpa!

---

## 4. Bubble Sort (Pengurutan Gelembung)

**Gagasan:** Bandingkan dua elemen bersebelahan, tukar bila urutannya salah. Elemen terbesar "menggelembung" ke ujung kanan.

```python
def gelembung(data):
    n = len(data)
    for i in range(n - 1):
        ada_tukar = False
        for j in range(n - 1 - i):
            if data[j] > data[j + 1]:
                data[j], data[j + 1] = data[j + 1], data[j]
                ada_tukar = True
        if not ada_tukar:
            break  # list sudah terurut, berhenti lebih awal
```

> 💡 **Keunggulan:** Berhenti lebih cepat jika list sudah hampir terurut.

---

## 5. Selection Sort (Pengurutan Pilihan)

**Gagasan:** Cari elemen terkecil dari bagian yang belum terurut, tukar ke posisi depan.

```python
def urutkan_naik(data):
    n = len(data)
    for i in range(n - 1):
        idx_min = i
        for j in range(i + 1, n):
            if data[j] < data[idx_min]:
                idx_min = j
        if idx_min != i:
            data[i], data[idx_min] = data[idx_min], data[i]
```

> 💡 **Keunggulan:** Hanya satu penukaran per putaran, mudah ditelusuri.

---

## 6. Insertion Sort (Pengurutan Sisip)

**Gagasan:** Seperti merapikan kartu di tangan. Ambil elemen berikutnya, geser yang lebih besar ke kanan, sisipkan di tempat yang tepat.

```python
def sisip(data):
    for i in range(1, len(data)):
        kunci = data[i]
        j = i - 1
        while j >= 0 and data[j] > kunci:
            data[j + 1] = data[j]
            j = j - 1
        data[j + 1] = kunci
```

> 💡 **Keunggulan:** Paling efisien untuk data yang hampir terurut.

---

## 7. 💡 Tips & Common Errors dari Asprak

1. **❌ Membuat List 2D dengan `[[0]*3]*2`**
   - **Penyebab:** Kedua baris menunjuk ke list yang sama!
   - **Solusi:** Gunakan perulangan untuk membuat list baru setiap baris.
   ```python
   # ❌ SALAH
   salah = [[0] * 3] * 2
   salah[0][0] = 9  # salah[1][0] juga jadi 9!
   
   # ✅ BENAR
   benar = []
   for i in range(2):
       benar.append([0] * 3)
   ```

2. **❌ `IndexError` pada List 2D**
   - **Penyebab:** Mengakses kolom yang tidak ada.
   - **Solusi:** Ingat, `len(data[0])` = banyak kolom, bukan `len(data)`.

3. **❌ Lupa Menukar Nama Saat Mengurutkan Peringkat**
   - **Penyebab:** Hanya mengurutkan nilai, nama tetap di tempat.
   - **Solusi:** Setiap kali menukar nilai, nama juga harus ditukar.

4. **❌ Menggunakan `sorted()` atau `.sort()`**
   - **Penyebab:** Soal melarang fungsi bawaan.
   - **Solusi:** Tulis algoritma sendiri (bubble, selection, atau insertion sort).

5. **❌ Pembagian dengan Nol pada Rata-rata**
   - **Penyebab:** List kosong.
   - **Solusi:** Cek `if len(data) == 0` sebelum pembagian.

6. **✅ Best Practice: Verifikasi dengan `sorted()`**
   - Setelah menulis algoritma pengurutan sendiri, bandingkan hasilnya dengan `sorted(data)` untuk memastikan kebenaran.

---

*Jika ada kendala, jangan ragu untuk bertanya saat sesi praktikum berlangsung. Dan ingat — list 2D adalah fondasi dari matriks, gambar digital, dan bahkan game!* 💪