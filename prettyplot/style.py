"""rcParams presets. Set the look *before* you plot, so everything comes out
right automatically -- or use these together with :func:`prettyplot.beautify`
to clean up plots after the fact.
"""

from contextlib import contextmanager

import matplotlib as mpl
from cycler import cycler

from . import palette

# Column widths (inches) for common single/double-column journal figures.
WIDTHS = {
    "column": 3.5,   # single-column
    "wide":   5.5,   # 1.5-column
    "full":   7.16,  # double-column / full text width
}

# Presets: base is the shared clean-minimal look; the rest tweak scale.
_PRESETS = {
    "paper":  {"font.size": 9,  "figure.figsize": (WIDTHS["column"], 2.6)},
    "wide":   {"font.size": 9,  "figure.figsize": (WIDTHS["full"],   3.0)},
    "talk":   {"font.size": 13, "figure.figsize": (7.0, 4.3),
               "lines.linewidth": 2.2, "lines.markersize": 8},
    "poster": {"font.size": 18, "figure.figsize": (10.0, 6.0),
               "lines.linewidth": 3.0, "lines.markersize": 11},
}


def rc_params(preset="paper"):
    """Return the rcParams dict for a preset (does not apply it)."""
    if preset not in _PRESETS:
        raise ValueError(f"unknown preset {preset!r}; choose from {list(_PRESETS)}")

    ink = palette.INK
    rc = {
        # --- fonts -------------------------------------------------------
        "font.family": "sans-serif",
        "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
        "mathtext.fontset": "dejavusans",
        "axes.titlesize": "medium",
        "axes.labelsize": "medium",
        "axes.titleweight": "normal",
        "figure.titlesize": "large",

        # --- color cycle -------------------------------------------------
        "axes.prop_cycle": cycler(color=palette.CATEGORICAL),

        # --- clean-minimal spines / ticks --------------------------------
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.edgecolor": ink["axis"],
        "axes.linewidth": 0.8,
        "axes.labelcolor": ink["primary"],
        "axes.titlecolor": ink["primary"],
        "axes.facecolor": ink["surface"],
        "figure.facecolor": ink["surface"],
        "text.color": ink["primary"],

        "xtick.color": ink["axis"],
        "ytick.color": ink["axis"],
        "xtick.labelcolor": ink["muted"],
        "ytick.labelcolor": ink["muted"],
        "xtick.direction": "out",
        "ytick.direction": "out",
        "xtick.major.width": 0.8,
        "ytick.major.width": 0.8,
        "xtick.major.size": 3.0,
        "ytick.major.size": 3.0,

        # --- grid: recessive y hairline ----------------------------------
        "axes.grid": True,
        "axes.axisbelow": True,
        "grid.color": ink["grid"],
        "grid.linewidth": 0.6,
        "grid.alpha": 1.0,

        # --- lines / legend ----------------------------------------------
        "lines.linewidth": 1.6,
        "lines.markersize": 5,
        "lines.solid_capstyle": "round",
        "legend.frameon": False,
        "legend.fontsize": "small",
        "legend.handlelength": 1.4,

        # --- output ------------------------------------------------------
        "figure.dpi": 120,
        "savefig.dpi": 300,
        "savefig.bbox": "tight",
        "savefig.pad_inches": 0.02,
        "pdf.fonttype": 42,   # embed real TrueType text, not paths
        "ps.fonttype": 42,
        "svg.fonttype": "none",
    }
    rc.update(_PRESETS[preset])
    return rc


def set_style(preset="paper"):
    """Apply a preset to the global matplotlib rcParams (in place)."""
    mpl.rcParams.update(rc_params(preset))


@contextmanager
def style(preset="paper"):
    """Context manager applying a preset only within the ``with`` block::

        with prettyplot.style("paper"):
            fig, ax = plt.subplots()
            ax.plot(x, y)
    """
    with mpl.rc_context(rc_params(preset)):
        yield
