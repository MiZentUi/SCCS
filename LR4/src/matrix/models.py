"""models"""

from dataclasses import dataclass
import numpy as np


@dataclass
class Report:
    """calculation report"""
    superior: np.ndarray
    np_median: float
    median: float

    def __str__(self) -> str:
        return f"Superior count: {len(self.superior)}\n" \
            f"Superior: {self.superior}\n" \
            f"Numpy median: {self.np_median}\n" \
            f"Default median: {self.median}"


class Matrix:
    """matrix"""

    def __init__(self, n: int, m: int):
        self._n = n
        self._m = m
        self.regenerate()

    def regenerate(self, seed: int | None = None) -> None:
        """regerate matrix"""
        self._matrix = np.random.default_rng(
            seed).random((self._n, self._m)) * 10

    @staticmethod
    def median(array: np.ndarray):
        """median func"""
        sorted_array = np.sort(array)
        n = len(sorted_array)
        if n % 2 == 1:
            return sorted_array[n // 2]
        return (sorted_array[n // 2 - 1] + sorted_array[n // 2]) / 2

    def calc(self, b: float) -> Report:
        """all matrix elements where absolute value greater than b"""
        superior = self._matrix[abs(self._matrix) > b]
        return Report(superior, np.median(superior), Matrix.median(superior))

    def __str__(self) -> str:
        return str(self._matrix)
