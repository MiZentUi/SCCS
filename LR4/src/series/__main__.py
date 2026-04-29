"""series task package"""

from shared.io import float_input
from .models import Calculator


def main():
    """main hosts module terminal"""
    calculator = Calculator()

    while True:
        cmd = input("$ ").strip()
        match cmd:
            case "calc":
                x_min = float_input("Min x: ")
                if x_min <= 1:
                    print("Value should be greater than 1!")
                    continue
                x_max = float_input("Min y: ")
                step = float_input("Step: ")
                eps = float_input("Epsilon: ")
                calculator.calculate(x_min, x_max, step, eps)
                print(calculator.report)
            case "info":
                if calculator.report is not None:
                    print(calculator.report)
            case "plot":
                if calculator.report is not None:
                    calculator.report.plot()
            case "help":
                commands = ["calc", "info", "plot", "help", "exit"]
                for c in commands:
                    print(f"    {c}")
            case "exit":
                return
            case _:
                print("Command not found!")


if __name__ == "__main__":
    main()
