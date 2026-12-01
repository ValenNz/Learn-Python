Berikut adalah **README.md** lengkap dan terstruktur untuk **Modul Praktikum 9: Fungsi, Parameter, dan Nilai Kembalian**.

---

```markdown
# 🧩 Modul Praktikum 9: Fungsi, Parameter, dan Nilai Kembalian

**Mata Kuliah:** Algoritma dan Pemrograman  
**Program Studi:** S1 Sistem Informasi  
**Bahasa Pemrograman:** Python 3  

<div align="center">

> *"Fungsi adalah cara kita mengajarkan komputer melakukan tugas baru.*  
> *Seperti resep masakan: sekali ditulis, bisa dipakai berkali-kali,*  
> *dengan bahan (parameter) yang berbeda, menghasilkan hidangan (return) yang tepat."*

</div>

Selamat datang di sesi praktikum kesembilan! 🚀  
Modul ini adalah **titik balik** dalam perjalanan belajar pemrograman Anda. Setelah 8 modul menulis kode yang berjalan dari atas ke bawah, kini Anda akan belajar cara **memecah program besar menjadi bagian-bagian kecil** yang dapat digunakan kembali. Fungsi adalah fondasi dari pemrograman modern — tanpa fungsi, program Anda akan menjadi ribuan baris kode yang tidak terorganisir.

---

## 📑 Daftar Isi
1. [Mengapa Fungsi?](#1-mengapa-fungsi)
2. [Anatomi Fungsi](#2-anatomi-fungsi)
3. [Parameter vs Argumen](#3-parameter-vs-argumen)
4. [return vs print](#4-return-vs-print)
5. [Lingkup Variabel (Scope)](#5-lingkup-variabel-scope)
6. [Modul math dan random](#6-modul-math-dan-random)
7. [Pengenalan Rekursi](#7-pengenalan-rekursi)
8. [Panduan Latihan Praktikum](#8-panduan-latihan-praktikum)
9. [Studi Kasus: Kalkulator Nilai Akhir](#9-studi-kasus-kalkulator-nilai-akhir-mahasiswa)
10. [💡 Tips & Common Errors dari Asprak](#10-tips--common-errors-dari-asprak)

---

## 1. Mengapa Fungsi?

Bayangkan Anda menulis program yang harus menghitung luas persegi panjang **10 kali** dengan ukuran berbeda. Tanpa fungsi, Anda akan menulis kode yang sama 10 kali. Dengan fungsi, Anda menulis **sekali**, lalu memanggilnya 10 kali.

### Manfaat Fungsi:
| Manfaat | Penjelasan |
| :--- | :--- |
| **Reusability** | Kode yang sama tidak perlu ditulis berulang |
| **Readability** | Program lebih mudah dibaca karena setiap bagian punya nama |
| **Testability** | Setiap fungsi dapat diuji secara terpisah |
| **Maintainability** | Perubahan aturan cukup dilakukan di satu tempat |

---

## 2. Anatomi Fungsi

Fungsi didefinisikan dengan kata kunci `def`, diikuti nama fungsi, daftar parameter, dan titik dua.

### Sintaks Dasar:
```python
def nama_fungsi(parameter1, parameter2):
    # Badan fungsi (indented)
    hasil = parameter1 + parameter2
    return hasil
```

### Komponen Fungsi:
| Komponen | Penjelasan |
| :--- | :--- |
| `def` | Kata kunci untuk mendefinisikan fungsi |
| `nama_fungsi` | Nama yang digunakan untuk memanggil fungsi (gunakan `snake_case`) |
| `parameter` | Variabel penampung yang ditulis di dalam kurung |
| `return` | Mengirim nilai kembali ke pemanggil |
| Badan fungsi | Kode yang dijalankan saat fungsi dipanggil |

### Contoh:
```python
def hitung_luas(panjang, lebar):
    luas = panjang * lebar
    return luas

hasil = hitung_luas(4, 3)
print(hasil)  # Output: 12
```

⚠️ **ATURAN EMAS:** Fungsi **harus didefinisikan sebelum dipanggil**. Jika Anda memanggil fungsi sebelum mendefinisikannya, Python akan menampilkan `NameError`.

---

## 3. Parameter vs Argumen

| Istilah | Pengertian | Contoh pada `hitung_luas` |
| :--- | :--- | :--- |
| **Parameter** | Variabel penampung yang ditulis pada header fungsi | `panjang`, `lebar` |
| **Argumen** | Nilai nyata yang dikirim saat fungsi dipanggil | `4`, `3` |

Argumen dipasangkan ke parameter **sesuai urutannya**. Jumlah argumen harus sama dengan jumlah parameter; jika tidak, Python menampilkan `TypeError`.

---

## 4. return vs print

Ini adalah **kesalahpahaman paling umum** di kalangan pemula!

| Aspek | `print()` | `return` |
| :--- | :--- | :--- |
| **Fungsi** | Menampilkan nilai ke layar | Mengirim nilai kembali ke pemanggil |
| **Hasil dapat disimpan di variabel?** | ❌ Tidak (variabel berisi `None`) | ✅ Ya |
| **Hasil dapat dihitung lagi?** | ❌ Tidak | ✅ Ya |
| **Ditujukan untuk** | Manusia yang membaca layar | Program yang memakai hasilnya |

### Contoh Perbedaan:
```python
def luas_cetak(p, l):
    print(p * l)

def luas(p, l):
    return p * l

a = luas_cetak(3, 4)  # Mencetak 12, tapi a berisi None
print(a)               # Output: None

b = luas(3, 4)         # Tidak mencetak apa-apa
print(b + 10)          # Output: 22 (12 + 10)
```

💡 **Tips:** Gunakan `print` untuk **menampilkan informasi ke pengguna**, gunakan `return` untuk **mengirim data ke bagian lain program**.

⚠️ **Catatan:** Pernyataan `return` juga **langsung menghentikan fungsi**. Baris di bawah `return` yang sudah dijalankan tidak akan dieksekusi.

---

## 5. Lingkup Variabel (Scope)

| Jenis Variabel | Lingkup | Akses |
| :--- | :--- | :--- |
| **Lokal** | Di dalam fungsi | Hanya bisa diakses dari dalam fungsi tersebut |
| **Global** | Di luar semua fungsi | Bisa dibaca dari dalam fungsi |

### Contoh:
```python
bonus = 10  # Variabel global

def tambah_bonus(nilai):
    hasil = nilai + bonus  # hasil adalah variabel lokal
    return hasil

print(tambah_bonus(80))  # Output: 90
print(hasil)             # ❌ NameError: hasil tidak dikenali di luar fungsi
```

💡 **Best Practice:** Kirim data ke fungsi melalui **parameter** dan ambil hasilnya melalui **return**. Hindari bergantung pada variabel global karena membuat kode sulit dilacak.

---

## 6. Modul math dan random

Python menyediakan modul berisi fungsi siap pakai. Modul dimuat dengan `import`, kemudian fungsinya dipanggil dengan format `nama_modul.nama_fungsi(argumen)`.

### Modul math:
| Pemanggilan | Hasil | Keterangan |
| :--- | :--- | :--- |
| `math.sqrt(16)` | `4.0` | Akar kuadrat |
| `math.ceil(4.2)` | `5` | Pembulatan ke atas |
| `math.floor(4.8)` | `4` | Pembulatan ke bawah |
| `math.pi` | `3.14159...` | Konstanta pi |

### Modul random:
| Pemanggilan | Hasil | Keterangan |
| :--- | :--- | :--- |
| `random.randint(1, 6)` | Bilangan bulat acak 1-6 | Kedua batas termasuk |
| `random.random()` | Bilangan desimal acak | Antara 0 dan < 1 |

### Contoh:
```python
import math
import random

print(math.sqrt(16))           # 4.0
print(random.randint(1, 6))    # Angka acak 1-6
```

---

## 7. Pengenalan Rekursi

Rekursi adalah fungsi yang **memanggil dirinya sendiri**. Setiap fungsi rekursif memiliki dua bagian:

| Bagian | Penjelasan |
| :--- | :--- |
| **Base case** | Kondisi berhenti yang jawabannya langsung diketahui |
| **Recursive case** | Pemanggilan fungsi itu sendiri dengan masalah yang lebih kecil |

### Contoh Faktorial:
```python
def faktorial(n):
    if n == 0:           # Base case
        return 1
    return n * faktorial(n - 1)  # Recursive case

print(faktorial(4))  # Output: 24 (4 × 3 × 2 × 1)
```

⚠️ **Peringatan:** Rekursi tanpa base case akan terus memanggil dirinya sampai Python berhenti dengan `RecursionError`.

---

Semoga membantu! 🚀