"""Module which contains tasks"""

import sys
import math
import utils


def task_1():
    """Calculating the value of a function using expansion of the function into a power series."""
    x = utils.float_input("Write x: ")
    eps = utils.float_input("Write eps: ")
    res, n = utils.f(x, eps)
    math_res = math.log((x + 1) / (x - 1))
    column_width = 15
    print(f"{'x':^{column_width}}|{'n':^{column_width}}|{'F(x)':^{column_width}}|"
          f"{'Math F(x)':^{column_width}}|{'eps':^{column_width}}")
    print(f"{x:^{column_width}}|{n:^{column_width}}|{res:^{column_width}.5}|"
          f"{math_res:^{column_width}.5}|{eps:^{column_width}}")


def task_2():
    """A loop that takes integers and calculates the arithmetic mean of even numbers."""
    nums = utils.ints_input("Write nums: ", break_value=1)
    sum_num = 0
    counter = 0
    for num in nums:
        sum_num += num
        counter += 1
    print(f"Average: {sum_num / counter}")


def task_3():
    """Count the number of words that begin with a lowercase letter."""
    s = input("Input string: ")
    counter = 0
    for i in s.split():
        if i[0].islower():
            counter += 1
    print(f"Words count with lowercase begin: {counter}")


def task_4():
    """Text analysis."""
    default_str = "So she was considering in her own mind, as well as she could, for the hot day " \
        "made her feel very sleepy and stupid, whether the pleasure of making a daisy-chain " \
        "would be worth the trouble of getting up and picking the daisies, when suddenly a " \
        "White Rabbit with pink eyes ran close by her."
    delimiters = [".", ",", ":", "--"]

    input_str = input("Input string (default by task desc): ").strip()
    if not input_str:
        input_str = default_str

    for d in delimiters:
        input_str = input_str.replace(d, " ")
    words = input_str.split()

    longest = max(words, key=len)
    print(f"Words count: {len(words)}")
    print(f"Longest word: {words.index(longest) + 1} - {longest}")
    print(f"Odd words: \"{' '.join(words[::2])}\"")


def task_5():
    """Find the sum of the negative elements of the list and the product of the elements """ \
        """located between the maximum and minimum elements."""
    input_list = utils.ints_gen_input("Input list items: ")
    print(f"List: {input_list}")
    min_v = min(input_list)
    max_v = max(input_list)
    print(f"Min value: {min_v}")
    print(f"Max value: {max_v}")
    min_i = input_list.index(min_v)
    max_i = input_list.index(max_v)
    neg_sum = 0
    product = 1
    for i in input_list[min_i:max_i]:
        if i < 0:
            neg_sum += i
        product *= i
    print(f"Negative sum in [{min_i + 1}, {max_i + 1}): {neg_sum}")
    print(f"Product in [{min_i + 1}, {max_i + 1}): {product}")


def exit_task():
    """Exit from program."""
    sys.exit(0)
