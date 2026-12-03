import os

import segi_enam.core as core


def tampilkan_submenu() -> None:
    while True:
        print("Segi Enam")
        print("---------")
        print("1. Hitung Luas")
        print("2. Hitung Keliling")
        print("0. Kembali")

        pilihan: int = int(input("Masukkan opsi: "))

        match pilihan:
            case 1:
                sisi: float = float(input("Masukkan panjang sisi: "))
                print(f"Luas segi enam: {core.luas(sisi)}")
            case 2:
                sisi: float = float(input("Masukkan panjang sisi: "))
                print(f"Keliling segi enam: {core.keliling(sisi)}")
            case 0:
                os.system("cls" if os.name == "nt" else "clear")
                break
            case _:
                print("Pilihan tidak valid")