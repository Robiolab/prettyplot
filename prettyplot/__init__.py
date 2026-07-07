"""prettyplot -- publication-quality matplotlib, automagically.

Two ways to use it, mix freely:

    import prettyplot as pp

    # 1. Style before plotting -- everything comes out right:
    pp.set_style("paper")
    fig, ax = plt.subplots()
    ax.plot(x, y)

    # 2. Or hand any existing fig/ax to beautify() and it cleans up:
    pp.beautify(ax)          # despine, thin ticks, muted labels, tight
    pp.save(fig, "fig.pdf")  # vector, tight box, embedded fonts
"""

from . import palette
from .palette import CATEGORICAL, SEQUENTIAL, DIVERGING, STATUS, categorical
from .style import set_style, style, rc_params, WIDTHS
from .beautify import beautify
from .save import save

__version__ = "0.1.0"

__all__ = [
    "beautify", "set_style", "style", "rc_params", "save",
    "palette", "categorical",
    "CATEGORICAL", "SEQUENTIAL", "DIVERGING", "STATUS", "WIDTHS",
    "__version__",
]
