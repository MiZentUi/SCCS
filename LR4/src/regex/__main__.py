"""regex task package"""

from .models import Analizer
from .utils import read, write


def main():
    """main hosts module terminal"""
    analizer = Analizer()

    while True:
        cmd = input("$ ").strip()
        match cmd:
            case "read":
                analizer.text = read()
            case "analize":
                analizer.analize()
                print(analizer.report)
            case "info":
                print(f"Text: \n{analizer.text}")
                if analizer.report is not None:
                    print(analizer.report)
            case "clear":
                analizer.text = ""
            case "write":
                write(analizer.report)
            case "help":
                commands = ["read", "analize", "info", "clear",
                            "write", "help", "exit"]
                for c in commands:
                    print(f"    {c}")
            case "exit":
                return
            case _:
                print("Command not found!")


if __name__ == "__main__":
    main()
