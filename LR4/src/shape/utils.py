"""utils"""

import math
import matplotlib.pyplot as plt
from shared.io import float_input
from .models import Shape, Rhombus


def input_rhombus() -> Rhombus | None:
    """rhombus input from user"""
    name = input("Name: ")
    side_size = float_input("Side size: ")
    if side_size <= 0:
        print("Value should be positive!")
        return None
    angle = float_input("Angle (degrees): ")
    color = input("Color: ")
    rhombus = Rhombus(side_size, math.radians(angle), color)
    rhombus.name = name
    return rhombus


def plot(shape: Shape) -> None:
    """plot shape"""
    plt.title(shape.name)
    plt.axis('equal')
    plt.fill(*[list(row)
             for row in zip(*shape.points())], color=shape.color.color)
    plt.savefig("shape.png")
    plt.show()
