# Studi Kasus: Penyederhanaan Rangkaian Alarm Keamanan dengan Aljabar Boolean

## 1. Latar Belakang

Sebuah ruang server kecil membutuhkan alarm yang berbunyi ketika ada ancaman,
tetapi hanya saat sistem keamanan dalam mode aktif. Perancang awal membuat
rangkaian logika yang rumit sehingga memakai banyak gerbang logika. Semakin
banyak gerbang, semakin mahal biaya komponennya, semakin besar konsumsi
dayanya, dan semakin sulit rangkaian itu diperiksa jika terjadi kerusakan.
Aljabar Boolean dapat dipakai untuk menyederhanakan rangkaian tanpa mengubah
perilakunya.

## 2. Tujuan

1. Memodelkan sistem alarm ke dalam ekspresi Boolean.
2. Menyederhanakan ekspresi dengan hukum-hukum aljabar Boolean.
3. Membuktikan bahwa ekspresi sebelum dan sesudah penyederhanaan setara
   (tabel kebenaran).
4. Mengimplementasikan dan memverifikasi hasilnya dengan program Python.

## 3. Rumusan Masalah

1. Bagaimana memodelkan kondisi alarm menjadi ekspresi Boolean?
2. Bagaimana bentuk paling sederhana dari ekspresi tersebut?
3. Berapa gerbang logika yang dapat dihemat setelah penyederhanaan?
4. Bagaimana membuktikan bahwa kedua ekspresi menghasilkan keluaran yang sama?

## 4. Metode

### Langkah 1: Definisi variabel

| Variabel | Arti         | 1          | 0         |
| -------- | ------------ | ---------- | --------- |
| A        | Sensor pintu | Terbuka    | Tertutup  |
| B        | Sensor gerak | Terdeteksi | Tidak ada |
| C        | Mode sistem  | Aktif      | Nonaktif  |
| F        | Alarm        | Berbunyi   | Diam      |

### Langkah 2: Ekspresi awal

`F = A·C + B·C + A·B·C`

### Langkah 3: Penyederhanaan dengan hukum Boolean

| Langkah | Ekspresi            | Hukum                                               |
| ------- | ------------------- | --------------------------------------------------- |
| 1       | `A·C + B·C + A·B·C` | Ekspresi awal                                       |
| 2       | `C·(A + B + A·B)`   | Distributif (faktorkan C)                           |
| 3       | `C·(A + B)`         | Absorpsi: A + A·B = A, sehingga A + B + A·B = A + B |

Hasil: **F = C·(A + B)**. Artinya, alarm berbunyi jika sistem aktif DAN
(pintu terbuka ATAU ada gerakan).

### Langkah 4: Verifikasi

Kedua ekspresi dibandingkan dengan tabel kebenaran dan program Python
(`boolean_alarm.py`).

## 5. Hasil dan Pembahasan

### a. Tabel kebenaran

| A   | B   | C   | F awal | F sederhana |
| --- | --- | --- | ------ | ----------- |
| 0   | 0   | 0   | 0      | 0           |
| 0   | 0   | 1   | 0      | 0           |
| 0   | 1   | 0   | 0      | 0           |
| 0   | 1   | 1   | 1      | 1           |
| 1   | 0   | 0   | 0      | 0           |
| 1   | 0   | 1   | 1      | 1           |
| 1   | 1   | 0   | 0      | 0           |
| 1   | 1   | 1   | 1      | 1           |

Kolom keluaran kedua ekspresi identik di 8 baris, sehingga keduanya ekuivalen.

### b. Perbandingan rangkaian

```
SEBELUM (4 gerbang)                SESUDAH (2 gerbang)

A --+-[AND]--+                     A --+
C --+        |                          [OR]--+
B --+-[AND]--+-[OR]-- F            B --+      [AND]-- F
C --+        |                     C ---------+
A --+        |
B --+-[AND3]-+
C --+
```

Gambar rangkaian yang lebih jelas ada di `poster_aljabar_boolean.png`.

### c. Pembahasan

- Jumlah gerbang berkurang dari 4 menjadi 2, yaitu penghematan 50%.
- Perilaku sistem tidak berubah, terbukti dari tabel kebenaran.
- Hasilnya lebih mudah dibaca: alarm berbunyi bila sistem aktif dan ada
  ancaman.

## 6. Kode QR

Kode QR di poster mengarah ke repositori ini, supaya pembaca bisa membuka kode
program dan materi lengkapnya tanpa mengetik alamat panjang.

## 7. Coding

Kode lengkap ada di [`boolean_alarm.py`](boolean_alarm.py). Inti pembuktiannya:

```python
def f_awal(a, b, c):
    return (a and c) or (b and c) or (a and b and c)

def f_sederhana(a, b, c):
    return c and (a or b)
```

Program menjalankan kedua fungsi untuk semua 8 kombinasi masukan dan
membandingkan hasilnya. Jika ada satu baris yang berbeda, program mencetak
`TIDAK`. Dengan fungsi yang benar, hasilnya selalu `YA`.

## 8. Kesimpulan

1. Sistem alarm berhasil dimodelkan dengan tiga variabel masukan (A, B, C) dan
   satu keluaran (F).
2. Ekspresi `F = A·C + B·C + A·B·C` disederhanakan menjadi **`F = C·(A + B)`**
   dengan hukum distributif dan absorpsi.
3. Penyederhanaan mengurangi jumlah gerbang dari 4 menjadi 2 tanpa mengubah
   fungsi sistem.
4. Kesetaraan terbukti lewat tabel kebenaran dan program Python.

Aljabar Boolean terbukti efektif untuk merancang rangkaian digital yang lebih
hemat, murah, dan mudah dirawat.
