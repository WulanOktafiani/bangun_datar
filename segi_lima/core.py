"""Perhitungan luas dan keliling segi lima."""
import math


def luas(sisi: float) -> float:
    return 0.25 * math.sqrt(5 * (5 + 2 * math.sqrt(5))) * sisi ** 2


def keliling(sisi: float) -> float:
    return 5 * sisi