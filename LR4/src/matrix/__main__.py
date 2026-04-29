"""regex task package"""

from src.shared import io
from .models import Matrix


def main():
    """main hosts module terminal"""
    matrix = None

    while True:
        cmd = input("$ ").strip()
        match cmd:
            case "matrix":
                matrix = Matrix(io.int_input("N: "), io.int_input("M: "))
                print(matrix)
            case "calc":
                if matrix is None:
                    print("Matrix is None!")
                    continue
                print(matrix.calc(io.float_input("Value: ")))
            case "regen":
                if matrix is None:
                    print("Matrix is None!")
                    continue
                matrix.regenerate()
                print(matrix)
            case "help":
                commands = ["matrix", "calc", "regen", "help", "exit"]
                for c in commands:
                    print(f"    {c}")
            case "exit":
                return
            case _:
                print("Command not found!")


if __name__ == "__main__":
    main()
