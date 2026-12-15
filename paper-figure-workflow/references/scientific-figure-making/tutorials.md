# Three Matplotlib workflows for LaTeX

These recipes reuse the [synthetic upload counts](../../assets/example-paper/data/telemetry.csv) and [color assignments](../../assets/example-paper/figure-style.tex) from the skill's worked paper. They illustrate three ways to inspect the same data. Select the one that best supports the intended claim. For a manuscript, substitute the authors' data, units and labels.

## Common setup

Combine this setup with one of the blocks below in a Python script. Run from the repository root or set `skill` to the installed skill folder. For the required software and LaTeX inclusion commands, see [rendering](../rendering.md).

```python
from pathlib import Path
import sys

import numpy as np

skill = Path("paper-figure-workflow").resolve()
sys.path.insert(0, str(skill / "scripts"))
from pgf_export import configure_pgf, save_pgf

configure_pgf()
import matplotlib.pyplot as plt

plt.rcParams.update({
    "font.size": 9,
    "axes.spines.right": False,
    "axes.spines.top": False,
    "legend.frameon": False,
})
data = skill / "assets/example-paper/data/telemetry.csv"
minutes, periodic, adaptive = np.loadtxt(data, delimiter=",", skiprows=1, unpack=True)
counts = np.vstack([periodic, adaptive])
names = ["Periodic", "Adaptive"]
colors = ["#4B5C68", "#0072B2"]
```

## Grouped bars with values

Use this layout for matched comparisons at each window. Center each group on its tick, distinguish the schedules by both fill and outline, and allow room for the largest label.

```python
fig, ax = plt.subplots(figsize=(5.4, 2.5))
x = np.arange(len(minutes))
width = 0.36
for i, name in enumerate(names):
    bars = ax.bar(x + (i - 0.5) * width, counts[i], width,
                  facecolor="white" if i == 0 else colors[i],
                  edgecolor=colors[i], label=name)
    ax.bar_label(bars, fmt="%.0f", padding=2, fontsize=8)
ax.set_xticks(x, minutes.astype(int))
ax.set(xlabel="Window end (min)", ylabel="Uploads per window",
       ylim=(0, counts.max() + 1))
ax.legend(loc="lower center", bbox_to_anchor=(0.5, 1), ncols=2)
fig.tight_layout()
save_pgf(fig, "figures/upload-bars.pgf")
plt.close(fig)
```

## Trends with a shared legend

Show individual window counts beside cumulative counts, using separate labeled axes for the two quantities. The final cumulative values should equal the source column totals.

```python
fig, axes = plt.subplots(1, 3, figsize=(6.8, 2.45),
                         gridspec_kw={"width_ratios": [1, 1, 0.62]})
for ax, values, title in zip(axes[:2], [counts, counts.cumsum(axis=1)],
                             ["Per window", "Cumulative"]):
    for i, name in enumerate(names):
        ax.plot(minutes, values[i], color=colors[i], label=name,
                marker=["s", "o"][i], linestyle=["--", "-"][i], markersize=4)
    ax.set(title=title, xlabel="Window end (min)", ylabel="Uploads",
           xticks=minutes, ylim=(0, values.max() * 1.12))
handles, labels = axes[0].get_legend_handles_labels()
axes[2].set_axis_off()
axes[2].legend(handles, labels, loc="center")
fig.tight_layout()
save_pgf(fig, "figures/upload-trends.pgf")
plt.close(fig)
```

## Annotated heatmap

Use a shared scale for both schedules. Place the first row at the top and the text at cell centers. With at most four uploads per window, five color bands cover all possible counts including zero.

```python
from matplotlib.colors import BoundaryNorm

fig, ax = plt.subplots(figsize=(5.6, 2.1))
scale = BoundaryNorm(np.arange(-0.5, 5), ncolors=5)
mesh = ax.pcolormesh(counts, cmap=plt.get_cmap("Blues", 5), norm=scale,
                     linewidth=0.5, edgecolors="white")
ax.set_xticks(np.arange(len(minutes)) + 0.5, minutes.astype(int))
ax.set_yticks(np.arange(len(names)) + 0.5, names)
ax.invert_yaxis()
ax.set_xlabel("Window end (min)")
for (row, col), value in np.ndenumerate(counts):
    ax.text(col + 0.5, row + 0.5, f"{value:.0f}",
            ha="center", va="center", color="white" if value >= 3 else "black")
fig.colorbar(mesh, ax=ax, ticks=np.arange(5), label="Uploads")
fig.tight_layout()
save_pgf(fig, "figures/upload-heatmap.pgf")
plt.close(fig)
```

For these data, the two schedules coincide at minute 60 and total 20 and 11 uploads, respectively. Check the compiled figure against its source values, paying particular attention to overlapping points, legend placement and row order. For polar plots, multi-metric panels or schematic illustrations, see the [template directory](demos.md).
