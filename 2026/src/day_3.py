# Path: 2026/src/day_3.py

"""
--- Day 3: Foggy Forest ---
The train comes to a stop in a large, misty forest. The Elves are here for petrichor, and they need the highest quality petrichor possible. The best petrichor comes from natural forests, but the Elves are having trouble remembering whether this part of the forest is natural or artificial.

The local afforestation protocols call for trees in artificial forests to be somewhat evenly spaced, causing them to sometimes appear in predictable arrangements. Even if the forest has been left unattended for a while, these predictable arrangements can sometimes still be detected.

That's where you come in. The Elves hand you a map of all of the trees in the area (your puzzle input).

The map is a grid where each position either contains a tree (#) or just ground (.). Your job is to count the number of times that four trees occur exactly at the four corners of a grid-aligned square.

For example, each of these small maps contains one square:

#...#
.....
.....
.....
#...#
.#..#
.....
.....
.#..#
.....
.....
.....
.##..
.##..
.....
#.###
.##.#
##.##
.#.#.
.##.#
These maps each contain two squares:

#..#
.##.
.##.
#..#
#...#
.....
..#.#
.....
#.#.#
#...#..
.......
..#...#
.......
#...#..
.......
..#...#
.##..
.##.#
.....
#.##.
..##.
This map contains 5 squares (four small and one large):

#.#.#
.....
#.#.#
.....
#.#.#
This map contains 30 squares:

#####
#####
#####
#####
#####
Analyze your map of all the trees in the area. How many squares does the map contain?

The first half of this puzzle is complete! It provides one gold star: *

--- Part Two ---
As you're finishing your analysis, one of the Elves points out that the local afforestation protocols don't actually require that the trees be planted in a grid-aligned way. The resulting squares might be rotated!

Your job is once again to count squares, but now, you'll need to include squares at any rotation. For example, these maps each contain one square:

#...#
.....
.....
.....
#...#
.#...
....#
.....
#....
...#.
..#..
.....
#...#
.....
..#..
....#..
.......
#......
.......
......#
.......
..#....
These maps each contain 6 squares (four small squares, a medium square, and a large square):

#..#..#
.......
.......
#..#..#
.......
.......
#..#..#
..#....
....#..
.#....#
...#...
#....#.
..#....
....#..
This map contains 5 squares:

#.###
.##.#
##.##
.#.#.
.##.#
This map contains 196 squares:

#######
#######
#######
#######
#######
#######
#######

Analyze your map again. Allowing for rotated squares, how many squares does the map contain?
"""

# --- Part One ---

from fontTools.misc.iterTools import permutations

TREE: str = "#"


def read_input(file_path: str) -> set[tuple[int, int]]:
    with open(file_path, "r") as file:
        return {
            (x, y)
            for y, line in enumerate(file)
            for x, cell in enumerate(line)
            if cell == TREE
        }


def part_1(file_path: str) -> int:
    """
    Read the input file and return the solution.
    """
    trees = read_input(file_path)
    max_side = max(max(tree) for tree in trees)
    return sum(
        {(x + side, y), (x, y + side), (x + side, y + side)} <= trees
        for x, y in trees
        for side in range(1, max_side + 1)
    )


# --- Part Two ---


def part_2(file_path: str) -> int:
    """
    Read the input file and return the solution.
    """
    trees = read_input(file_path)
    count = 0
    for (ax, ay), (bx, by) in permutations(trees, 2):
        # vector between tree A and B
        dx, dy = bx - ax, by - ay
        # The side a -> b, turned by 90 degrees, gives the other two corners.
        count += {(ax - dy, ay + dx), (bx - dy, by + dx)} <= trees
    # Each square has four sides, so the loop finds it four times.
    return count // 4
