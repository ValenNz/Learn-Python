# 🐍 Modul Praktikum 3: Pola Perulangan — Penelusuran, Penanda, dan Pengolahan Data

<div align="center">

> *"Menulis kode tanpa pola adalah seperti memasak tanpa resep — kamu bisa selesai, tapi hasilnya tidak pernah konsisten.*  
> *Kuasai 4 pola dasar perulangan, dan kamu bisa menyelesaikan hampir semua masalah pengolahan data."*

</div>

Selamat datang di sesi praktikum ketiga! 🚀  
Modul ini adalah **jantung dari pemrograman praktis**. Setelah di Modul 2 Anda belajar *cara* membuat perulangan, di modul ini Anda akan belajar *pola pikir* untuk mengisi perulangan tersebut dengan logika yang benar. Empat pola dasar yang akan Anda pelajari — **Akumulator, Pencacah, Penyaringan, dan Nilai Ekstrem** — akan Anda gunakan di hampir setiap program yang Anda tulis selanjutnya.

---

## 📑 Daftar Isi
1. [Tabel Penelusuran (Trace Table)](#1-tabel-penelusuran-trace-table)
2. [Jaminan Berhenti & Kondisi Batas](#2-jaminan-berhenti--kondisi-batas)
3. [Masukan Berpenanda (Sentinel)](#3-masukan-berpenanda-sentinel)
4. [Empat Pola Dasar dalam Perulangan](#4-empat-pola-dasar-dalam-perulangan)
5. [Panduan Latihan Praktikum (7 Latihan)](#5-panduan-latihan-praktikum)
6. [Studi Kasus: Rekap Produksi Harian](#6-studi-kasus-rekap-produksi-harian)
7. [💡 Tips & Common Errors dari Asprak](#7-tips--common-errors-dari-asprak)

---

## 1. Tabel Penelusuran (Trace Table)
Tabel penelusuran adalah alat **paling penting** untuk memahami perulangan. Tabel ini mencatat nilai setiap variabel pada setiap putaran, sehingga Anda bisa **memprediksi output program tanpa harus menjalankannya**.

### 📌 Cara Membuat Tabel Penelusuran
1. Siapkan satu kolom untuk setiap variabel yang nilainya berubah.
2. Tambahkan kolom untuk **hasil pemeriksaan kondisi**.
3. Isi satu baris untuk setiap kali kondisi diperiksa, ikuti kode baris demi baris.

### Contoh Program:
```python
hitung = 3
while hitung > 0:
    print(hitung)
    hitung = hitung - 1
print("Mulai!")
```

### Tabel Penelusurannya:
| Pemeriksaan ke- | `hitung` | `hitung > 0` | Tercetak | `hitung` sesudahnya |
| :---: | :---: | :---: | :---: | :---: |
| 1 | 3 | True | 3 | 2 |
| 2 | 2 | True | 2 | 1 |
| 3 | 1 | True | 1 | 0 |
| 4 | 0 | **False** | - | *perulangan berhenti* |

> 💡 **Catatan Penting:** Kondisi diperiksa **satu kali lebih banyak** daripada jumlah putaran. Pemeriksaan terakhir yang menghasilkan `False` adalah yang menghentikan perulangan.

⚠️ **ATURAN EMAS:** Buat tabel di kertas **lebih dulu**, baru jalankan program untuk memeriksanya. Urutan sebaliknya membuat tabel hanya menyalin hasil tanpa memahami prosesnya.

---

## 2. Jaminan Berhenti & Kondisi Batas
Sebuah `while` hanya dapat dipercaya jika bisa ditunjukkan bahwa kondisinya **suatu saat bernilai `False`**. Ada tiga hal yang harus diperiksa:

| Aspek | Pertanyaan |
| :--- | :--- |
| **Nilai awal** | Apakah variabel kondisi sudah diberi nilai sebelum `while`? |
| **Kondisi** | Apakah kondisi benar-benar memakai variabel tersebut? |
| **Pembaruan** | Apakah ada baris di dalam blok yang menggerakkan variabel ke arah `False`? |

### ⚠️ Jebakan `Off-by-One Error`
Kesalahan paling umum: perulangan berhenti **satu putaran terlalu cepat atau terlalu lambat**.

| Kondisi | Nilai `i` yang diproses | Keterangan |
| :--- | :--- | :--- |
| `i = 1; while i <= 5` | 1, 2, 3, 4, 5 | ✅ Batas atas ikut diproses |
| `i = 1; while i < 5` | 1, 2, 3, 4 | ❌ Batas atas terlewat |
| `i = 0; while i <= 5` | 0, 1, 2, 3, 4, 5 | ❌ Satu putaran berlebih di awal |

> 💡 **Tips:** Uji setiap perulangan pada **kondisi batas** — yaitu ketika jumlah putarannya **nol** dan ketika jumlah putarannya **satu**.

---

## 3. Masukan Berpenanda (Sentinel)
Pada kasus di mana **jumlah data tidak diketahui di awal**, kita menggunakan nilai khusus yang disebut **sentinel** (penanda) untuk menghentikan perulangan.

### Aturan Penting:
1. Sentinel harus berupa nilai yang **tidak mungkin menjadi data sebenarnya** (misal: `-1` untuk durasi atau jumlah).
2. Sentinel **hanya berfungsi menghentikan perulangan** dan **TIDAK boleh ikut diproses** sebagai data.
3. Data harus dibaca **dua kali**: sekali sebelum `while` (untuk data pertama), dan sekali di akhir blok (untuk data berikutnya).

### Pola Sentinel:
```python
data = int(input("Data (-1 untuk selesai): "))
while data != -1:
    # proses data di sini
    data = int(input("Data (-1 untuk selesai): "))
```

⚠️ **Peringatan:** Jika pembacaan kedua diletakkan di **awal blok**, data pertama akan terlewat dan sentinel ikut terproses!

---

## 4. Empat Pola Dasar dalam Perulangan
Setelah kerangka perulangan benar, isi blok pada umumnya berupa salah satu dari empat pola berikut:

| Pola | Pertanyaan Khas | Inti Kode | Nilai Awal |
| :--- | :--- | :--- | :--- |
| 🧮 **Akumulator** | Berapa totalnya? | `total = total + x` | `0` (atau `1` jika dikalikan) |
| 🔢 **Pencacah** | Berapa kali terjadi? | `banyak = banyak + 1` | `0` |
| 🎯 **Penyaringan** | Hanya data yang memenuhi syarat | `if syarat: proses x` | Tidak ada |
| 📊 **Nilai Ekstrem** | Mana yang tertinggi/terendah? | `if x > tertinggi: tertinggi = x` | **Data pertama**, bukan `0` |

### 📌 Kata Kunci yang Menandakan Pola
| Kata/Frasa pada Soal | Pola yang Digunakan |
| :--- | :--- |
| "jumlah", "total" | Akumulator |
| "berapa kali", "banyaknya" | Pencacah |
| "hanya yang", "yang memenuhi", "kecuali" | Penyaringan |
| "tertinggi", "terendah", "paling" | Nilai Ekstrem |
| "rata-rata" | Akumulator + Pencacah, dibagi setelah loop |

### 🎯 Urutan Penempatan Pola
Jika satu soal memuat beberapa pola, ikuti urutan ini:
1. ✅ Semua variabel beserta nilai awalnya ditulis **sebelum perulangan**.
2. ✅ `if` penyaringan ditulis **di dalam perulangan**.
3. ✅ Pola yang hanya berlaku untuk data tersaring ditulis **di dalam `if`** tersebut.
4. ✅ Hasil dicetak **setelah perulangan selesai**.

---

## 5. Panduan Latihan Praktikum
Kerjakan latihan berikut secara berurutan. **Ketik ulang kode secara manual** (jangan *copy-paste*), lalu bandingkan hasilnya dengan output yang diharapkan.

### 📝 Latihan 1: Tabel Penelusuran (`latihan1.py`)
**Tujuan:** Menelusuri `while` dengan tabel penelusuran, lalu memastikan hasilnya dengan menjalankan program.

```python
total = 0
n = 1
while n <= 5:
    total = total + n * 2
    n = n + 1
print("total =", total)
```

**Tugas:**
1. **Sebelum dijalankan**, buat tabel penelusuran di kertas dengan kolom: `n`, `n <= 5`, `total`, dan `n` sesudah pembaruan.
2. Tuliskan juga keluaran yang Anda perkirakan.
3. Jalankan program dan bandingkan. **Output yang diharapkan:** `total = 30`
4. Ubah kondisi menjadi `n < 5`. Telusuri ulang di kertas, perkirakan keluarannya, lalu jalankan untuk memeriksa.

**Pertanyaan:** Berapa kali kondisi diperiksa pada program awal dan pada program yang sudah diubah?

---

### 📝 Latihan 2: Kondisi Batas (`latihan2.py`)
**Tujuan:** Menemukan kesalahan satu putaran (*off-by-one error*) dengan memeriksa kondisi batas.

```python
n = int(input("Jumlah 1 sampai n, n = "))
total = 0
i = 1
while i < n:
    total = total + i
    i = i + 1
print("Jumlah:", total)
```

**Tugas:**
1. Jalankan dengan `n = 5`. Hasil yang seharusnya adalah **15**, tetapi program menampilkan hasil lain.
2. Buat tabel penelusuran untuk `n = 5`, temukan putaran yang hilang, lalu perbaiki kondisinya.
3. Jalankan ulang dengan `n = 5`, `n = 1`, dan `n = 0`.

**Output yang diharapkan setelah diperbaiki:**
| Masukan `n` | Output yang diharapkan |
| :---: | :--- |
| 5 | Jumlah: 15 |
| 1 | Jumlah: 1 |
| 0 | Jumlah: 0 |

**Pertanyaan:** Mengapa `n = 0` menghasilkan `0` dan bukan pesan galat?

---

### 📝 Latihan 3: Masukan Berpenanda dan Data Kosong (`latihan3.py`)
**Tujuan:** Memakai pola baca dua kali, memastikan penanda tidak ikut dihitung, dan menangani data kosong.

```python
total = 0
banyak = 0

durasi = int(input("Waktu proses (menit, -1 selesai): "))
while durasi != -1:
    total = total + durasi
    banyak = banyak + 1
    durasi = int(input("Waktu proses (menit, -1 selesai): "))

if banyak == 0:
    print("Belum ada data yang dimasukkan.")
else:
    print("Banyak data:", banyak)
    print("Rata-rata:", round(total / banyak, 2), "menit")
```

**Tugas:**
1. Jalankan dan masukkan: `12`, `15`, `10`, lalu `-1`.
2. Jalankan ulang dan **langsung ketik `-1`** (kasus data kosong).
3. Pindahkan baris `input` yang berada di akhir blok `while` ke baris pertama di dalam blok, lalu jalankan. Jelaskan mengapa hasilnya berbeda!

**Output yang diharapkan:**
```
Waktu proses (menit, -1 selesai): 12
Waktu proses (menit, -1 selesai): 15
Waktu proses (menit, -1 selesai): 10
Waktu proses (menit, -1 selesai): -1
Banyak data: 3
Rata-rata: 12.33 menit
```

---

### 📝 Latihan 4: Akumulator dan Pencacah (`latihan4.py`)
**Tujuan:** Memakai akumulator dan pencacah di dalam `for` untuk mengolah data produksi harian.

```python
TARGET = 50
HARI = 10

total = 0
di_bawah = 0

for hari in range(1, HARI + 1):
    produksi = int(input(f"Produksi hari ke-{hari}: "))
    total = total + produksi
    if produksi < TARGET:
        di_bawah = di_bawah + 1

print("Total produksi:", total)
print("Rata-rata per hari:", total / HARI)
print("Hari di bawah target:", di_bawah)
```

**Data input:** `48, 52, 39, 61, 55, 44, 58, 36, 63, 50`

**Output yang diharapkan:**
```
Total produksi: 506
Rata-rata per hari: 50.6
Hari di bawah target: 4
```

**Tugas:** Ubah `TARGET` menjadi `55` dan perkirakan nilai "Hari di bawah target". Jalankan ulang untuk memeriksa.

**Pertanyaan:** Variabel mana yang berperan sebagai **akumulator** dan variabel mana yang berperan sebagai **pencacah**?

---

### 📝 Latihan 5: Penyaringan (`latihan5.py`)
**Tujuan:** Menyaring data di dalam perulangan dan menggabungkannya dengan akumulator dan pencacah.

```python
TARGET = 50
HARI = 10

total_lolos = 0
banyak_lolos = 0

for hari in range(1, HARI + 1):
    produksi = int(input(f"Produksi hari ke-{hari}: "))
    if produksi >= TARGET:
        total_lolos = total_lolos + produksi
        banyak_lolos = banyak_lolos + 1

if banyak_lolos == 0:
    print("Tidak ada hari yang mencapai target.")
else:
    rata = round(total_lolos / banyak_lolos, 2)
    print("Hari mencapai target:", banyak_lolos)
    print("Total unit pada hari tersebut:", total_lolos)
    print("Rata-rata unit pada hari tersebut:", rata)
```

**Tugas:**
1. Jalankan dengan data yang sama seperti Latihan 4.
2. Ubah `TARGET` menjadi `100` dan jalankan ulang.
3. **Pertanyaan kritis:** Apa yang terjadi pada program jika blok `if banyak_lolos == 0` dihapus dan `TARGET` bernilai `100`? Jelaskan penyebabnya!

---

### 📝 Latihan 6: Nilai Ekstrem dan Jebakan Inisialisasi (`latihan6.py`)
**Tujuan:** Menemukan kesalahan nilai awal pada pencarian nilai tertinggi dan memperbaikinya.

```python
tertinggi = 0
for bulan in range(1, 7):
    laba = int(input(f"Laba bulan {bulan} (juta): "))
    if laba > tertinggi:
        tertinggi = laba
print("Laba tertinggi:", tertinggi, "juta")
```

**Tugas:**
1. Jalankan dengan data: `-5, -3, -8, -2, -9, -4` (perusahaan rugi setiap bulan).
2. Jelaskan mengapa hasilnya `0` (keliru!).
3. Perbaiki dengan **cara pertama**: data pertama sebagai nilai awal.
4. Perbaiki dengan **cara kedua**: menggunakan `None`.

**Perbaikan dengan `None`:**
```python
tertinggi = None
for bulan in range(1, 7):
    laba = int(input(f"Laba bulan {bulan} (juta): "))
    if tertinggi is None or laba > tertinggi:
        tertinggi = laba
print("Laba tertinggi:", tertinggi, "juta")
```

**Tantangan:** Tambahkan variabel `bulan_tertinggi` agar program juga menampilkan bulan terjadinya laba tertinggi.

**Output yang diharapkan:**
```
Laba tertinggi: -2 juta (bulan ke-4)
```

---

### 📝 Latihan 7: Mengelompokkan Masalah (`latihan7.py`)
**Tujuan:** Menguraikan masalah menjadi sub-masalah dan pola sebelum menulis kode.

**Soal:** Sebuah mesin mencatat suhu sebanyak 8 kali. Program menampilkan:
- Suhu tertinggi beserta urutan pencatatannya
- Berapa kali suhu melebihi 80 derajat
- Rata-rata suhu **hanya dari pencatatan yang melebihi 80 derajat**

**Langkah:**
1. Di bagian atas file, tulis sebagai komentar: sub-masalah, pola untuk tiap sub-masalah, serta variabel beserta nilai awalnya.
2. Tulis programnya sesuai komentar tersebut.

**Data input 1:** `72, 85, 91, 68, 80, 77, 88, 95`

**Output yang diharapkan:**
```
Suhu tertinggi: 95 (pencatatan ke-8)
Suhu melebihi 80: 4 kali
Rata-rata suhu yang melebihi 80: 89.75
```

**Data input 2:** `60, 55, 79, 70, 62, 65, 50, 71` (tidak ada yang melebihi 80)

**Output yang diharapkan:**
```
Suhu tertinggi: 79 (pencatatan ke-3)
Tidak ada suhu yang melebihi 80
```

**Pertanyaan:** Mengapa suhu `80` pada pencatatan ke-5 **tidak dihitung** sebagai suhu yang melebihi 80?

---

## 6. Studi Kasus: Rekap Produksi Harian
Sebuah lini perakitan mencatat jumlah unit yang diselesaikan setiap hari, tetapi **jumlah hari pengamatan berbeda** pada setiap periode. Buatlah program yang meminta produksi harian satu per satu sampai pengguna mengetik `-1`, lalu menampilkan rekap produksi.

### 📋 Ketentuan Program:
| Bagian | Ketentuan |
| :--- | :--- |
| **Masukan** | Produksi harian bertipe `int`, dibaca berurutan mulai dari hari ke-1. Nilai valid ≥ 0. |
| **Penanda** | `-1`, tidak dihitung sebagai data |
| **Target harian** | `100` unit, disimpan sebagai konstanta `TARGET` |
| **Total & rata-rata** | Total unit seluruh hari dan rata-rata per hari dengan **2 angka desimal** |
| **Hari mencapai target** | Banyak hari dengan produksi ≥ 100 unit |
| **Tertinggi & terendah** | Nilai produksi beserta nomor harinya (jika sama, ambil hari paling awal) |
| **Tanpa data** | Jika `-1` diketik pertama, tampilkan "Belum ada data produksi." |

### 💻 Kode Referensi (`studi_kasus.py`):
```python
# ==========================================
# Sub-masalah & Pola:
# 1. Total & rata-rata        -> Akumulator + Pencacah
# 2. Hari mencapai target     -> Pencacah + Penyaringan
# 3. Tertinggi                -> Nilai Ekstrem
# 4. Terendah                 -> Nilai Ekstrem
# ==========================================

TARGET = 100
PENANDA = -1

# Inisialisasi variabel
banyak_hari = 0
total_produksi = 0
hari_mencapai_target = 0
tertinggi = None
terendah = None
hari_tertinggi = 0
hari_terendah = 0

# Baca data pertama SEBELUM while
produksi = int(input(f"Produksi hari ke-{banyak_hari + 1} (-1 untuk selesai): "))

while produksi != PENANDA:
    banyak_hari += 1
    
    # Pola 1: Akumulator (total)
    total_produksi += produksi
    
    # Pola 2: Penyaringan + Pencacah (hari mencapai target)
    if produksi >= TARGET:
        hari_mencapai_target += 1
    
    # Pola 3 & 4: Nilai Ekstrem (tertinggi & terendah)
    if tertinggi is None or produksi > tertinggi:
        tertinggi = produksi
        hari_tertinggi = banyak_hari
    
    if terendah is None or produksi < terendah:
        terendah = produksi
        hari_terendah = banyak_hari
    
    # Baca data berikutnya di AKHIR blok
    produksi = int(input(f"Produksi hari ke-{banyak_hari + 1} (-1 untuk selesai): "))

# Tampilkan hasil
print("\n=== REKAP PRODUKSI ===")
if banyak_hari == 0:
    print("Belum ada data produksi.")
else:
    rata_rata = total_produksi / banyak_hari
    print(f"Banyak hari              : {banyak_hari}")
    print(f"Total produksi           : {total_produksi}")
    print(f"Rata-rata per hari       : {rata_rata:.2f}")
    print(f"Hari mencapai target ({TARGET}): {hari_mencapai_target}")
    print(f"Tertinggi                : {tertinggi} unit (hari ke-{hari_tertinggi})")
    print(f"Terendah                 : {terendah} unit (hari ke-{hari_terendah})")

# Tantangan tambahan: rata-rata hanya hari yang mencapai target
if hari_mencapai_target > 0:
    # Perlu akumulator terpisah untuk total produksi hari yang mencapai target
    pass  # Silakan lengkapi sendiri!
```

### 📋 Contoh Output:
**Input:** `120, 95, 70, 100, 80, -1`
```
=== REKAP PRODUKSI ===
Banyak hari              : 5
Total produksi           : 465
Rata-rata per hari       : 93.00
Hari mencapai target (100): 2
Tertinggi                : 120 unit (hari ke-1)
Terendah                 : 70 unit (hari ke-3)
```

**Input:** langsung `-1`
```
=== REKAP PRODUKSI ===
Belum ada data produksi.
```

---

## 7. 💡 Tips & Common Errors dari Asprak

1. **❌ Inisialisasi Nilai Ekstrem dengan `0`**
   - **Penyebab:** Memulai `tertinggi = 0` padahal semua data negatif, atau `terendah = 0` padahal semua data positif.
   - **Solusi:** Gunakan `None` atau data pertama sebagai nilai awal.
   ```python
   # ❌ SALAH
   tertinggi = 0
   
   # ✅ BENAR
   tertinggi = None
   # atau
   if urutan == 1 or x > tertinggi:
       tertinggi = x
   ```

2. **❌ Pembagian dengan Nol (`ZeroDivisionError`)**
   - **Penyebab:** Menghitung rata-rata tanpa memeriksa apakah pembaginya (banyak data) bernilai `0`.
   - **Solusi:** Selalu cek `if banyak == 0:` sebelum pembagian.

3. **❌ Sentinel Ikut Terproses**
   - **Penyebab:** Membaca input di awal blok `while` alih-alih di akhir.
   - **Solusi:** Ingat pola "baca dua kali" — sekali sebelum `while`, sekali di akhir blok.

4. **❌ Off-by-One Error**
   - **Penyebab:** Bingung antara `<` dan `<=` pada kondisi `while`.
   - **Solusi:** Buat tabel penelusuran di kertas sebelum menjalankan program!

5. **❌ Lupa Mengubah Variabel Kondisi**
   - **Penyebab:** Pada `while`, variabel yang dicek tidak pernah diperbarui → *infinite loop*.
   - **Solusi:** Pastikan ada baris yang mengubah variabel kondisi di dalam blok (misal: `n = n + 1`).

6. **✅ Best Practice: Komentar di Awal File**
   - Sebelum menulis kode, tuliskan sebagai komentar:
     - Sub-masalah apa saja yang ada
     - Pola apa yang digunakan untuk tiap sub-masalah
     - Variabel beserta nilai awalnya
   - Ini akan menghemat waktu debugging secara drastis!

---

*Jika ada kendala, jangan ragu untuk bertanya saat sesi praktikum berlangsung. Dan ingat buat tabel penelusuran di kertas sebelum menyalahkan komputermu!* 💪