"""forest package utils"""

from src.shared import io
from .serializers import CsvSerializer, PickleSerializer
from .models import Forest, TreesInfo


def input_trees() -> TreesInfo:
    """input trees from user"""
    name = input("Tree name: ")
    count = io.int_input("Count: ")
    health_count = io.int_input("Health count: ")
    return TreesInfo(name, count, health_count)


def write(forest: Forest) -> None:
    """write command"""
    serializer_str = input("Format (csv, pickle): ").strip()
    filename = input("Filename: ").strip()
    serializer = None
    match serializer_str:
        case CsvSerializer.name:
            serializer = CsvSerializer()
        case PickleSerializer.name:
            serializer = PickleSerializer()
        case _:
            print("Wrong format!")
            return
    serializer.write(filename, forest.trees)


def read() -> Forest:
    """read command"""
    filename = input("Filename: ").strip()
    serializer = None
    match filename.rsplit(".", maxsplit=1)[-1]:
        case CsvSerializer.name:
            serializer = CsvSerializer()
        case PickleSerializer.name:
            serializer = PickleSerializer()
        case _:
            return None
    forest = Forest()
    forest.trees = serializer.read(filename, TreesInfo)
    return forest


def info(forest: Forest) -> None:
    """print forest info"""
    print(f"    Count: {forest.get_trees_count()}")
    print(f"    Health count: {forest.get_trees_health_count()}")
    print(f"    Sick percent: {forest.get_sick_percent():.2f}")
    print("    Trees count: ")
    for k, v in forest.get_trees_percents().items():
        print(f"      {k}: {v:.2f}")
