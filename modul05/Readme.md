# 🐍 Modul Praktikum 5: List dan Tuple

<div align="center">

> *"List adalah cara kita mengajarkan komputer untuk mengingat banyak hal sekaligus.*  
> *Seperti rak buku yang rapi: setiap buku punya tempatnya, dan kita bisa mengambilnya kapan saja*  
> *dengan menyebut nomor urutnya — atau bahkan nomor dari belakang!"*

</div>

---

## 📑 Daftar Isi
1. [Apa itu List?](#1-apa-itu-list)
2. [Mengubah Isi List](#2-mengubah-isi-list)
3. [Slicing: Mengambil Sebagian List](#3-slicing-mengambil-sebagian-list)
4. [Menelusuri List dengan for](#4-menelusuri-list-dengan-for)
5. [Pencarian Linier Berpenanda](#5-pencarian-linier-berpenanda)
6. [Tuple: List yang Tak Bisa Diubah](#6-tuple-list-yang-tak-bisa-diubah)
7. [Panduan Latihan Praktikum](#7-panduan-latihan-praktikum)
8. [Studi Kasus: Rekap Nilai Kelas](#8-studi-kasus-rekap-nilai-kelas)
9. [💡 Tips & Common Errors dari Asprak](#9-tips--common-errors-dari-asprak)

---

## 1. Apa itu List?

**List** adalah tipe data yang menyimpan **banyak nilai dalam satu variabel**. Nilai-nilai di dalam list disebut **elemen**, ditulis di antara tanda kurung siku `[]` dan dipisahkan koma. Setiap elemen memiliki nomor posisi yang disebut **indeks**, dimulai dari **0**.

### Mengapa List Penting?
Tanpa list, menyimpan nilai 5 mahasiswa membutuhkan 5 variabel (`nilai1` sampai `nilai5`). Dengan list, cukup satu variabel `nilai` yang bisa ditelusuri dengan perulangan.

### Contoh Dasar:
```python
nilai = [80, 75, 90, 62, 88]
print(nilai[0])    # Output: 80 (elemen pertama)
print(nilai[-1])   # Output: 88 (elemen terakhir)
print(len(nilai))  # Output: 5  (banyaknya elemen)
```

### Indeks Positif vs Negatif:
| Elemen | 80 | 75 | 90 | 62 | 88 |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Indeks positif** | 0 | 1 | 2 | 3 | 4 |
| **Indeks negatif** | -5 | -4 | -3 | -2 | -1 |

> 💡 **Ingat:** Indeks terakhir selalu `len(list) - 1`. Mengakses indeks di luar batas akan menghasilkan `IndexError`.

---

## 2. Mengubah Isi List

List bersifat **mutable**, artinya isinya **bisa diubah** setelah dibuat. Ini adalah perbedaan utama dengan tuple (yang akan dibahas nanti).

### Method List yang Sering Dipakai:
| Perintah | Kegunaan | Contoh |
| :--- | :--- | :--- |
| `data[i] = x` | Mengganti elemen pada indeks `i` | `buah[1] = "melon"` |
| `data.append(x)` | Menambah `x` di **akhir** list | `buah.append("pisang")` |
| `data.insert(i, x)` | Menyisipkan `x` pada indeks `i` | `buah.insert(1, "keju")` |
| `data.remove(x)` | Menghapus elemen **pertama** yang bernilai `x` | `buah.remove("susu")` |
| `data.pop()` | Mengambil dan menghapus elemen **terakhir** | `terakhir = buah.pop()` |
| `x in data` | `True` jika `x` ada di dalam list | `"apel" in buah` |

### Perbedaan `remove` vs `pop`:
- `remove(x)` → menghapus berdasarkan **nilai**
- `pop()` → menghapus elemen **terakhir** dan **mengembalikan nilainya**

---

## 3. Slicing: Mengambil Sebagian List

**Slicing** mengambil sebagian list dengan format `data[awal:akhir:langkah]`. Indeks awal **termasuk**, sedangkan akhir **tidak termasuk** — sama seperti aturan `range()`.

### Contoh:
```python
angka = [10, 20, 30, 40, 50, 60]
print(angka[1:4])   # [20, 30, 40]    (indeks 1, 2, 3)
print(angka[:3])    # [10, 20, 30]    (dari awal sampai indeks 2)
print(angka[3:])    # [40, 50, 60]    (dari indeks 3 sampai akhir)
print(angka[::2])   # [10, 30, 50]    (setiap 2 langkah)
```

### Pola Slicing:
| Pola | Arti |
| :--- | :--- |
| `data[awal:akhir]` | Dari indeks `awal` sampai sebelum `akhir` |
| `data[:akhir]` | Dari awal sampai sebelum `akhir` |
| `data[awal:]` | Dari `awal` sampai akhir |
| `data[::langkah]` | Seluruh list dengan loncatan `langkah` |

---

## 4. Menelusuri List dengan for

Ada **dua cara** menelusuri list dengan `for`:

### Cara 1: Langsung per Elemen (paling sederhana)
```python
nilai = [80, 75, 90, 62, 88]
for n in nilai:
    print(n, end=" ")
# Output: 80 75 90 62 88
```

### Cara 2: Per Indeks (ketika posisi juga dibutuhkan)
```python
for i in range(len(nilai)):
    print("Indeks", i, "->", nilai[i])
# Output:
# Indeks 0 -> 80
# Indeks 1 -> 75
# ... dst
```

> 💡 **Tips:** Gunakan **Cara 1** jika hanya butuh nilainya. Gunakan **Cara 2** jika butuh posisi/urutan elemen.

### Pola Dasar Tetap Berlaku!
Pola **akumulator, pencacah, penyaringan, dan nilai ekstrem** dari modul sebelumnya tetap berlaku. Bedanya, data tidak lagi dibaca satu per satu dari `input()`, tetapi sudah tersimpan di list dan bisa ditelusuri berulang kali.

---

## 5. Pencarian Linier Berpenanda

**Pencarian linier** memeriksa elemen satu per satu dari depan sampai data ditemukan atau list habis.

### Pola dengan Penanda:
Variabel `posisi` berperan sebagai **penanda**: bernilai `-1` selama data belum ditemukan, dan perulangan berhenti begitu penanda berubah.

```python
def cari(data, target):
    posisi = -1
    i = 0
    while i < len(data) and posisi == -1:
        if data[i] == target:
            posisi = i
        i = i + 1
    return posisi

nim = [1031, 1045, 1052, 1067, 1088]
print(cari(nim, 1052))  # Output: 2
print(cari(nim, 1099))  # Output: -1
```

> 💡 **Catatan:** Pada list yang sudah terurut, tersedia cara yang lebih cepat yaitu **pencarian biner**. Tapi pencarian biner tidak berlaku pada list yang belum terurut.

---

## 6. Tuple: List yang Tak Bisa Diubah

**Tuple** mirip list, tetapi ditulis dengan tanda kurung biasa `()` dan bersifat **immutable**: isinya **tidak dapat diubah** setelah dibuat.

### Kapan Pakai Tuple?
- Data yang tetap, seperti koordinat atau nama hari
- Mengembalikan lebih dari satu nilai dari sebuah fungsi

### Contoh:
```python
titik = (3, 4)
x, y = titik          # Unpacking: mengambil isi tuple
print("x=", x, "y=", y)
print(titik[0], len(titik))

# ❌ SALAH: titik[0] = 5  → TypeError!
```

### Perbandingan List vs Tuple:
| Aspek | List | Tuple |
| :--- | :--- | :--- |
| Penulisan | `[1, 2, 3]` | `(1, 2, 3)` |
| Dapat diubah | ✅ Ya (mutable) | ❌ Tidak (immutable) |
| Indexing & slicing | ✅ Ya | ✅ Ya |
| Contoh penggunaan | Daftar nilai, keranjang belanja | Koordinat, nama hari, nilai kembalian ganda |

---

## 7. 💡 Tips & Common Errors dari Asprak

1. **❌ `IndexError: list index out of range`**
   - **Penyebab:** Mengakses indeks di luar batas list.
   - **Solusi:** Ingat, indeks terakhir adalah `len(list) - 1`. Untuk list berisi 5 elemen, indeks valid adalah 0-4.

2. **❌ Bingung `append` vs `insert`**
   - **Penyebab:** Menggunakan `insert` tanpa indeks atau `append` dengan indeks.
   - **Solusi:** 
     - `append(x)` → tambah di **akhir**
     - `insert(i, x)` → sisipkan di indeks `i`

3. **❌ Lupa bahwa `remove` hanya menghapus elemen pertama**
   - **Penyebab:** Mengira `remove` menghapus semua kemunculan nilai.
   - **Solusi:** `remove(x)` hanya menghapus **kemunculan pertama**. Jika butuh menghapus semua, gunakan perulangan.

4. **❌ Mengubah List Saat Ditelusuri**
   - **Penyebab:** Menambah/menghapus elemen list di dalam `for` yang menelusurinya.
   - **Solusi:** Buat list baru atau telusuri dengan indeks mundur jika harus mengubah.

5. **❌ Nilai Awal Nilai Ekstrem = 0**
   - **Penyebab:** Memulai `tertinggi = 0` padahal data bisa negatif.
   - **Solusi:** Gunakan elemen pertama sebagai nilai awal: `tertinggi = data[0]`.

6. **✅ Best Practice: List Sejajar**
   - Saat menyimpan data terkait (misal nama dan nilai), gunakan **dua list dengan indeks yang sama**.
   - `nama[i]` selalu berkaitan dengan `nilai[i]`.

7. **✅ Best Practice: Tuple untuk Kembalian Ganda**
   - Gunakan tuple ketika fungsi perlu mengembalikan lebih dari satu nilai.
   - Pemanggil bisa melakukan **unpacking**: `a, b = fungsi()`.

---

*Jika ada kendala, jangan ragu untuk bertanya saat sesi praktikum berlangsung. Dan ingat — list adalah fondasi dari struktur data yang lebih kompleks seperti dictionary dan object!* 💪
