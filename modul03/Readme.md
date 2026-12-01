# 🐍 Modul Praktikum 3: Pola Perulangan — Penelusuran, Penanda, dan Pengolahan Data

<div align="center">

> *"Menulis kode tanpa pola adalah seperti memasak tanpa resep — kamu bisa selesai, tapi hasilnya tidak pernah konsisten.*  
> *Kuasai 4 pola dasar perulangan, dan kamu bisa menyelesaikan hampir semua masalah pengolahan data."*

</div>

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

## 6. 💡 Tips & Common Errors dari Asprak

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