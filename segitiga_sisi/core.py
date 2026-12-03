"""Perhitungan luas dan keliling segitiga sama sisi."""
import math


def luas(sisi: float) -> float:
    return (math.sqrt(3) / 4) * sisi ** 2


def keliling(sisi: float) -> float:
    return 3 * sisi
