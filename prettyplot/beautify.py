"""The headline: hand it a ``fig`` or ``ax`` and it cleans everything up.

``beautify`` restyles artists that already exist -- spines, ticks, fonts,
grid, legend -- so it works on plots you made yourself *and* on figures
returned by third-party code (pandas ``.plot()``, seaborn, someone else's
function).  It never redraws your data; it only restyles it.
"""

import matplotlib.pyplot as plt
from matplotlib.axes import Axes
from matplotlib.figure import Figure

from . import palette


def _iter_axes(target):
    """Normalize a Figure / Axes / iterable-of-Axes into a list of Axes."""
    if isinstance(target, Figure):
        return list(target.axes)
    if isinstance(target, Axes):
        return [target]
    try:
        axes = list(target)
    except TypeError:
        raise TypeError(
            f"beautify() expects a Figure, an Axes, or an iterable of Axes, "
            f"got {type(target).__name__}"
        )
    if not all(isinstance(a, Axes) for a in axes):
        raise TypeError("iterable passed to beautify() must contain only Axes")
    return axes


def _beautify_ax(ax, *, despine, grid, recolor, legend, tick_labelsize):
    ink = palette.INK

    # --- spines ----------------------------------------------------------
    for side in ("top", "right"):
        ax.spines[side].set_visible(not despine)
    for side in ("left", "bottom"):
        sp = ax.spines[side]
        sp.set_visible(True)
        sp.set_linewidth(0.8)
        sp.set_color(ink["axis"])

    # --- ticks -----------------------------------------------------------
    ax.tick_params(
        which="both", direction="out", color=ink["axis"],
        labelcolor=ink["muted"], width=0.8, length=3.0,
    )
    if tick_labelsize is not None:
        ax.tick_params(labelsize=tick_labelsize)

    # --- grid ------------------------------------------------------------
    ax.set_axisbelow(True)
    ax.grid(False)
    if grid in ("x", "both"):
        ax.grid(True, axis="x", color=ink["grid"], linewidth=0.6)
    if grid in ("y", "both"):
        ax.grid(True, axis="y", color=ink["grid"], linewidth=0.6)

    # --- text ink --------------------------------------------------------
    ax.title.set_color(ink["primary"])
    ax.xaxis.label.set_color(ink["primary"])
    ax.yaxis.label.set_color(ink["primary"])

    # --- optionally recolor plotted lines to the CVD-safe palette --------
    if recolor:
        lines = [ln for ln in ax.get_lines() if ln.get_visible()]
        colors = palette.categorical(len(lines)) if lines else []
        for ln, c in zip(lines, colors):
            ln.set_color(c)

    # --- legend ----------------------------------------------------------
    if legend:
        leg = ax.get_legend()
        if leg is None and (ax.get_legend_handles_labels()[1]):
            leg = ax.legend()
        if leg is not None:
            leg.set_frame_on(False)
            for txt in leg.get_texts():
                txt.set_color(ink["secondary"])


def beautify(target, *, despine=True, grid="y", recolor=False,
             legend=True, tighten=True, tick_labelsize=None):
    """Restyle a figure or axes to the clean-minimal publication look.

    Parameters
    ----------
    target : Figure | Axes | iterable of Axes
        What to restyle. A Figure restyles all of its axes.
    despine : bool, default True
        Hide the top and right spines.
    grid : {'y', 'x', 'both', 'none'}, default 'y'
        Which axis gets a recessive hairline grid.
    recolor : bool, default False
        Recolor existing plotted lines to the CVD-safe categorical palette,
        in draw order. Off by default so it never surprises you; turn on for
        plots made without :func:`prettyplot.set_style`.
    legend : bool, default True
        Restyle an existing legend (frameless, muted text); create one if the
        artists have labels but no legend exists yet.
    tighten : bool, default True
        Call ``fig.tight_layout()`` at the end.
    tick_labelsize : float, optional
        Override tick label size (points).

    Returns
    -------
    The same ``target`` you passed in, for chaining.
    """
    if grid not in ("x", "y", "both", "none"):
        raise ValueError("grid must be one of 'x', 'y', 'both', 'none'")

    axes = _iter_axes(target)
    for ax in axes:
        _beautify_ax(ax, despine=despine, grid=grid, recolor=recolor,
                     legend=legend, tick_labelsize=tick_labelsize)

    if tighten:
        figs = {ax.figure for ax in axes}
        for fig in figs:
            try:
                fig.tight_layout()
            except Exception:
                pass  # tight_layout can fail on exotic layouts; never fatal

    return target
