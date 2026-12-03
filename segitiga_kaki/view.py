import os

import segitiga_kaki.core as core


def tampilkan_submenu() -> None:
    while True:
        print("Segitiga Sama Kaki")
        print("------------------")
        print("1. Hitung Luas")
        print("2. Hitung Keliling")
        print("0. Kembali")

        pilihan: int = int(input("Masukkan opsi: "))

        match pilihan:
            case 1:
                alas: float = float(input("Masukkan panjang alas: "))
                tinggi: float = float(input("Masukkan tinggi: "))
                print(f"Luas segitiga sama kaki: {core.luas(alas, tinggi)}")
            case 2:
                alas: float = float(input("Masukkan panjang alas: "))
                kaki: float = float(input("Masukkan panjang kaki: "))
                print(f"Keliling segitiga sama kaki: {core.keliling(alas, kaki)}")
            case 0:
                os.system("cls" if os.name == "nt" else "clear")
                break
            case _:
                print("Pilihan tidak valid")