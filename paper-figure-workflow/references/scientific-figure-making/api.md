# Plotting API and conventions

Use the [shared PGF exporter](../../scripts/pgf_export.py) and Matplotlib's plotting methods directly. The templates keep project-specific data and layout choices in each [script](demos.md).

## Setup and output

- With the skill's `scripts/` directory on the Python import path, import `configure_pgf` and `save_pgf` from `pgf_export`. Call `configure_pgf()` before creating a figure. The [tutorials](tutorials.md) show how to locate the exporter from a working copy.
- Use `fig, ax = plt.subplots(figsize=(width, height))` for one plot. Matplotlib takes dimensions in inches. For a predictable grid shape, use `fig, grid = plt.subplots(rows, cols, squeeze=False)` and `axes = grid.ravel()` when iterating over all panels.
- Apply layout once the titles, tick labels and legends are in place. Use `save_pgf(fig, "figures/comparison.pgf")` for a named PGF fragment and `plt.close(fig)` when finished. The exporter creates parent directories and returns the output path. Choose distinct basenames for different panels or revisions.
- Use vector artists for a self-contained fragment. For example, draw a small matrix with `pcolormesh` and check for automatic rasterization of continuous colorbars. Set `bar.solids.set_rasterized(False)` on a colorbar returned by `bar = fig.colorbar(mesh, ax=ax)` when needed. See [rendering](../rendering.md) for how to include the resulting PGF in TeX.

## Data and chart calls

Check dimensions, category order, units and missing values before drawing. The following table describes input conventions for adapting the templates.

| Visual | Input and operation |
| --- | --- |
| Grouped bars | For `K` categories and `M` methods, arrange values as `(M, K)` with a label per method. Call `bars = ax.bar(x + offset, values[m], width, label=labels[m])` for each method. |
| Bar labels | Use `ax.bar_label(bars, fmt="%.2f", padding=3)` for a bar container. Choose precision per metric and leave space above the labels. |
| Trends | Pass matching one-dimensional arrays to `ax.plot(x, y, marker="o", label=name)`. Within each series apply the same ordering to coordinates, measurements and intervals. |
| Uncertainty | For `N` estimates, `ax.errorbar(x, y, yerr=errors)` accepts nonnegative distances with shape `(N,)` or lower and upper distances with shape `(2, N)`. For absolute bounds, use `ax.fill_between(x, lower, upper, alpha=0.15)`. |
| Heatmaps | For `R` rows and `C` columns, provide an `(R, C)` matrix and exactly `R` and `C` labels. Use `mesh = ax.pcolormesh(matrix, cmap="viridis")`, with cell centers offset by 0.5, and `fig.colorbar(mesh, ax=ax)`. Check the first row's orientation. |
| Scatter | Pass paired coordinates of equal length to `ax.scatter(x, y, s=12, alpha=0.7)`. Marker size `s` is area in points squared. Apply any filters to both arrays together. |
| Schematic | Use [Dispersion's sphere construction](../../scripts/figure_Dispersion/plot_idea.py) for geometric intuition. Keep equal axis scales when distance or angle carries meaning. |

## Palette

The following settings reproduce the Figures4Papers color family. Use the paper's existing assignments where available. Assign colors by entity before iterating through subplots so missing series do not shift the remaining colors.

```python
PALETTE = {
    "blue_main": "#0F4D92", "blue_secondary": "#3775BA",
    "green_1": "#DDF3DE", "green_2": "#AADCA9", "green_3": "#8BCF8B",
    "red_1": "#F6CFCB", "red_2": "#E9A6A1", "red_strong": "#B64342",
    "neutral": "#CFCECE", "highlight": "#FFD700",
    "teal": "#42949E", "violet": "#9A4D8E",
}
```

For a new series order, the upstream starting sequence is `blue_main`, `green_3`, `red_strong`, `teal`, `violet`, `neutral`. Check [contrast and encoding choices](design-theory.md) after typesetting.
