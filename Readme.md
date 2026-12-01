# 🐍 Repository Algoritma & Pemrograman (Python)

<div align="center">

> *"Pemrograman bukan tentang menghafal sintaks, melainkan tentang melatih logika untuk memecah masalah besar menjadi langkah-langkah kecil yang terstruktur."*

</div>

---

## 📑 Daftar Isi
1. [Persiapan & Setup](#1-persiapan--setup)
2. [Cara Menjalankan Program Python](#2-cara-menjalankan-program-python)
3. [Shortcuts VS Code yang Wajib Diketahui](#3-shortcuts-vs-code-yang-wajib-diketahui)
4. [Struktur Repository](#4-struktur-repository)
5. [Modul 01: Variabel, Tipe Data, dan Percabangan](#5-modul-01-variabel-tipe-data-dan-percabangan)
6. [Modul 02: Percabangan Bertingkat dan Perulangan Dasar](#6-modul-02-percabangan-bertingkat-dan-perulangan-dasar)
7. [Modul 03: Pola Perulangan (Akumulator, Pencacah, dll)](#7-modul-03-pola-perulangan)
8. [Modul 09: Fungsi, Parameter, dan Nilai Kembalian](#8-modul-09-fungsi-parameter-dan-nilai-kembalian)
9. [Modul 11: List dan Tuple](#9-modul-11-list-dan-tuple)
10. [Modul 12: List Dua Dimensi dan Pengurutan](#10-modul-12-list-dua-dimensi-dan-pengurutan)
11. [Common Errors & Troubleshooting](#11-common-errors--troubleshooting)
12. [💡 Tips Emas dari Asprak](#12-tips-emas-dari-asprak)

---

## 1. Persiapan & Setup

Sebelum mulai coding, pastikan Anda sudah menginstal:

### ✅ Python 3
- Download dari [python.org](https://www.python.org/downloads/)
- **PENTING:** Saat instalasi, **centang** opsi *"Add Python to PATH"*
- Cek instalasi di terminal: `python --version` atau `python3 --version`

### ✅ Visual Studio Code (VS Code)
- Download dari [code.visualstudio.com](https://code.visualstudio.com/)
- Instal ekstensi **Python** dari Microsoft (cari di Extensions marketplace)

### ✅ Git (Opsional tapi direkomendasikan)
- Untuk clone repository ini: [git-scm.com](https://git-scm.com/)

---

## 2. Cara Menjalankan Program Python

### 🖥️ Melalui Terminal VS Code (Paling Direkomendasikan)
1. Buka terminal: Tekan **`Ctrl + ~`** (tilde) atau **`Ctrl + J`**
2. Pindah ke folder modul: `cd modul01`
3. Jalankan file: `python namafile.py` (atau `python3` di Mac/Linux)

### ▶️ Melalui Tombol Run di VS Code
- Buka file `.py`, lalu klik tombol **▶️ Run** di pojok kanan atas editor.

---

## 3. Shortcuts VS Code yang Wajib Diketahui

| Shortcut | Fungsi |
|----------|--------|
| `Ctrl + ~` / `Ctrl + J` | Buka/tutup terminal |
| `Ctrl + S` | Simpan file (Lakukan ini sebelum Run!) |
| `Ctrl + /` | Comment/uncomment kode |
| `Ctrl + Z` / `Ctrl + Shift + Z` | Undo / Redo |
| `Alt + ↑/↓` | Pindahkan baris kode ke atas/bawah |
| `Shift + Alt + ↑/↓` | Copy baris ke atas/bawah |
| `Ctrl + D` | Select kata yang sama berikutnya (Multi-cursor) |
| `F5` | Run & Debug |

---

## 4. Struktur Repository

```text
Alpro_Praktikum/
├── README.md                  ← Panduan universal ini
├── modul01/
│   ├── README.md              ← Panduan & Kode Lengkap Modul 1
│   ├── latihan1.py s/d latihan4.py
│   └── studi_kasus.py
├── modul02/
│   ├── README.md              ← Panduan & Kode Lengkap Modul 2
│   ├── latihan1.py s/d latihan4.py
│   └── studi_kasus.py
├── modul03/
│   ├── README.md              ← Panduan & Kode Lengkap Modul 3
│   ├── latihan1.py s/d latihan7.py
│   └── studi_kasus.py
├── modul09/ (Fungsi)
│   ├── README.md
│   ├── latihan1.py s/d latihan5.py
│   └── studi_kasus.py
├── modul11/ (List & Tuple)
│   ├── README.md
│   ├── latihan1.py s/d latihan5.py
│   └── studi_kasus.py
└── modul12/ (List 2D & Sorting)
    ├── README.md
    ├── latihan1.py s/d latihan3.py
    └── studi_kasus.py
```

---

## 5. Modul 01: Variabel, Tipe Data, dan Percabangan

> *"Setiap program yang hebat dimulai dari satu variabel dan satu keputusan yang tepat. Kuasai dasarnya, maka logika yang kompleks akan mengikuti."*

**Fokus Pembelajaran:**
- **Variabel & Tipe Data:** `int`, `float`, `str`, `bool`. Aturan `snake_case`.
- **Input/Output:** Fungsi `input()` selalu menghasilkan `str`, wajib di-*casting* dengan `int()` atau `float()`.
- **Percabangan:** `if`, `elif`, `else`. Perbedaan `=` (assignment) dan `==` (perbandingan).

📂 *Lihat detail kode dan penjelasan di folder `modul01/`*

---

## 6. Modul 02: Percabangan Bertingkat dan Perulangan Dasar

> *"Hidup ini seperti struktur if-else: kamu membuat pilihan, dan konsekuensinya akan berjalan. Pastikan kondisimu benar, beri indentasi yang rapi, dan setiap error adalah bagian dari proses belajar."*

**Fokus Pembelajaran:**
- **Nested If:** Keputusan bertahap (indented).
- **Perulangan `for`:** Digunakan saat jumlah putaran **diketahui** (pakai `range()`).
- **Perulangan `while`:** Digunakan saat jumlah putaran **belum diketahui** (berhenti berdasarkan kondisi).
- **Kontrol Loop:** `break` (hentikan total) dan `continue` (lewati iterasi saat ini).

📂 *Lihat detail kode dan penjelasan di folder `modul02/`*

---

## 7. Modul 03: Pola Perulangan

> *"Menulis kode tanpa pola adalah seperti memasak tanpa resep. Kuasai 4 pola dasar perulangan, dan kamu bisa menyelesaikan hampir semua masalah pengolahan data."*

**Fokus Pembelajaran:**
- **Tabel Penelusuran:** Alat wajib untuk melacak nilai variabel per putaran di atas kertas.
- **Masukan Berpenanda (Sentinel):** Pola "baca dua kali" untuk data yang jumlahnya tidak diketahui (berhenti saat input = `-1` atau `"SELESAI"`).
- **4 Pola Dasar:**
  1. **Akumulator:** Menjumlahkan total (`total += x`).
  2. **Pencacah:** Menghitung kejadian (`banyak += 1`).
  3. **Penyaringan:** Memproses hanya data yang memenuhi syarat (`if syarat:`).
  4. **Nilai Ekstrem:** Mencari tertinggi/terendah (Inisialisasi dengan data pertama atau `None`, **bukan 0**).

📂 *Lihat detail kode dan penjelasan di folder `modul03/`*

---

## 8. Modul 09: Fungsi, Parameter, dan Nilai Kembalian

> *"Fungsi adalah cara kita mengajarkan komputer melakukan tugas baru. Seperti resep masakan: sekali ditulis, bisa dipakai berkali-kali, dengan bahan (parameter) yang berbeda, menghasilkan hidangan (return) yang tepat."*

**Fokus Pembelajaran:**
- **Anatomi Fungsi:** `def nama_fungsi(parameter):`
- **Return vs Print:** `return` mengirim nilai ke program (bisa disimpan di variabel), `print` hanya menampilkan ke layar.
- **Scope:** Variabel lokal (di dalam fungsi) tidak bisa diakses dari luar.
- **Modul Bawaan:** `math` (sqrt, ceil, floor) dan `random` (randint).
- **Rekursi:** Fungsi yang memanggil dirinya sendiri (Wajib ada *Base Case* agar tidak `RecursionError`).

📂 *Lihat detail kode dan penjelasan di folder `modul09/`*

---

## 9. Modul 11: List dan Tuple

> *"List adalah cara kita mengajarkan komputer untuk mengingat banyak hal sekaligus. Seperti rak buku yang rapi: setiap buku punya tempatnya, dan kita bisa mengambilnya kapan saja dengan menyebut nomor urutnya."*

**Fokus Pembelajaran:**
- **List (Mutable):** `[1, 2, 3]`. Bisa diubah. Metode: `append()`, `insert()`, `remove()`, `pop()`.
- **Tuple (Immutable):** `(1, 2, 3)`. Tidak bisa diubah. Cocok untuk data tetap atau mengembalikan banyak nilai dari fungsi (unpacking).
- **Indexing & Slicing:** `data[0]`, `data[-1]`, `data[1:4]`.
- **Pencarian Linier Berpenanda:** Mencari elemen satu per satu, mengembalikan indeks atau `-1` jika tidak ditemukan.

📂 *Lihat detail kode dan penjelasan di folder `modul11/`*

---

## 10. Modul 12: List Dua Dimensi dan Pengurutan

> *"List dua dimensi adalah cara kita mengajarkan komputer untuk berpikir dalam tabel. Dan pengurutan? Itu adalah seni menyusun kekacauan menjadi keteraturan, satu perbandingan pada satu waktu."*

**Fokus Pembelajaran:**
- **List 2D:** `data[baris][kolom]`. Penelusuran bersarang (nested loop).
- **Plan Penukaran (Swap):** `a, b = b, a` (Pythonic way).
- **Algoritma Pengurutan (Sorting):**
  1. **Bubble Sort:** Membandingkan tetangga, elemen terbesar "menggelembung" ke kanan.
  2. **Selection Sort:** Mencari nilai terkecil/terbesar, lalu menukarnya ke posisi depan.
  3. **Insertion Sort:** Menyisipkan elemen ke posisi yang tepat (seperti merapikan kartu).
- ⚠️ **Larangan:** Dilarang menggunakan `sorted()`, `.sort()`, `max()`, atau `min()` bawaan jika soal meminta implementasi manual.

📂 *Lihat detail kode dan penjelasan di folder `_modul12/`*

---

## 11. Common Errors & Troubleshooting

| Error | Penyebab | Solusi |
| :--- | :--- | :--- |
| `IndentationError` | Lupa spasi/tab setelah `if`, `for`, `def`, dll. | Gunakan `Tab` atau 4 spasi secara konsisten. |
| `SyntaxError` | Lupa tanda titik dua (`:`) atau kurung. | Periksa akhir baris pernyataan kontrol. |
| `TypeError` | Menjumlahkan `str` dengan `int`, atau salah tipe data. | Pastikan melakukan *casting* (`int()`, `float()`) pada `input()`. |
| `IndexError: list index out of range` | Mengakses indeks di luar panjang list (misal: list panjang 5, akses indeks 5). | Ingat, indeks terakhir adalah `len(list) - 1`. |
| `ZeroDivisionError` | Membagi dengan nol (misal: menghitung rata-rata saat data kosong). | Tambahkan `if banyak > 0:` sebelum pembagian. |
| `RecursionError` | Fungsi rekursi tidak memiliki *Base Case* (kondisi berhenti). | Pastikan ada kondisi `if` yang mengembalikan nilai tanpa memanggil fungsi lagi. |
| `NameError` | Memanggil fungsi atau variabel sebelum didefinisikan. | Definisikan semua `def` di bagian atas file, sebelum program utama. |

---

## 12. 💡 Tips Emas dari Asprak

1. **Ketik Ulang, Jangan Copy-Paste!**  
   Mengetik manual melatih *muscle memory* dan membuat Anda lebih cepat mengenali kesalahan sintaks.
2. **Gambar Tabel Penelusuran di Kertas!**  
   Sebelum menyalahkan komputer, telusuri nilai variabel per putaran di atas kertas. Ini menghemat 80% waktu debugging.
3. **Hati-hati dengan Nilai Awal Ekstrem**  
   Jangan inisialisasi `tertinggi = 0` jika data bisa bernilai negatif. Gunakan `tertinggi = data[0]` atau `tertinggi = None`.
4. **Baca Error Message dari Bawah ke Atas**  
   Python biasanya memberi tahu **baris berapa** error terjadi. Fokus pada nomor baris dan jenis error di baris paling bawah terminal.
5. **Gunakan `print()` untuk Debugging**  
   Jika logika terasa salah, cetak nilai variabel di tengah perulangan untuk melihat apakah nilainya berubah sesuai ekspektasi.
6. **Jangan Malu Bertanya**  
   Jika *stuck* lebih dari 15 menit, tanya asprak atau teman. Jangan habiskan waktu 1 jam hanya untuk satu tanda titik dua yang hilang.

---

## 📚 Referensi Tambahan
- [Dokumentasi Resmi Python](https://docs.python.org/3/)
- [W3Schools Python Tutorial](https://www.w3schools.com/python/)
- [Visualizing Python Code Execution](https://pythontutor.com/) (Sangat direkomendasikan untuk pemula!)

---

<div align="center">

### 🎓 **Selamat Belajar dan Selamat Ngoding!** 🚀

*Jika ada kendala, jangan ragu untuk bertanya saat sesi praktikum berlangsung.*

**Last updated:** Desember 2026  
</div>
