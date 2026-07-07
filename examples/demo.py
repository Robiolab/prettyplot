"""Render before/after and a small-multiples panel to prove out prettyplot."""

import numpy as np
import matplotlib.pyplot as plt

import prettyplot as pp

rng = np.random.default_rng(0)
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
    ax.set_title("Signal response")


# --- 1. beautify() on a default-matplotlib plot ------------------------------
fig, ax = plt.subplots(figsize=(3.5, 2.6))
plot_into(ax)
pp.beautify(ax, recolor=True)           # recolor: default mpl -> CVD-safe palette
pp.save(fig, "examples/out_beautify.png")

# --- 2. set_style() before plotting (palette applied automatically) ----------
pp.set_style("paper")
fig, ax = plt.subplots()
plot_into(ax)
ax.legend()
pp.beautify(ax)                          # already styled; beautify just tidies
pp.save(fig, "examples/out_styled.png")

# --- 3. beautify a whole figure of subplots at once --------------------------
with pp.style("paper"):
    fig, axes = plt.subplots(1, 3, figsize=(pp.WIDTHS["full"], 2.2))
    for i, ax in enumerate(axes):
        ax.plot(x, np.sin(x + i), label=f"cond {i+1}")
        ax.set_title(f"condition {i+1}")
    pp.beautify(fig)                     # every subplot at once
    pp.save(fig, "examples/out_panel.png")

print("wrote examples/out_beautify.png, out_styled.png, out_panel.png")
