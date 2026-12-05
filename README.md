# Penyederhanaan Rangkaian Alarm Keamanan dengan Aljabar Boolean

Studi kasus mata kuliah Matematika Diskrit. Rangkaian alarm ruang server dimodelkan
dengan ekspresi Boolean, disederhanakan dengan hukum aljabar Boolean, lalu
dibuktikan ekuivalen lewat tabel kebenaran dan program Python.

![Poster studi kasus](https://github.com/dafidwiandivasnbp-stack/Studi-Kasus-Penyederhanaan-Rangkaian-Alarm-Aljabar-Boolean/blob/main/POSTER_PROJECT_MATEMATIKA_DISKRIT_DAFI_DWI_ANDIVA_F1E126037.png)

## Ringkasan

| Variabel | Arti         | 1          | 0         |
| -------- | ------------ | ---------- | --------- |
| A        | Sensor pintu | Terbuka    | Tertutup  |
| B        | Sensor gerak | Terdeteksi | Tidak ada |
| C        | Mode sistem  | Aktif      | Nonaktif  |
| F        | Alarm        | Berbunyi   | Diam      |

- Ekspresi awal: `F = A · C + B · C + A · B · C` (4 gerbang)
- Setelah disederhanakan: `F = C · (A + B)` (2 gerbang)
- Penghematan: 50% jumlah gerbang, tanpa mengubah perilaku sistem

## Isi Repositori

| File                                                              | Keterangan                                               |
| ----------------------------------------------------------------- | -------------------------------------------------------- |
| `boolean_alarm.py`                                                | Program Python: tabel kebenaran, pemeriksaan ekuivalensi |
| `LAPORAN.md`                                                      | Laporan lengkap: latar belakang sampai kesimpulan        |
| `POSTER_PROJECT_MATEMATIKA_DISKRIT_DAFI_DWI_ANDIVA_F1E126037.png` | Poster studi kasus                                       |
| `README.md`                                                       | Penjelasan repositori ini                                |

## Cara Menjalankan

1. Unduh Python hingga siap pakai (https://www.python.org).
2. Unduh boolean_alarm.py.
3. Buka di software kode editor, lalu Run program:

## Contoh Keluaran

```
A B C | Awal | Sederhana
------+------+----------
0 0 0 |   0   |     0
0 0 1 |   0   |     0
0 1 0 |   0   |     0
0 1 1 |   1   |     1
1 0 0 |   0   |     0
1 0 1 |   1   |     1
1 1 0 |   0   |     0
1 1 1 |   1   |     1

Kedua ekspresi ekuivalen? YA
Jumlah gerbang: 4 (awal) -> 2 (sederhana), hemat 50%
```
