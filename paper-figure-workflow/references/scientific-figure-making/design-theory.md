# Design rationale for publication plots

## Size for the paper

Start with the manuscript's usable column or page width. A wide source canvas can hold several metrics and a legend, but every label and stroke shrinks when the figure is scaled. For example, a 24-point label on a 21-inch canvas becomes approximately 8 points at a printed width of 7 inches. Check the effective size of ticks, scientific-notation exponents, panel letters and legend text as well as axis labels. If the labels become too small, split panels into rows or reserve more page width.

The original comparison plots often start with a 24-point font and 3-point spines on oversized canvases. Compact plots tend toward 15–16 points and 2-point spines. Treat these as matched design proportions. For a plot drawn directly at final size, start with the paper's figure font and proportionally lighter strokes. Use the [PGF build instructions](../rendering.md) to check actual TeX labels.

## Establish visual hierarchy

- Give the key comparison the strongest contrast. The [Figures4Papers palette](api.md) uses deep blue for a focal method, related shades for variants, warm colors for alternatives and gray for references. Preserve the paper's existing assignments, even when a panel has fewer methods.
- Pair hue with a marker, dash or hatch. Small changes in opacity are hard to distinguish on paper. Use one high-contrast accent for a specific observation, and explain its meaning.
- For Cartesian plots, omit the top and right spines where they carry no information. Retain the right spine when it represents a second labeled scale. Use light grid lines only where they help readers compare values.
- Keep the order of methods, panel labels and legends stable. A frameless legend on a separate axis can save space across a row of panels. See [layout patterns](common-patterns.md).

## Match the encoding to the observation

**Bars and ablations.** Use bar length for quantities with a meaningful baseline. Group bars by the factor the reader should compare first. Distinguish paired variants with a shared hue and different hatch. For small differences around a high baseline, points with intervals can reveal the separation more clearly.

**Trends and radar charts.** A few curves per panel usually suffice. Use the actual observation coordinates when spacing conveys time or distance. In radar charts, state the normalization and direction of each spoke. Check that the axis order is shared across panels. Avoid using polygon area as an aggregate score.

**Heatmaps.** Use a sequential scale for counts or ordered magnitudes and a diverging scale with a meaningful center for signed changes. If columns use independent normalizations, disclose this and provide values or individual scales. Represent missing entries distinctly from zeros.

**Scatter and conceptual illustrations.** Muted, partially transparent points can reveal density. Reserve arrows and saturated lines for the specific relation being explained. Remove ticks only where coordinates have no quantitative meaning, and label conceptual illustrations as schematic.
