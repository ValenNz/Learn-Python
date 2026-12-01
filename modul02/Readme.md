# 🐍 Modul Praktikum 2: Percabangan Bertingkat dan Perulangan Dasar


<div align="center">

###  ** Pengigat Hari Ini **

> *"Hidup adalah perulangan: setiap hari kamu mengulang langkah yang sama,*  
> *hanya dengan nilai yang berbeda.*  
> *Kuasai `for` untuk rutinitas, `while` untuk ketekunan,*  
> *dan tahu kapan harus `break` dari kebiasaan buruk."*

</div>

---

## 📑 Daftar Isi
1. [Percabangan Bertingkat (Nested If)](#1-percabangan-bertingkat-nested-if)
2. [Dasar-Dasar Perulangan (Looping)](#2-dasar-dasar-perulangan-looping)
3. [Kontrol Perulangan: break & continue](#3-kontrol-perulangan-break--continue)
4. [Panduan Latihan Praktikum](#4-panduan-latihan-praktikum)
5. [Studi Kasus: Rekap Nilai Kuis Kelas](#5-studi-kasus-rekap-nilai-kuis-kelas)
6. [💡 Tips & Common Errors dari Asprak](#6-tips--common-errors-dari-asprak)

---

## 1. Percabangan Bertingkat (Nested If)
Percabangan bertingkat adalah struktur `if` yang berada **di dalam** blok `if`, `elif`, atau `else` lainnya. Kondisi di dalam (kondisi dalam) **hanya akan diperiksa** jika kondisi di luar (kondisi luar) sudah terpenuhi (`True`).

### Perbedaan `elif` (Sejajar) vs `if` Bertingkat (Berlapis)
| Aspek | `elif` (Sejajar) | `if` Bertingkat (Berlapis) |
| :--- | :--- | :--- |
| **Bentuk Keputusan** | Satu pilihan dari banyak kondisi yang saling lepas. | Keputusan tahap kedua **bergantung** pada hasil tahap pertama. |
| **Letak Kode** | Indentasi sama dengan `if` pertama. | Indentasi lebih dalam (masuk ke dalam blok `if` luar). |
| **Contoh Kasus** | Menentukan Grade (A, B, C, D). | Cek umur dulu (>=17?), *baru* cek punya kartu pelajar atau tidak. |

> ⚠️ **Penting:** Usahakan kedalaman percabangan tidak lebih dari 2 atau 3 tingkat agar kode tetap mudah dibaca (*readable*).

---

## 2. Dasar-Dasar Perulangan (Looping)
Perulangan digunakan untuk menjalankan blok kode secara berulang. Tanpa perulangan, mencetak angka 1 sampai 100 membutuhkan 100 baris `print()`. Dengan perulangan, hanya butuh 2-3 baris.

Python memiliki dua jenis perulangan utama:

### A. Perulangan `for` (Jumlah diketahui)
Digunakan ketika jumlah pengulangan sudah pasti. Biasanya dipasangkan dengan fungsi `range()`.
```python
# Sintaks: for variabel in range(awal, akhir, langkah):
for i in range(1, 6):
    print(i)  # Output: 1, 2, 3, 4, 5 (Angka 6 TIDAK ikut)
```
**Variasi `range()`:**
- `range(5)` → `0, 1, 2, 3, 4` (Mulai dari 0, berhenti sebelum 5)
- `range(1, 6)` → `1, 2, 3, 4, 5` (Mulai dari 1, berhenti sebelum 6)
- `range(2, 11, 2)` → `2, 4, 6, 8, 10` (Langkah naik 2)
- `range(5, 0, -1)` → `5, 4, 3, 2, 1` (Langkah mundur 1)

### B. Perulangan `while` (Jumlah belum diketahui)
Digunakan ketika pengulangan bergantung pada suatu **kondisi**. Blok kode akan terus dijalankan selama kondisi bernilai `True`.
```python
angka = 1
while angka <= 5:
    print(angka)
    angka += 1  # WAJIB ada perubahan variabel agar kondisi suatu saat menjadi False!
```

### Perbandingan `for` vs `while`
| Aspek | `for` | `while` |
| :--- | :--- | :--- |
| **Dipakai saat** | Jumlah pengulangan **diketahui** | Jumlah pengulangan **belum diketahui** |
| **Pengendali** | Urutan angka (`range`) | Kondisi `True` / `False` |
| **Risiko** | Kecil | *Infinite loop* (perulangan tak terbatas) jika kondisi tidak pernah berubah |
| **Contoh Kasus** | Mencetak tabel perkalian, iterasi daftar | Meminta input ulang sampai pengguna memasukkan data yang valid |

---

## 3. Kontrol Perulangan: break & continue
Dua perintah khusus ini mengubah alur perulangan dari dalam blok:
- 🔴 **`break`**: Menghentikan perulangan **seketika**. Program langsung loncat ke baris setelah blok perulangan.
- 🟡 **`continue`**: Melewati sisa kode pada pengulangan **saat ini**, lalu langsung lanjut ke pengulangan berikutnya.

---

## 6. 💡 Tips & Common Errors dari Asprak

1. **`IndentationError` pada Nested If/Loop**
   - **Penyebab:** Lupa menambahkan spasi (indentasi) saat masuk ke blok `if` dalam atau blok perulangan.
   - **Solusi:** Pastikan setiap tingkat kedalaman kode memiliki tambahan 4 spasi (atau 1 Tab) yang konsisten.
2. **Infinite Loop (Program Macet/Tidak Berhenti)**
   - **Penyebab:** Pada perulangan `while`, variabel yang dicek di kondisi tidak pernah diubah nilainya di dalam blok perulangan.
   - **Solusi:** Selalu pastikan ada baris kode yang memperbarui variabel (misal: `angka = int(input(...))` atau `counter += 1`). Jika macet, tekan `Ctrl + C` di terminal untuk menghentikannya paksa.
3. **Off-by-One Error pada `range()`**
   - **Penyebab:** Mengira `range(1, 5)` akan mencetak sampai angka 5.
   - **Solusi:** Ingat aturan emas `range(awal, akhir)`: **Angka akhir TIDAK ikut dihitung**. Gunakan `range(1, 6)` untuk mencetak 1 sampai 5.
4. **Salah Paham `break` vs `continue`**
   - **Ingat:** `break` = "Keluar dari gedung (selesai total)". `continue` = "Lewati ruangan ini, lanjut ke ruangan sebelah".
5. **Inisialisasi Variabel Statistik**
   - Saat mencari nilai terendah, jangan inisialisasi `terendah = 0`. Karena tidak ada nilai yang lebih kecil dari 0, program akan gagal menemukan terendah. Gunakan `terendah = 100` atau `float('inf')` (tak hingga).

---

**Selamat berlatih! Logika perulangan dan percabangan adalah jantung dari pemrograman. Semakin sering Anda mengetik dan mencoba kasus yang gagal, semakin kuat pemahaman Anda.** 💪  
*Jangan ragu bertanya kepada Asprak jika ada kode yang perilakunya tidak sesuai ekspektasi!*
```
