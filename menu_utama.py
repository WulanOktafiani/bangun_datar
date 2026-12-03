import os

import belah_ketupat.view
import jajar_genjang.view
import lingkaran.view
import persegi.view
import persegi_panjang.view
import segi_enam.view
import segi_lima.view
import segitiga_kaki.view
import segitiga_siku.view
import segitiga_sisi.view
import trapesium.view


def tampilkan_menu() -> None:
    while True:
        print("Kalkulator Bangun Datar")
        print("-----------------------")
        print("1. Persegi")
        print("2. Jajar Genjang")
        print("3. Trapesium")
        print("4. Segitiga Sama Kaki")
        print("5. Segitiga Sama Sisi")
        print("6. Belah Ketupat")
        print("7. Segi Lima")
        print("8. Segi Enam")
        print("9. Persegi Panjang")
        print("10. Segitiga Siku-Siku")
        print("11. Lingkaran")
        print("0. Keluar")

        pilihan: int = int(input("Masukkan opsi: "))

        match pilihan:
            case 1:
                os.system("cls" if os.name == "nt" else "clear")
                persegi.view.tampilkan_submenu()
            case 2:
                os.system("cls" if os.name == "nt" else "clear")
                jajar_genjang.view.tampilkan_submenu()
            case 3:
                os.system("cls" if os.name == "nt" else "clear")
                trapesium.view.tampilkan_submenu()
            case 4:
                os.system("cls" if os.name == "nt" else "clear")
                segitiga_kaki.view.tampilkan_submenu()
            case 5:
                os.system("cls" if os.name == "nt" else "clear")
                segitiga_sisi.view.tampilkan_submenu()
            case 6:
                os.system("cls" if os.name == "nt" else "clear")
                belah_ketupat.view.tampilkan_submenu()
            case 7:
                os.system("cls" if os.name == "nt" else "clear")
                segi_lima.view.tampilkan_submenu()
            case 8:
                os.system("cls" if os.name == "nt" else "clear")
                segi_enam.view.tampilkan_submenu()
            case 9:
                os.system("cls" if os.name == "nt" else "clear")
                persegi_panjang.view.tampilkan_submenu()
            case 10:
                os.system("cls" if os.name == "nt" else "clear")
                segitiga_siku.view.tampilkan_submenu()
            case 11:
                os.system("cls" if os.name == "nt" else "clear")
                lingkaran.view.tampilkan_submenu()
            case 0:
                os.system("cls" if os.name == "nt" else "clear")
                print("Terima kasih")
                break
            case _:
                print("Pilihan tidak valid")
