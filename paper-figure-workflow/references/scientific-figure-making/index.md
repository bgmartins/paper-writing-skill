# Scientific figure making with Matplotlib

Use this part of the paper workflow for publication plots in Python, including grouped comparisons, learning curves, scatter plots, heatmaps and composite figures. The templates adapt Chen Liu's [Figures4Papers](https://github.com/ChenLiu-1996/figures4papers) to export PGF for LaTeX. See the [source and license notice](../../NOTICE.md).

1. Use [figure planning](../figure-planning.md) to identify the claim, evidence and intended placement. When a method schematic or a small data table fits the existing TikZ or PGFPlots project, follow [rendering](../rendering.md) for that route.
2. Select a [template](demos.md) by visual task. Work on a copy in the manuscript project. Replace the example data, method names, annotations, axis limits, units and calculations with the authors' own. Keep unresolved measurements out of plotted results.
3. Match the venue and the [author style profile](../author-style.md). Carry the same visual encoding from Figure 1 to comparable later panels. Use the template's defaults where the paper leaves choices open.
4. Generate the PGF, include it inside the paper's `tikzpicture` and inspect the compiled result at publication size. Deliver the editable Python source, inputs, generated files and reproduction command alongside the caption. See [rendering and checks](../rendering.md) for the export setup and LaTeX example.

Open only the references needed for the task.

| Need | Reference |
| --- | --- |
| Find the script for a specific plot or panel | [Template directory](demos.md) |
| Adapt grouped bars, a multi-panel trend or a heatmap | [Tutorials](tutorials.md) |
| Check data shapes, Matplotlib calls and color values | [Plotting API](api.md) |
| Arrange legends, bars, labels and axes | [Common patterns](common-patterns.md) |
| Set typography, hierarchy, contrast and print dimensions | [Design rationale](design-theory.md) |
