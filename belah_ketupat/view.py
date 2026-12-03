import os

import belah_ketupat.core as core


def tampilkan_submenu() -> None:
    while True:
        print("Belah Ketupat")
        print("-------------")
        print("1. Hitung Luas")
        print("2. Hitung Keliling")
        print("0. Kembali")

        pilihan: int = int(input("Masukkan opsi: "))

        match pilihan:
            case 1:
                d1: float = float(input("Masukkan diagonal 1: "))
                d2: float = float(input("Masukkan diagonal 2: "))
                print(f"Luas belah ketupat: {core.luas(d1, d2)}")
            case 2:
                sisi: float = float(input("Masukkan panjang sisi: "))
                print(f"Keliling belah ketupat: {core.keliling(sisi)}")
            case 0:
                os.system("cls" if os.name == "nt" else "clear")
                break
            case _:
                print("Pilihan tidak valid")
