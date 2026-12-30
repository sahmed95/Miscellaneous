# Solving the Grecian Computer Puzzle

The Grecian Computer is a wooden puzzle I received as a Christmas present in 2023. The puzzle is designed as follows: (1) five dials sit in a stack but show four rings of numbers from above, and (2) the numbers line up in 12 columns that run from the rim to the centre (like the hour markers of a clock). The goal is to turn the dials until the four numbers showing in every column add up to 42 at the same time.

![The puzzle from above, and the number each dial has at two spots](figures/puzzle_and_rule.png)

## Five dials to four rings

Dial 1 at the bottom and Dial 2 above it each carry four rings of numbers. Dial 3 carries three, Dial 4 two and Dial 5 at the top only one. Each ring therefore has a top dial (Dial 2 on the outer ring and Dial 5 on the inner ring). The dials above Dial 1 also have holes cut into them. A hole lets the dial below show through. So, the number you see in each spot is the one on the highest dial that has no hole there. The right side of the first picture lists the number each dial has at two spots of the solved puzzle.

## Solution

I fiddled with it by hand without much success. Turning one dial changes all 12 column sums at once. The same turn also opens and closes holes, that is, numbers on the dials underneath appear and disappear. Therefore, keeping track of both effects together is hard as fixing one column changes the others. The puzzle feels a little like a Rubik's cube in that way.[^1]

The puzzle can, however, be solved by brute force, that is, by trying every setting. There may be a cleverer approach, but brute force is the one I used. Turning all five dials together just spins the whole puzzle. Hence, only four dials need to turn. Each of the four has 12 positions. This gives 12 × 12 × 12 × 12 = 20,736 settings to try. Checking them by hand is out of reach, since one setting every ten seconds would take about 58 hours.

The code is in [grecian_computer.py](grecian_computer.py) and stores each dial as a grid of numbers with its holes marked. The computer tries every setting and adds up each column. The search stops when all columns read 42. Dial 5 moves one position at a time. Dial 4 moves one position after Dial 5 has been through all 12 positions, and Dial 5 then starts again. Dial 3 and then Dial 2 follow in the same way.

I find that exactly one setting out of the 20,736 solves the puzzle (shown in the second picture and the table below). The search turns up no second answer when it runs on through every setting. The reader can try the puzzle on the [interactive page](https://sahmed95.github.io/Miscellaneous/grecian-computer/).

![The solved puzzle](figures/solution.png)

| Column (1 at the top, going clockwise) | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Outer ring | 10 | 3 | 10 | 12 | 1 | 5 | 9 | 7 | 12 | 8 | 6 | 8 |
| Second ring | 10 | 19 | 8 | 12 | 22 | 26 | 16 | 14 | 9 | 13 | 5 | 9 |
| Third ring | 15 | 9 | 9 | 12 | 11 | 4 | 14 | 7 | 15 | 13 | 21 | 14 |
| Inner ring | 7 | 11 | 15 | 6 | 8 | 7 | 3 | 14 | 6 | 8 | 10 | 11 |
| **Sum** | **42** | **42** | **42** | **42** | **42** | **42** | **42** | **42** | **42** | **42** | **42** | **42** |

[^1]: Getting close does not help either. Some settings have 7 of the 12 columns at 42 and are still wrong.

## Files

| File | What it holds |
| --- | --- |
| `grecian_computer.py` | The solver. `python grecian_computer.py` stops at the first solution. `python grecian_computer.py --all` checks all 20,736 settings and counts the solutions |
| `make_figures.py` | Draws the two pictures above |
| `index.html` | The interactive page |
| `grecian_computer.ipynb` | A notebook that walks through the solver step by step, with its output |

The solver needs Python with `numpy`. The figures also need `matplotlib`.

The dials are typed into the code in the same mixed-up layout that the interactive page opens with. The default run stops after 16,388 settings.
