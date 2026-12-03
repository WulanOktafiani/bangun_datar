"""Perhitungan luas dan keliling jajar genjang."""


def luas(alas: float, tinggi: float) -> float:
    return alas * tinggi


def keliling(alas: float, sisi_miring: float) -> float:
    return 2 * (alas + sisi_miring)
