"""Colorblind-safe categorical palette and named colors.

The categorical order is not cosmetic: it was derived by maximizing the
minimum adjacent color-vision-deficiency separation (worst adjacent CVD
 delta-E 24.2, well clear of the >=12 target). Assign hues in this fixed
order; never cycle a 9th hue -- fold extra series into "Other" or use small
multiples instead.
"""

# Categorical hues, in CVD-safe order. Tuned for a light (paper) surface.
CATEGORICAL = [
    "#2a78d6",  # 1 blue
    "#1baf7a",  # 2 aqua
    "#eda100",  # 3 yellow
    "#008300",  # 4 green
    "#4a3aa7",  # 5 violet
    "#e34948",  # 6 red
    "#e87ba4",  # 7 magenta
    "#eb6834",  # 8 orange
]

# Single-hue sequential ramp (blue, light -> dark) for magnitude/heatmaps.
SEQUENTIAL = [
    "#cde2fb", "#9ec5f4", "#6da7ec", "#3987e5",
    "#2a78d6", "#256abf", "#184f95", "#0d366b",
]

# Diverging: warm/cool poles with a neutral gray midpoint.
DIVERGING = ("#2a78d6", "#f0efec", "#e34948")  # blue <-> gray <-> red

# Ink and chrome for a light paper surface.
INK = {
    "primary":   "#0b0b0b",  # titles, axis labels
    "secondary": "#52514e",  # annotations
    "muted":     "#898781",  # tick labels
    "grid":      "#e1e0d9",  # hairline gridlines
    "axis":      "#c3c2b7",  # spines / baseline
    "surface":   "#ffffff",  # figure/axes background
}

# Status colors -- reserved, never reused as a series color.
STATUS = {
    "good":     "#0ca30c",
    "warning":  "#fab219",
    "serious":  "#ec835a",
    "critical": "#d03b3b",
}


def categorical(n=None):
    """Return the first ``n`` categorical colors (all 8 if ``n`` is None)."""
    if n is None:
        return list(CATEGORICAL)
    if n > len(CATEGORICAL):
        raise ValueError(
            f"palette has {len(CATEGORICAL)} CVD-safe hues; asked for {n}. "
            "Fold extra series into 'Other' or use small multiples."
        )
    return CATEGORICAL[:n]
