"""Export a Matplotlib figure as vector drawing commands for a TikZ picture."""

from io import BytesIO
from pathlib import Path

import matplotlib as mpl


PGF_SETTINGS = {
    "pgf.texsystem": "pdflatex",
    "pgf.rcfonts": False,
    "pgf.preamble": r"\usepackage{lmodern,amsmath}",
}


def configure_pgf():
    """Use the same TeX metrics for layout and export. Call before creating figures."""
    mpl.use("pgf")
    mpl.rcParams.update(PGF_SETTINGS)


def save_pgf(fig, path, **kwargs):
    """Write a self-contained .pgf fragment and return its path.

    The caller owns the outer tikzpicture. A memory stream also makes the PGF
    backend reject raster artists that would otherwise require PNG sidecars.
    """
    path = Path(path).with_suffix(".pgf")
    stream = BytesIO()
    with mpl.rc_context(PGF_SETTINGS):
        fig.savefig(stream, format="pgf", backend="pgf", **kwargs)

    # Replace Matplotlib's picture with an isolated graphics scope. The scope
    # keeps the figure's clipping and colors local to this input.
    source = stream.getvalue().decode("utf-8")
    _, start, rest = source.partition(r"\begin{pgfpicture}")
    drawing, end, _ = rest.rpartition(r"\end{pgfpicture}")
    if not start or not end:
        raise ValueError("Unrecognized Matplotlib PGF picture format")

    fragment = (
        "% Matplotlib PGF fragment. Input inside a tikzpicture with lmodern and amsmath.\n"
        "\\begingroup%\n"
        "\\makeatletter%\n"
        "\\providecommand{\\mathdefault}[1]{#1}%\n"
        "\\begin{pgfscope}" + drawing + "\\end{pgfscope}%\n"
        "\\endgroup%\n"
    )
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(fragment, encoding="utf-8")
    return path
