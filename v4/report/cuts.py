"""Draw the two middle cuts in the four-state example in Theorem 1."""

from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

HERE = Path(__file__).resolve().parent


def draw():
    fig, axes = plt.subplots(1, 2, figsize=(6.65, 2.9))
    low, high = "#204c67", "#b65217"
    states = [(0, 0), (1, 0), (1, 1), (0, 1)]
    orders = [states, [states[i] for i in (0, 2, 3, 1)]]
    panels = ["Separated at the middle cut", "Intersecting at the middle cut"]
    for ax, order, title in zip(axes, orders, panels):
        for pair, color, pattern in [(order[:2], low, "-"), (order[2:], high, "--")]:
            x, y = zip(*pair)
            ax.plot(x, y, lw=2.6, color=color, linestyle=pattern, zorder=2)
            ax.scatter(x, y, s=135, facecolor="white", edgecolor=color,
                       linewidth=1.35, zorder=3)
        for level, (x, y) in enumerate(order, start=1):
            ax.text(x, y, str(level), ha="center", va="center", fontsize=8,
                    fontweight="bold", zorder=4)
        ax.set(xlim=(-.14, 1.14), ylim=(-.14, 1.14), aspect="equal",
               xticks=[0, 1], yticks=[0, 1], xlabel="Crop 1 success chance")
        ax.set_title(title, fontsize=10, pad=7)
        ax.spines[["right", "top"]].set_visible(False)
        ax.tick_params(labelsize=8)
    axes[0].set_ylabel("Crop 2 success chance")
    axes[1].scatter([.5], [.5], s=22, color="#252525", zorder=5)
    keys = [Line2D([0], [0], color=low, lw=2.6, label="Lower rates (1, 2)"),
            Line2D([0], [0], color=high, lw=2.6, ls="--", label="Higher rates (3, 4)")]
    fig.legend(handles=keys, loc="lower center", ncol=2, frameon=False,
               fontsize=9, bbox_to_anchor=(.5, .005))
    fig.subplots_adjust(left=.11, right=.97, bottom=.32, top=.88, wspace=.24)
    fig.savefig(HERE / "cuts.png", dpi=210, facecolor="white")
    fig.savefig(HERE / "cuts.pdf", facecolor="white",
                metadata={"CreationDate": None, "ModDate": None})
    plt.close(fig)


if __name__ == "__main__":
    draw()
