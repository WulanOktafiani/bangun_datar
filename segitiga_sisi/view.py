import os

import segitiga_sisi.core as core


def tampilkan_submenu() -> None:
    while True:
        print("Segitiga Sama Sisi")
        print("------------------")
        print("1. Hitung Luas")
        print("2. Hitung Keliling")
        print("0. Kembali")

        pilihan: int = int(input("Masukkan opsi: "))

        match pilihan:
            case 1:
                sisi: float = float(input("Masukkan panjang sisi: "))
                print(f"Luas segitiga sama sisi: {core.luas(sisi)}")
            case 2:
                sisi: float = float(input("Masukkan panjang sisi: "))
                print(f"Keliling segitiga sama sisi: {core.keliling(sisi)}")
            case 0:
                os.system("cls" if os.name == "nt" else "clear")
                break
            case _:
                print("Pilihan tidak valid")
