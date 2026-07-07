"""SciencePlots idioms -- the maintained way to get publication-quality plots.

Install once:  pip install SciencePlots
The import registers the styles; you never call scienceplots directly.
"""

import numpy as np
import matplotlib.pyplot as plt
import scienceplots  # noqa: F401  -- registers the 'science', 'ieee', ... styles

x = np.linspace(0, 10, 200)
series = {
    "baseline": np.sin(x),
    "model A":  np.sin(x) + 0.15 * x,
    "model B":  np.cos(x) * 0.8,
    "model C":  0.05 * x ** 1.5 - 1,
}


def plot_into(ax):
    for name, y in series.items():
        ax.plot(x, y, label=name)
    ax.set_xlabel("time (s)")
    ax.set_ylabel("response")
    ax.legend()


# --- The core idiom: a style CONTEXT wrapping your plotting -------------------
# 'no-latex' drops the LaTeX dependency; remove it if you have LaTeX installed
# and want true journal typesetting. Stack styles: base + tweaks.
with plt.style.context(["science", "no-latex"]):
    fig, ax = plt.subplots(figsize=(3.5, 2.6))
    plot_into(ax)
    fig.savefig("examples/sp_science.png", dpi=300, bbox_inches="tight")

# IEEE style (narrow single-column, serif). 'grid' adds a light grid.
with plt.style.context(["science", "ieee", "no-latex"]):
    fig, ax = plt.subplots()
    plot_into(ax)
    fig.savefig("examples/sp_ieee.png", dpi=300, bbox_inches="tight")

# Nature style.
with plt.style.context(["science", "nature", "no-latex"]):
    fig, ax = plt.subplots()
    plot_into(ax)
    fig.savefig("examples/sp_nature.png", dpi=300, bbox_inches="tight")

# To apply globally for a whole script/notebook instead of per-figure:
#     plt.style.use(["science", "no-latex"])

print("wrote examples/sp_science.png, sp_ieee.png, sp_nature.png")
