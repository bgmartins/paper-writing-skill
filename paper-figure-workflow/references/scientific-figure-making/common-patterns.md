# Layout and comparison patterns

## Multi-metric panels

Give each metric with distinct units its own axis. For three or four metrics, try a row with an aspect ratio around 3:1 or 4:1, then verify the [printed dimensions](design-theory.md). Share axes only for comparable scales and label differences in transformations, direction or units. A compact two-row grid can keep labels legible in a narrow column.

## Dedicated legend panel

Reserve the last axis for a common legend when placing it over the data would obscure a result. The following pattern assumes a flat array of axes with the last one reserved. It collects labels across all data panels, preserving their first appearance.

```python
entries = {}
for ax in axes[:-1]:
    handles, labels = ax.get_legend_handles_labels()
    for handle, label in zip(handles, labels):
        entries.setdefault(label, handle)
axes[-1].set_axis_off()
axes[-1].legend(list(entries.values()), list(entries), loc="center", frameon=False)
```

Check that each label always denotes the same visual encoding. Hide categorical ticks with `ax.set_xticks([])` only if a legend or direct labels identify every bar unambiguously. Keep group labels when they carry an additional dimension such as dataset or task.

## Print-safe comparisons

- Give pale bars a visible edge. Use `hatch="//"` or a contrasting pattern for paired variants that share a color. For partially transparent ablation bars, add explicit component labels.
- Place value labels above the uncertainty caps or inside sufficiently tall bars. Match the manuscript's precision and use dark text on light fills and light text on dark fills. Check negative values, ties and values close to the axis limits.
- For a reference line, name its source and condition. Compute displayed differences from the corresponding observations before rounding. Check the direction of change for lower-is-better metrics.

## Axis limits and uncertainty

Default to a zero baseline for linear bar charts. For points and curves, set limits from the extrema of all visible observations and intervals, with headroom for annotations. Handle constant series with a nonzero margin. With a log scale, check positivity and distinguish missing or zero values in the caption or panel. If the scale changes between panels, label the difference.

Use `yerr`, `xerr` or `fill_between` only with observed or defensibly computed uncertainty. Identify the interval type, aggregation unit and sample size when known. Distinguish an interval around a mean from a spread across tasks. See the [plotting API](api.md) for array shapes.
