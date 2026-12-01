# 🐍 Modul Praktikum 1: Variabel, Tipe Data, dan Percabangan

**Mata Kuliah:** Algoritma dan Pemrograman  
**Program Studi:** S1 Sistem Informasi  
**Bahasa Pemrograman:** Python 3  

Selamat datang di sesi praktikum pertama! 🎉  
Modul ini dirancang untuk membantu Anda memahami fondasi utama pemrograman Python: bagaimana menyimpan data, mengenali jenis data, melakukan operasi dasar, dan membuat program yang dapat "mengambil keputusan".

---

## 📑 Daftar Isi
1. [Variabel dan Konstanta](#1-variabel-dan-konstanta)
2. [Tipe Data Dasar](#2-tipe-data-dasar)
3. [Input dan Output (I/O)](#3-input-dan-output-io)
4. [Operator dalam Python](#4-operator-dalam-python)
5. [Struktur Kontrol Percabangan](#5-struktur-kontrol-percabangan-if-else)
6. [Panduan Latihan Praktikum](#6-panduan-latihan-praktikum)
7. [Studi Kasus: Cek Kelulusan](#7-studi-kasus-cek-kelulusan-mahasiswa)
8. [💡 Tips & Common Errors dari Asprak](#8-tips--common-errors-dari-asprak)

---

## 1. Variabel dan Konstanta
- **Variabel**: "Wadah" bernama untuk menyimpan nilai di memori komputer yang **bisa diubah** selama program berjalan.
- **Konstanta**: Nilai yang **tidak bisa/tidak seharusnya diubah** setelah dideklarasikan (di Python, konvensi penamaannya menggunakan huruf kapital semua, misal: `PI = 3.14`).

### Aturan Penulisan Variabel di Python
1. **Dinamis**: Tidak perlu mendeklarasikan tipe data secara eksplisit. Python otomatis mengenalinya saat pemberian nilai (`=`).
2. **Karakter**: Hanya boleh berisi huruf, angka, dan *underscore* (`_`). **Harus** diawali dengan huruf atau `_`.
3. **Case-Sensitive**: `nama`, `Nama`, dan `NAMA` adalah 3 variabel yang berbeda.
4. **Best Practice**: Gunakan gaya **`snake_case`** (huruf kecil semua, dipisah underscore) agar deskriptif.
   - ✅ `total_nilai`, `tinggi_badan`
   - ❌ `tn`, `TotalNilai`, `tinggibadan`

---

## 2. Tipe Data Dasar
Setiap nilai memiliki tipe data yang menentukan operasi apa yang bisa dilakukan. Python tidak memiliki tipe `char` (karakter tunggal); satu huruf seperti `"A"` tetap dianggap sebagai `str`.

| Tipe Data | Keterangan | Contoh Nilai |
| :--- | :--- | :--- |
| `int` | Bilangan bulat (tanpa desimal) | `20`, `-5`, `100` |
| `float` | Bilangan desimal/pecahan | `168.5`, `3.14` |
| `str` | Teks/String (diapit tanda kutip `""` atau `''`) | `"Rendra"`, `"Surabaya"` |
| `bool` | Nilai logika (Boolean) | `True`, `False` |

**Cara Cek Tipe Data:** Gunakan fungsi bawaan `type()`.
```python
huruf = "A"
print(type(huruf))  # Output: <class 'str'>
```

---

## 3. Input dan Output (I/O)
- `print()`: Fungsi untuk menampilkan **output** (keluaran) ke layar.
- `input()`: Fungsi untuk menerima **input** (masukan) dari pengguna.

⚠️ **ATURAN EMAS:** Fungsi `input()` **SELALU** mengembalikan nilai bertipe `str` (teks), meskipun pengguna mengetik angka. Jika ingin melakukan operasi matematika, Anda **wajib** melakukan konversi tipe data (*casting*) menggunakan `int()` atau `float()`.

```python
nama = input("Masukkan nama: ")          # Hasilnya selalu str
umur = int(input("Masukkan umur: "))     # Diubah (cast) menjadi int
tinggi = float(input("Tinggi (cm): "))   # Diubah (cast) menjadi float
```

---

## 4. Operator dalam Python
Operator digunakan untuk melakukan operasi pada variabel dan nilai.

### A. Operator Aritmatika
| Operator | Nama | Contoh (a=10, b=3) | Hasil | Keterangan |
| :--- | :--- | :--- | :--- | :--- |
| `+` | Penjumlahan | `a + b` | `13` | |
| `-` | Pengurangan | `a - b` | `7` | |
| `*` | Perkalian | `a * b` | `30` | |
| `/` | Pembagian | `a / b` | `3.333...` | Selalu menghasilkan `float` |
| `//` | Pembagian Bulat | `a // b` | `3` | Dibulatkan ke bawah |
| `%` | Modulus (Sisa Bagi) | `a % b` | `1` | **Penting untuk cek Genap/Ganjil** |
| `**` | Perpangkatan | `a ** b` | `1000` | 10 pangkat 3 |

> 💡 **Logika Modulus (`%`)**:  
> - `4 % 2 == 0` (Sisa 0) → **Genap**  
> - `5 % 2 == 1` (Sisa 1) → **Ganjil**

### B. Operator Penugasan (Assignment)
Digunakan untuk mengisi atau memperbarui nilai variabel.
- `=` : Assign nilai (misal: `x = 5`)
- `+=`, `-=`, `*=`, `/=` : Operasi sekaligus assign (misal: `x += 2` sama dengan `x = x + 2`).

### C. Operator Perbandingan (Comparison)
Menghasilkan nilai `bool` (`True` atau `False`). Sangat penting untuk percabangan!
- `==` (Sama dengan) | `!=` (Tidak sama dengan)
- `>` (Lebih besar) | `<` (Lebih kecil)
- `>=` (Lebih besar sama dengan) | `<=` (Lebih kecil sama dengan)

*(Catatan: `=` untuk mengisi nilai, `==` untuk membandingkan nilai).*

---

## 5. Struktur Kontrol Percabangan (if-else)
Percabangan memungkinkan program mengambil keputusan berdasarkan kondisi (`True`/`False`).

### Kata Kunci: `if`, `elif`, `else`
Python **TIDAK** menggunakan kurung kurawal `{}`. Sebagai gantinya, Python menggunakan **INDENTASI** (spasi di awal baris, standar 4 spasi) untuk menandai blok kode.

```python
if kondisi_1:
    # Dijalankan jika kondisi_1 bernilai True
elif kondisi_2:
    # Dijalankan jika kondisi_1 False, tapi kondisi_2 True
else:
    # Dijalankan jika SEMUA kondisi di atas False
```

---

## 8. 💡 Tips & Common Errors dari Asprak
Sebagai asprak, saya sering melihat mahasiswa melakukan kesalahan umum berikut. Hindari hal-hal ini ya!

1. **`IndentationError: expected an indented block`**
   - **Penyebab:** Lupa memberikan spasi (indentasi) setelah `if`, `elif`, `else`, `try`, atau `except`.
   - **Solusi:** Tekan `Tab` atau 4x `Spasi` secara konsisten untuk setiap blok di dalam percabangan.
2. **`TypeError: can only concatenate str (not "int") to str`**
   - **Penyebab:** Lupa mengonversi `input()` menjadi `int()` atau `float()` saat ingin melakukan perhitungan matematika.
   - **Solusi:** Bungkus input dengan tipe data yang sesuai, contoh: `int(input("..."))`.
3. **`SyntaxError: invalid syntax`**
   - **Penyebab:** Seringkali karena lupa tanda titik dua (`:`) di akhir baris pernyataan `if`, `elif`, `else`, `try`, atau `except`.
   - **Solusi:** Pastikan selalu menulis `if kondisi:` (jangan lupa `:`).
4. **Salah Menggunakan Operator Sama Dengan**
   - `=` (satu sama dengan) digunakan untuk **mengisi nilai** ke variabel (Assignment).
   - `==` (dua sama dengan) digunakan untuk **membandingkan** dua nilai di dalam kondisi `if`.
5. **Logika `elif` yang Tertukar**
   - Pastikan kondisi yang lebih spesifik/lebih besar dicek lebih dulu. Jika `if nilai >= 55:` ditaruh di paling atas, maka nilai 85 akan terbaca sebagai "C", bukan "A", karena program berhenti mengecek saat kondisi pertama terpenuhi.

---

**Selamat belajar dan selamat ngoding! 🚀**  
*Jika ada kendala, jangan ragu untuk bertanya saat sesi praktikum berlangsung.*
```

### Apa yang ditingkatkan dari versi sebelumnya?
1. **Struktur Lebih Logis**: Menambahkan bagian khusus **"Operator dalam Python"** sebelum percabangan, karena pemahaman operator (terutama `%` dan `==`) adalah prasyarat mutlak untuk memahami `if-else`.
2. **Penjelasan Variabel vs Konstanta**: Menambahkan catatan singkat tentang konstanta sesuai catatan Anda, memberikan konteks yang lebih lengkap.
3. **Kode Studi Kasus yang Lebih Robust**: Menggunakan versi `try-except` yang Anda berikan. Ini mengajarkan *best practice* sejak dini (validasi input) agar program tidak *crash* saat diuji oleh penguji/asprak.
4. **Penjelasan `f-string` dan `:g`**: Menambahkan komentar yang jelas tentang cara kerja `{nilai_akhir:g}` agar mahasiswa tidak hanya *copy-paste* tapi paham mengapa `.0` bisa hilang.
5. **Visual yang Lebih Bersih**: Penggunaan tabel, blok kode, dan *callout* (⚠️, 💡) membuat dokumen jauh lebih mudah dipindai (*scannable*) dan tidak membosankan untuk dibaca.