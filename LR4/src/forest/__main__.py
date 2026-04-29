"""forest package"""

from .utils import Forest, input_trees, write, read, info


def main() -> None:
    """main hosts module terminal"""
    forest = Forest()

    while True:
        cmd = input("$ ").strip()
        match cmd:
            case "trees":
                for t in forest.trees:
                    print(f"    {t}")
            case "add":
                forest.add_trees(input_trees())
            case "sort":
                forest.sort()
            case "info":
                info(forest)
            case "clear":
                forest = Forest()
            case "write":
                write(forest)
            case "read":
                current_forest = read()
                if current_forest is None:
                    print("Something wrong!")
                else:
                    forest = current_forest
            case "help":
                commands = ["trees", "add", "sort", "info", "clear",
                            "write", "read", "help", "exit"]
                for c in commands:
                    print(f"    {c}")
            case "exit":
                return
            case _:
                print("Command not found!")


if __name__ == "__main__":
    main()
