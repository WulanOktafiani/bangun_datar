import os

import jajar_genjang.core as core


def tampilkan_submenu() -> None:
    while True:
        print("Jajar Genjang")
        print("-------------")
        print("1. Hitung Luas")
        print("2. Hitung Keliling")
        print("0. Kembali")

        pilihan: int = int(input("Masukkan opsi: "))

        match pilihan:
            case 1:
                alas: float = float(input("Masukkan panjang alas: "))
                tinggi: float = float(input("Masukkan tinggi: "))
                print(f"Luas jajar genjang: {core.luas(alas, tinggi)}")
            case 2:
                alas: float = float(input("Masukkan panjang alas: "))
                sisi_miring: float = float(input("Masukkan panjang sisi miring: "))
                print(f"Keliling jajar genjang: {core.keliling(alas, sisi_miring)}")
            case 0:
                os.system("cls" if os.name == "nt" else "clear")
                break
            case _:
                print("Pilihan tidak valid")
