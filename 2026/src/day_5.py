# Path: 2026/src/day_5.py

"""
--- Day 5: Rhythmic Factory ---
You exit the mountain pass and turn the corner to arrive at some kind of large manufacturing facility. Although the facility produces a vast assortment of useful components, what you're here for today is multiple large tanks of magic smoke.

The Elves don't need any help loading the magic smoke onto the train, so you spend a few minutes exploring the interesting machines in the facility. In one room, a group of Elves is struggling to operate what appears to be a normal microwave.

As you approach, you discover that the Elves are just trying to figure out how to input the appropriate cook time for their lunch. Once you're close enough to read the button labels, you immediately realize the problem: this isn't actually a normal microwave at all. It's a fancy microwave.

Fancy microwaves are similar to normal microwaves. They have a screen which can display digits, and they have buttons that let you input the cook time. However, one important difference is that fancy microwaves have unusual buttons (for optimized product experience ergonomics, apparently).

The screen initially displays the value 0. The available buttons (your puzzle input) might be any of the following, where A and B are placeholders for numbers:

[A]: When pressed, appends A to the displayed value. (If the displayed value was 0, it is replaced with A instead.) So, if the screen currently shows 0, pushing [3] once would change the value to 3, and pushing it a second time would change the value to 33.
[*A]: When pressed, multiplies the displayed value by A. If the screen currently shows 0, pushing [*11] once would leave the value as 0; if the screen currently shows 123, pushing [*11] would change the value to 1353.
[/A]: When pressed, divides the displayed value by A, rounded down. If the screen currently shows 118, pushing [/7] would change the value to 16; pushing [/7] again would change the value to 2.
[A->B]: When pressed, replaces all instances of A in the displayed value with B. If the screen currently shows 101, pushing [1->8] would change the value to 808. If the screen currently shows 0, pushing [0->8] would change the value to 8.
[oct]: When pressed, replaces the displayed value with the digits of its octal representation. If the screen currently shows 123, pushing [oct] would change the value to 173; pushing [oct] a second time would change the value to 255.
[bksp]: When pressed, removes the rightmost digit of the displayed value. (If the displayed value only had one digit, the value becomes 0 instead.) If the screen currently shows 26, pushing [bksp] would change the value to 2; pushing [bksp] a second time would change the value to 0, and pushing [bksp] again would leave the value as 0.
Rather than call you every time they want to cook something in the microwave, the Elves would like to know every number that they can reach with at most three button presses (starting from the screen displaying 0).

For example, suppose the fancy microwave had these buttons:

[9] [*9] [/2] [1->9] [oct] [bksp]
Starting from 0, you could obtain the following numbers with at most three button presses (where each number is followed by an example method to obtain it):

0: (no buttons pushed)
1: [9][oct][bksp]
2: [9][/2][/2]
4: [9][/2]
5: [9][oct][/2]
8: [9][*9][bksp]
9: [9]
11: [9][oct]
13: [9][oct][oct]
36: [9][/2][*9]
40: [9][*9][/2]
49: [9][9][/2]
81: [9][*9]
89: [9][*9][1->9]
99: [9][9]
119: [9][oct][9]
121: [9][*9][oct]
143: [9][9][oct]
729: [9][*9][*9]
819: [9][*9][9]
891: [9][9][*9]
999: [9][9][9]
The sum of all of these numbers (counting each distinct number only once) is 4268.

Considering just the buttons on the Elves' fancy microwave, what is the sum of every number reachable in at most three button presses?

--- Part Two ---
Sometimes, when their code is compiling, the Elves have time for more than three button presses. They'd like to know every number they can make using the buttons on the fancy microwave.

Of course, even fancy microwaves have limits, regardless of what the fancy salespeople want you to believe. In this case, the fancy microwave's screen can only display at most four digits. As a safety feature, if a button would cause the value displayed by the screen to exceed four digits, that button instead does nothing.

So, if the displayed value were 4096, pushing [*2] would change the value to 8192. However, pushing [*2] while the screen shows 8192 would have no effect, leaving the displayed value as 8192.

Consider the above example again. Starting from 0, you could obtain many different numbers with any number of button presses. The sum of every distinct number you could obtain is 35332647.

What is the sum of every number reachable in any number of button presses?

"""

# --- Part One ---

from typing import Any
from loguru import logger
from abc import ABC, abstractmethod
from collections.abc import Generator
from dataclasses import dataclass
from itertools import product
import re


class Button(ABC):
    @abstractmethod
    def press(self, value: int) -> int: ...


@dataclass(frozen=True)
class Append(Button):  # one parameter
    digit: int

    def press(self, value: int) -> int:
        return int(str(object=value) + str(object=self.digit))


@dataclass(frozen=True)
class Multiply(Button):  # one parameter
    factor: int

    def press(self, value: int) -> int:
        return value * self.factor


@dataclass(frozen=True)
class Divide(Button):  # one parameter
    factor: int

    def press(self, value: int) -> int:
        return value // self.factor


@dataclass(frozen=True)
class Replace(Button):  # two parameters
    old: str
    new: str

    def press(self, value: int) -> int:
        return int(str(object=value).replace(self.old, self.new))


class Octal(Button):  # no parameter
    def press(self, value: int) -> int:
        return int(f"{value:o}")


class Backspace(Button):  # no parameter
    def press(self, value: int) -> int:
        if value < 10:
            return 0
        return int(str(object=value)[0:-1])


def __from_str(input: str) -> Button:
    if "bksp" in input:
        return Backspace()
    elif "oct" in input:
        return Octal()
    parameters: list[Any] = re.findall(pattern=r"\d+", string=input)
    if "->" in input:
        return Replace(*parameters)
    p1 = int(parameters[0])
    if "/" in input:
        return Divide(factor=p1)
    elif "*" in input:
        return Multiply(factor=p1)
    else:
        return Append(digit=p1)


def read_file(file_path: str) -> list[Button]:
    with open(file_path, mode="r") as file:
        return [__from_str(input=button) for button in file.read().split()]


def get_triplets(file_path: str) -> Generator[tuple[Button, ...]]:
    yield from product(read_file(file_path), repeat=3)


def press_buttons(buttons: tuple[Button, ...]) -> int:
    value = 0
    for button in buttons:
        value: int = button.press(value)
    return value


def part_1(file_path: str) -> int:
    """
    Read the input file and return the solution.
    """

    result: set[int] = set()
    for triplet in get_triplets(file_path):
        result.add(press_buttons(triplet))
    logger.info(result)
    return sum(result)


# --- Part Two ---


def part_2(file_path: str) -> int:
    """
    Read the input file and return the solution.
    """
    buttons: list[Button] = read_file(file_path)
    reached: set[int] = {0}
    values_to_press: list[int] = [0]
    while values_to_press:
        value: int = values_to_press.pop()
        for button in buttons:
            new_value: int = button.press(value)
            if new_value <= 9999 and new_value not in reached:
                reached.add(new_value)
                values_to_press.append(new_value)
    return sum(reached)
