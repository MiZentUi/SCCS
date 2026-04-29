"""regex task package"""

from .models import PlanetsDfProcessor
import pandas as pd


def main():
    """main hosts module terminal"""
    df = None

    while True:
        cmd = input("$ ").strip()
        match cmd:
            case "read":
                df = pd.read_csv(input("Dataset csv path: "))
            case "info":
                if df is None:
                    print("Dataframe is None!")
                    continue
                print(PlanetsDfProcessor.filter_by_mass(df))
                print(f"Max/min period: {PlanetsDfProcessor.period_ratio(df)}")
            case "help":
                commands = ["read", "info", "help", "exit"]
                for c in commands:
                    print(f"    {c}")
            case "exit":
                return
            case _:
                print("Command not found!")


if __name__ == "__main__":
    main()
