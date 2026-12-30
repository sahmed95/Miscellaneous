"""make_figures.py: draw the figures for the Grecian Computer write-up

Run
    python make_figures.py
"""

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Rectangle, Wedge

from grecian_computer import (DIALS, HOLE, N_COLUMNS, N_DIALS, N_RINGS, TARGET,
                              find_solutions, shift_right, visible_numbers)

# --------------------------------------------------------------------------
# Settings
# --------------------------------------------------------------------------

DIAL_COLORS = ["#ECE9E1", "#F3D56B", "#EE8D6E", "#8FB6E6", "#27365F"]  # dial 1 to dial 5
TEXT_COLORS = ["#121212", "#121212", "#121212", "#121212", "#FFFFFF"]
GREEN = "#2F9E5A"  # column that sums to the target
GREY = "#8A8F94"  # column that does not
INK = "#121212"
START = (0, 0, 0, 0)  # layout typed into the solver (drawn as the unsolved puzzle)
RING_NAMES = ["Outer", "Second", "Third", "Inner"]
DPI = 220

# --------------------------------------------------------------------------
# Functions
# --------------------------------------------------------------------------


def draw_dials(ax, rotations, title):
    """Draw the puzzle from above with one colored cell per visible number"""
    visible, source = visible_numbers(rotations)
    sums = visible.sum(axis=0)
    step = 360 / N_COLUMNS

    for j in range(N_COLUMNS):
        # Column 1 sits at the top and the columns run clockwise
        mid = 90 - j * step
        rad = np.deg2rad(mid)

        for i in range(N_RINGS):
            d = source[i, j] - 1
            outer = N_RINGS + 1 - i
            ax.add_patch(Wedge((0, 0), outer, mid - step / 2, mid + step / 2, width=1,
                               facecolor=DIAL_COLORS[d], edgecolor="white", linewidth=1.2))
            ax.text((outer - 0.5) * np.cos(rad), (outer - 0.5) * np.sin(rad),
                    str(visible[i, j]), ha="center", va="center",
                    fontsize=8.5 - 0.6 * i, color=TEXT_COLORS[d], fontweight="bold")

        # Column sum outside the rim
        hit = sums[j] == TARGET
        ax.text(5.62 * np.cos(rad), 5.62 * np.sin(rad), str(sums[j]), ha="center",
                va="center", fontsize=8.5, color="white", fontweight="bold",
                bbox=dict(boxstyle="circle,pad=0.25", facecolor=GREEN if hit else GREY,
                          edgecolor="none"))

    ax.text(0, 0, "42", ha="center", va="center", fontsize=11, color=INK, fontweight="bold")
    ax.set_xlim(-6.3, 6.3)
    ax.set_ylim(-6.3, 6.3)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title(title, fontsize=10, color=INK, pad=4)


def draw_legend(ax):
    """Draw the color key that names the dials from bottom to top"""
    labels = ["Dial 1 (bottom)", "Dial 2", "Dial 3", "Dial 4", "Dial 5 (top)"]
    handles = [Rectangle((0, 0), 1, 1, facecolor=c, edgecolor="#B9BDC0") for c in DIAL_COLORS]
    ax.legend(handles, labels, loc="lower center", ncol=5, frameon=False, fontsize=7.5,
              bbox_to_anchor=(0.5, -0.09), handlelength=1.1, columnspacing=1.0)


def draw_stack(ax, rotations, spots, title):
    """Draw what each of the five dials has at a few spots from the top dial down"""
    width = 1.6
    gap = 1.9

    for k, (i, j) in enumerate(spots):
        x = k * (width + gap)
        seen = False

        # Go down from the top dial to the bottom dial
        for d in range(N_DIALS - 1, -1, -1):
            y = d
            value = DIALS[d][i, j] if d == 0 else shift_right(DIALS[d], rotations[d - 1])[i, j]

            if value == HOLE:
                ax.add_patch(Rectangle((x, y + 0.12), width, 0.76, facecolor="none",
                                       edgecolor="#B9BDC0", linestyle=(0, (3, 3)), linewidth=1))
                ax.text(x + 0.12, y + 0.5, "hole", ha="left", va="center",
                        fontsize=7.5, color=GREY, style="italic")
                continue

            ax.add_patch(Rectangle((x, y + 0.12), width, 0.76, facecolor=DIAL_COLORS[d],
                                   edgecolor=GREEN if not seen else "white",
                                   linewidth=2.2 if not seen else 1))
            note = "you see this" if not seen else "hidden"
            ax.text(x + width / 2, y + 0.5, f"{value}", ha="center", va="center",
                    fontsize=10, color=TEXT_COLORS[d], fontweight="bold",
                    alpha=1 if not seen else 0.45)
            ax.text(x + width + 0.08, y + 0.5, note, ha="left", va="center", fontsize=6.5,
                    color=GREEN if not seen else GREY)

            # Arrow from the eye down to the first number it meets
            if not seen:
                ax.annotate("", xy=(x + width / 2, y + 0.92), xytext=(x + width / 2, 5.55),
                            arrowprops=dict(arrowstyle="-|>", color=INK, linewidth=1.2))
                seen = True

        ax.text(x + width / 2, 5.75, "looking down", ha="center", va="center", fontsize=7.5,
                color=INK)
        ax.text(x + width / 2, -0.25, f"{RING_NAMES[i]} ring\ncolumn {j + 1}", ha="center",
                va="top", fontsize=7.5, color=INK)

    for d in range(N_DIALS):
        ax.text(-0.15, d + 0.5, f"Dial {d + 1}", ha="right", va="center", fontsize=7.5, color=INK)

    ax.set_xlim(-1.1, len(spots) * (width + gap) - 0.2)
    ax.set_ylim(-1.0, 6.0)
    ax.axis("off")
    ax.set_title(title, fontsize=10, color=INK, pad=4)


# --------------------------------------------------------------------------
# Main
# --------------------------------------------------------------------------


def main():
    solutions, _ = find_solutions()
    solved = solutions[0]

    # Figure 1: the unsolved puzzle beside the rule for which number shows
    fig, axes = plt.subplots(1, 2, figsize=(7.4, 3.9), gridspec_kw=dict(width_ratios=[1.15, 1]))
    draw_dials(axes[0], START, "The puzzle from above (not solved)")
    draw_legend(axes[0])
    draw_stack(axes[1], solved, [(3, 0), (3, 9)], "What each dial has at two spots")
    fig.savefig("figures/puzzle_and_rule.png", dpi=DPI, bbox_inches="tight", facecolor="white")
    plt.close(fig)

    # Figure 2: the solved puzzle
    fig, ax = plt.subplots(figsize=(3.9, 3.9))
    draw_dials(ax, solved, "The solved puzzle")
    draw_legend(ax)
    fig.savefig("figures/solution.png", dpi=DPI, bbox_inches="tight", facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    main()
