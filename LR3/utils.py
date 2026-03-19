"""Utils for calculations"""

import math
from functools import wraps


def f(x: float, eps: float = 0.001) -> tuple[float, int]:
    """Calculates ln((x + 1) / (x - 1)) via serias expansion

    Args:
        x (float): Function argument
        eps (float, optional): Precision. Defaults to 0.001.


        tuple[float, int]: Result and num of executed iterations
    """
    def member(n):
        return math.pow((2 * n + 1) * math.pow(x, 2 * n + 1), -1)

    max_i = 500
    res = 0
    for i in range(max_i):
        if math.fabs(member(i) - member(i - 1)) < eps:
            return 2 * res, i
        res += member(i)

    return 2 * res, max_i


def valid_input(message: str = "Wrong input value!"):
    """Validate input decorator

    Args:
        message (str, optional): _description_. Defaults to "Wrong input value!".
    """
    def validate(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            try:
                return func(*args, **kwargs)
            except ValueError:
                print(message)
                return wrapper(*args, **kwargs)
        return wrapper
    return validate


@valid_input("Value should be integer!")
def int_input(message: str = "") -> int:
    """Gets integer input"""
    return int(input(message))


@valid_input("Value should be float!")
def float_input(message: str = "") -> float:
    """Gets float input"""
    return float(input(message))


def ints_input(message: str = "", seq: list[int] = None, break_value: int = 0) -> list:
    """Input integers list via loop"""
    if seq is None:
        seq = []
    counter = 0
    print(message)
    while True:
        n = int_input(f"{counter + 1}: ")
        seq.append(n)
        counter += 1
        if n == break_value:
            break
    return seq


def ints_gen_input(message: str = "", seq: list[int] = None) -> list[int]:
    """Input integers list via generator"""
    if seq is None:
        seq = []
    try:
        return seq + [int(i) for i in input(message).split()]
    except ValueError:
        print("Values must be integer nums!")
        return ints_gen_input(message, seq)
