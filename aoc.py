"""
Main module for Advent of Code
"""

import argparse
import importlib
import os
import sys
import time
from collections.abc import Callable
from pathlib import Path

from loguru import logger


def run_day(year_index: int, day_index: int, part: int) -> Callable:
    """'
    Programmatically run the challenge for the given year, day and part.
    """

    # check that the module exists
    if not os.path.exists(f"{year_index}/src/day_{day_index}.py"):
        raise ValueError(f"Year {year_index}, day {day_index} module not found.")

    module = importlib.import_module(f"{year_index}.src.day_{day_index}")
    if part == 1:
        return module.part_1
    elif part == 2:
        return module.part_2
    else:
        raise ValueError("Invalid part selected.")


def input_file_path(year: int, day: int, test: bool) -> str:
    file_path = f"{year}/inputs/day_{day}_input" + ("_test" if test else "") + ".txt"
    if not os.path.exists(file_path):
        raise ValueError(f"File not found: {file_path}")
    return file_path


def run_year(year: int, test: bool) -> None:
    """Run every day of the year and print the run time of each part."""
    days = sorted(
        int(path.stem.removeprefix("day_"))
        for path in Path(f"{year}/src").glob("day_*.py")
    )
    if not days:
        raise ValueError(f"Year {year} has no day modules.")

    print(f"{'Day':>5} {'Part 1 (ms)':>12} {'Part 2 (ms)':>12}")
    total = 0.0
    for day in days:
        file_path = input_file_path(year, day, test)
        run_times = []
        for part in (1, 2):
            solve = run_day(year, day, part)
            start = time.perf_counter()
            solve(file_path)
            run_times.append((time.perf_counter() - start) * 1000)
        total += sum(run_times)
        print(f"{day:>5} {run_times[0]:>12.2f} {run_times[1]:>12.2f}")
    print(f"{'Total':>5} {total:>25.2f}")


def main():
    """Main entry point for the aoc script."""
    argsparse = argparse.ArgumentParser()
    argsparse.add_argument(
        "--year", type=int, help="The year of the challenge to run.", required=True
    )
    argsparse.add_argument(
        "--day",
        type=int,
        help="The day of the challenge to run. Omit it to run the whole year.",
    )
    argsparse.add_argument(
        "--test",
        help="Run the test cases for the challenge.",
        action="store_true",
    )
    argsparse.add_argument(
        "--part", type=int, help="The part of the challenge to run. Use it with --day."
    )
    argsparse.add_argument(
        "--debug",
        help="Enable debug logging with loguru.",
        action="store_true",
    )

    args = argsparse.parse_args()
    if (args.day is None) != (args.part is None):
        argsparse.error("--day and --part go together.")
    year = args.year
    day = args.day
    part = args.part
    test = args.test
    debug = args.debug

    # Configure loguru logger based on debug flag
    logger.remove()  # Remove default handler
    if debug:
        logger.add(
            sys.stderr,
            format="<green>{time:YYYY-MM-DD HH:mm:ss}</green> | <level>{level: <8}</level> | <cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> - <level>{message}</level>",
            level="DEBUG",
            colorize=True,
        )
        logger.debug(f"Debug mode enabled. Running year {year}, day {day}, part {part}")
    # When debug is False, no handler is added, so logs are suppressed

    if day is None:
        run_year(year, test)
        return

    file_path = input_file_path(year, day, test)
    logger.debug(f"Input file: {file_path}")
    result = run_day(year, day, part)(file_path)
    logger.debug(f"Result: {result}")
    print(result)


if __name__ == "__main__":
    main()
