"""
Studi Kasus Aljabar Boolean: Penyederhanaan Rangkaian Alarm Keamanan

Variabel:
    A = sensor pintu   (1 = terbuka)
    B = sensor gerak   (1 = terdeteksi)
    C = mode sistem    (1 = aktif)
    F = alarm          (1 = berbunyi)

Ekspresi awal      : F = A.C + B.C + A.B.C
Setelah disederhanakan : F = C.(A + B)
    (faktorkan C dengan hukum distributif, lalu A + A.B = A dengan hukum absorpsi)

Program ini mencetak tabel kebenaran, memeriksa apakah kedua ekspresi
menghasilkan keluaran yang sama.
"""

from itertools import product

TAUTAN_REPO = "https://github.com/dafidwiandivasnbp-stack/Studi-Kasus-Penyederhanaan-Rangkaian-Alarm-Aljabar-Boolean"


def f_awal(a, b, c):
    return (a and c) or (b and c) or (a and b and c)

def f_sederhana(a, b, c):
    return c and (a or b)

def periksa_ekuivalen(fungsi_1, fungsi_2):
    print("A B C | Awal | Sederhana")
    print("------+------+----------")
    sama = True
    for a, b, c in product([0, 1], repeat=3):
        x = int(fungsi_1(a, b, c))
        y = int(fungsi_2(a, b, c))
        print(a, b, c, "|", " ", x, "  |", "   ", y)
        if x != y:
            sama = False
    return sama


if __name__ == "__main__":
    hasil = periksa_ekuivalen(f_awal, f_sederhana)
    print()
    print("Kedua ekspresi ekuivalen?", "YA" if hasil else "TIDAK")
    print("Jumlah gerbang: 4 (awal) -> 2 (sederhana), hemat 50%")