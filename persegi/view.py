import os

import persegi.core as core


def tampilkan_submenu() -> None:
    while True:
        print("Persegi")
        print("-------")
        print("1. Hitung Luas")
        print("2. Hitung Keliling")
        print("0. Kembali")

        pilihan: int = int(input("Masukkan opsi: "))

        match pilihan:
            case 1:
                sisi: float = float(input("Masukkan panjang sisi: "))
                print(f"Luas persegi: {core.luas(sisi)}")
            case 2:
                sisi: float = float(input("Masukkan panjang sisi: "))
                print(f"Keliling persegi: {core.keliling(sisi)}")
            case 0:
                os.system("cls" if os.name == "nt" else "clear")
                break
            case _:
                print("Pilihan tidak valid")