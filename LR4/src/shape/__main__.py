"""regex task package"""

from .utils import input_rhombus, plot


def main():
    """main hosts module terminal"""
    rhombus = None

    while True:
        cmd = input("$ ").strip()
        match cmd:
            case "shape":
                rhombus = input_rhombus()
                if rhombus is None:
                    continue
                print(
                    f"Rhombus:\n{rhombus:name side_size angle color area}", end="")
            case "info":
                if rhombus is None:
                    print("Shape is none!")
                    continue
                print(f"{rhombus: name side_size angle color area}", end="")
            case "plot":
                if rhombus is not None:
                    plot(rhombus)
            case "help":
                commands = ["shape", "info", "plot", "help", "exit"]
                for c in commands:
                    print(f"    {c}")
            case "exit":
                return
            case _:
                print("Command not found!")


if __name__ == "__main__":
    main()
