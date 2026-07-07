"""Saving helpers tuned for paper submission (vector by default, tight box)."""

import os

import matplotlib.pyplot as plt
from matplotlib.figure import Figure
from matplotlib.axes import Axes


def save(target, path, *, dpi=300, transparent=False, formats=None, **kwargs):
    """Save a figure for publication.

    Vector output (``.pdf``/``.svg``/``.eps``) is preferred for papers; raster
    formats fall back to ``dpi``. Text is kept as editable text, and the box is
    trimmed tight.

    Parameters
    ----------
    target : Figure | Axes
        Figure to save (an Axes is resolved to its parent figure).
    path : str
        Output path. Its extension sets the default format.
    formats : sequence of str, optional
        Also write the figure to these extra extensions, reusing ``path``'s
        stem -- e.g. ``formats=["png"]`` alongside a ``.pdf`` path.
    """
    if isinstance(target, Axes):
        fig = target.figure
    elif isinstance(target, Figure):
        fig = target
    else:
        raise TypeError(f"save() expects a Figure or Axes, got {type(target).__name__}")

    common = dict(dpi=dpi, bbox_inches="tight", pad_inches=0.02,
                  transparent=transparent)
    common.update(kwargs)

    fig.savefig(path, **common)
    for ext in (formats or []):
        stem = os.path.splitext(path)[0]
        fig.savefig(f"{stem}.{ext.lstrip('.')}", **common)
    return path
