"""grecian_computer.py: solve the Grecian Computer dial puzzle by brute force

Run
    python grecian_computer.py
    python grecian_computer.py --all
"""

import argparse

import numpy as np

# --------------------------------------------------------------------------
# Settings
# --------------------------------------------------------------------------

TARGET = 42  # required sum of every column
N_RINGS = 4  # rings of numbers on each dial (row 0 is the outer ring)
N_COLUMNS = 12  # positions around each dial
N_DIALS = 5  # dial 1 is the bottom dial and dial 5 is the top dial
HOLE = 0  # marks a hole or a ring that the dial does not have

# --------------------------------------------------------------------------
# Puzzle data
# --------------------------------------------------------------------------

# Each dial is a 4 by 12 grid (ring by column) in the mixed-up layout the search starts from
DIALS = [
    # Dial 1 (bottom dial with no holes)
    np.array([[8, 3, 4, 12, 2, 5, 10, 7, 16, 8, 7, 8],
              [4, 4, 6, 6, 3, 3, 14, 14, 21, 21, 9, 9],
              [4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15],
              [11, 11, 14, 11, 14, 11, 14, 14, 11, 14, 11, 14]]),
    # Dial 2
    np.array([[0, 6, 0, 10, 0, 10, 0, 1, 0, 9, 0, 12],
              [13, 9, 0, 17, 19, 3, 12, 3, 26, 6, 0, 2],
              [0, 14, 12, 3, 8, 9, 0, 9, 20, 12, 3, 6],
              [14, 11, 0, 8, 0, 16, 2, 7, 0, 9, 0, 7]]),
    # Dial 3
    np.array([[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
              [0, 16, 0, 9, 0, 5, 0, 10, 0, 8, 0, 22],
              [26, 14, 1, 12, 0, 21, 6, 15, 4, 9, 18, 11],
              [4, 5, 0, 7, 8, 9, 13, 9, 7, 13, 21, 17]]),
    # Dial 4
    np.array([[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
              [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
              [0, 0, 14, 0, 9, 0, 12, 0, 4, 0, 7, 15],
              [0, 11, 11, 6, 11, 0, 6, 17, 7, 3, 0, 6]]),
    # Dial 5 (top dial)
    np.array([[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
              [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
              [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
              [0, 6, 0, 10, 0, 7, 0, 15, 0, 8, 0, 3]]),
]

# --------------------------------------------------------------------------
# Functions
# --------------------------------------------------------------------------


def shift_right(dial, r):
    """Turn a dial r positions to the right"""
    return np.roll(dial, r, axis=1)


def visible_numbers(rotations):
    """Find the number that shows in every spot for one setting of the dials

    Inputs
        rotations   positions that dials 2 to 5 are turned to the right, length 4
    Outputs
        visible     number that shows in each spot, 4 by 12
        source      dial that each visible number sits on (1 to 5), 4 by 12
    """
    # Start from the bottom dial
    visible = DIALS[0].copy()
    source = np.ones((N_RINGS, N_COLUMNS), dtype=int)

    # Lay each higher dial on top and keep its numbers wherever it has no hole
    for d in range(1, N_DIALS):
        dial = shift_right(DIALS[d], rotations[d - 1])
        covers = dial != HOLE
        visible[covers] = dial[covers]
        source[covers] = d + 1

    return visible, source


def column_sums(rotations):
    """Add up the visible numbers in each of the 12 columns"""
    visible, _ = visible_numbers(rotations)
    return visible.sum(axis=0)


def is_solution(rotations):
    """Check that every column sums to the target"""
    return bool(np.all(column_sums(rotations) == TARGET))


def find_solutions(check_all=False):
    """Try the settings of dials 2 to 5 in order until one solves the puzzle

    Inputs
        check_all   keep going through all 20,736 settings when True
    Outputs
        solutions   list of rotations (r_2, r_3, r_4, r_5) that solve the puzzle
        n_tried     number of settings checked
    """
    solutions = []
    n_tried = 0

    # r_d is the number of positions dial d is turned to the right (dial 5 moves fastest)
    for r_2 in range(N_COLUMNS):
        for r_3 in range(N_COLUMNS):
            for r_4 in range(N_COLUMNS):
                for r_5 in range(N_COLUMNS):
                    rotations = (r_2, r_3, r_4, r_5)
                    n_tried += 1
                    if is_solution(rotations):
                        solutions.append(rotations)
                        if not check_all:
                            return solutions, n_tried

    return solutions, n_tried


def print_solution(rotations):
    """Print the rotations and the visible numbers and the column sums of a solution"""
    visible, source = visible_numbers(rotations)
    sums = visible.sum(axis=0)

    # Check that every column of the solution sums to the target
    assert np.all(sums == TARGET), "a column does not sum to the target"

    print("Positions turned to the right from the starting layout:")
    for d, r in zip(range(2, N_DIALS + 1), rotations):
        print(f"  Dial {d}: {r}")

    print("Visible numbers (row 1 is the outer ring):")
    print(visible)
    print("Dial that each visible number sits on:")
    print(source)
    print("Column sums:", sums)


# --------------------------------------------------------------------------
# Main
# --------------------------------------------------------------------------


def main():
    parser = argparse.ArgumentParser(description="Solve the Grecian Computer puzzle")
    parser.add_argument("--all", action="store_true",
                        help="check all 20,736 settings and count the solutions")
    args = parser.parse_args()

    solutions, n_tried = find_solutions(check_all=args.all)

    print(f"Settings tried: {n_tried:,} of {N_COLUMNS ** (N_DIALS - 1):,}")
    print(f"Solutions found: {len(solutions)}")
    for rotations in solutions:
        print_solution(rotations)


if __name__ == "__main__":
    main()
