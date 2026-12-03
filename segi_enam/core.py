"""Perhitungan luas dan keliling segi enam."""
import math


def luas(sisi: float) -> float:
    return (3 * math.sqrt(3) / 2) * sisi ** 2


def keliling(sisi: float) -> float:
    return 6 * sisi