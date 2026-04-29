"""models"""

from abc import ABC, abstractmethod
import math


class Color():
    """color"""

    def __init__(self, color: str):
        self._color = color

    @property
    def color(self) -> str:
        """color getter"""
        return self._color

    @color.setter
    def color(self, value: str):
        self._color = value

    def __str__(self):
        return self._color


class Shape(ABC):
    """shape blueprint"""
    @property
    @abstractmethod
    def name(self) -> str:
        """name getter"""

    @property
    @abstractmethod
    def color(self) -> Color:
        """color getter"""

    @abstractmethod
    def area(self) -> float:
        """area calculation"""

    @abstractmethod
    def points(self) -> list[list[float]]:
        """shape points for plotting"""


class Rhombus(Shape):
    """rhombus"""

    def __init__(self, side_size: float, angle: float, color: str):
        super().__init__()
        self._side_size = side_size
        self._angle = angle
        self._color = Color(color)

    @property
    def name(self):
        return self._name

    @property
    def color(self):
        return self._color

    @name.setter
    def name(self, value: str):
        self._name = value

    def area(self) -> float:
        return math.pow(self._side_size, 2) * math.sin(self._angle)

    def points(self) -> list[list[float]]:
        x_h = self._side_size * math.sin(self._angle / 2)
        y_h = self._side_size * math.cos(self._angle / 2)
        return [[0, y_h], [x_h, y_h * 2], [x_h * 2, y_h], [x_h, 0]]

    def __format__(self, format_spec: str):
        """return string with params info, format determines via names splited by space"""
        res = ""
        for param in format_spec.split():
            match param:
                case "name":
                    res += f"Name: {self._name}\n"
                case "side_size" | "side":
                    res += f"Side size: {self._side_size}\n"
                case "angle":
                    res += f"Angle: {math.degrees(self._angle):.5}\n"
                case "color":
                    res += f"Color: {self._color}\n"
                case "area":
                    res += f"Area: {self.area()}\n"
        return res
