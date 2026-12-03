import os

from segitiga_siku.core import hitung_keliling_segitiga_sku, hitung_luas_segitiga_sku

def tampilkan_submenu() -> None:
    while True:
        print("Kalkulator Segitiga Siku-Siku")
        print("-----------------------------")
        print("1. Hitung Keliling")
        print("2. Hitung Luas")
        print("0. Keluar")

        pilihan: int = int( input("Masukkan opsi: ") )

        if pilihan == 0:
            os.system("cls" if os.name == "nt" else "clear")
            break
        else:
            alas: float = float( input("Masukkan nilai alas: ") )
            tinggi: float = float( input("Masukkan nilai tinggi: ") )

            match pilihan:
                case 1:
                    keliling = hitung_keliling_segitiga_sku(alas, tinggi)
                    print("Keliling segitiga siku-siku:", keliling)
                case 2:
                    luas = hitung_luas_segitiga_sku(alas, tinggi)
                    print("Luas segitiga siku-siku:", luas)
                case _:
                    print("Pilihan tidak sesuai. Silakan ulangi lagi.")