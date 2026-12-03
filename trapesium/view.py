import os

import trapesium.core as core


def tampilkan_submenu() -> None:
    while True:
        print("Trapesium")
        print("---------")
        print("1. Hitung Luas")
        print("2. Hitung Keliling")
        print("0. Kembali")

        pilihan: int = int(input("Masukkan opsi: "))

        match pilihan:
            case 1:
                sisi_a: float = float(input("Masukkan sisi sejajar a: "))
                sisi_b: float = float(input("Masukkan sisi sejajar b: "))
                tinggi: float = float(input("Masukkan tinggi: "))
                print(f"Luas trapesium: {core.luas(sisi_a, sisi_b, tinggi)}")
            case 2:
                sisi_a: float = float(input("Masukkan sisi sejajar a: "))
                sisi_b: float = float(input("Masukkan sisi sejajar b: "))
                sisi_c: float = float(input("Masukkan sisi miring c: "))
                sisi_d: float = float(input("Masukkan sisi miring d: "))
                print(f"Keliling trapesium: {core.keliling(sisi_a, sisi_b, sisi_c, sisi_d)}")
            case 0:
                os.system("cls" if os.name == "nt" else "clear")
                break
            case _:
                print("Pilihan tidak valid")
