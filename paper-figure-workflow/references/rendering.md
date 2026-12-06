# Rendering and checking scientific figures

## Choose a source format

Keep existing source in its established format. TikZ suits diagrams with precise labels, equations, geometry, circuits, and printable typography. PGFPlots suits plots that can be rebuilt from modest CSV or TSV files. Use the project's plotting library when it already owns the analysis or when a data-heavy plot renders poorly in TeX. Use files or specimens approved for the manuscript when annotating photographs, microscopy, or other measured images. Deliver the editable source and upstream data, code, or image paths needed to regenerate the figure.

| Figure | Construction guidance |
| --- | --- |
| Method or system diagram | Use reusable node styles and explicit anchors. Group components that belong to one stage. Distinguish paths such as training and inference with a label or line style. |
| Quantitative plot | Use points and intervals for estimates, connected lines for ordered observations, and a common color scale for comparable heatmaps. Read measured values from the analysis output. |
| Technical schematic | Use domain notation for elements such as circuit components, directed forces, geometric angles, and mathematical mappings. Give line types and symbols consistent meaning. |
| Measured image or qualitative comparison | Keep the image as a separate asset. Put labels and scale bars in an editable overlay. Apply the same crop and display settings when those settings affect comparison. |

## Build a standalone TikZ figure

Start from [the example sources](../assets/example-paper/). Copy the relevant `.tex` file, shared `figure-style.tex`, and the data it reads into the manuscript's figure-source directory. Keep palette, dimensions, and other commonly edited settings near the top. Add specialist packages such as `circuitikz` only for figures that use them. Prefer a simple package set supported by the target TeX installation.

Run the engine from the source directory so relative imports resolve. For example, with TeX Live or MiKTeX and the `standalone`, PGF/TikZ, and PGFPlots packages available:

```bash
pdflatex -halt-on-error -interaction=nonstopmode figure1.tex
pdftoppm -r 180 -png -singlefile figure1.pdf figure1-preview
```

Include the vector PDF in the manuscript through `graphicx`, or use the existing project build convention. Preserve meaningful column widths and set type at final print size. Use `latexmk -pdf -halt-on-error main.tex` or the existing manuscript build command for references and bibliography. If vector SVG is needed, export from the verified PDF using an available converter and inspect type, clipping, and alignment. When free-form SVG edits are requested, keep the former source and state which file is authoritative for further edits.

If compilation fails, locate the first error in the `.log`. Check the working directory for missing relative inputs and check the package or `\usetikzlibrary` declaration for unrecognized commands. A PDF left by an earlier build does not verify the current source.

## Plot and diagram review

- Read the data files and verify units, transformations, aggregation, and missing values. Use matched scales for comparisons unless a documented reason requires different scales. For log axes, check the domain and label the transformation. Explain uncertainty and sample counts in the caption or nearby methods where needed.
- Use color, marker shape, line style, or direct labels to distinguish series. Check legibility in grayscale and at the final manuscript width. Keep labels readable and panel order unambiguous. Use arrows for actual relationships or direction.
- Inspect the compiled figure and manuscript for clipping, overflow, ambiguous connections, contrast, legend placement, font embedding where required, and caption consistency. Confirm that embedded bitmaps have sufficient resolution and that text or linework remains vector when the venue requires it. State whether each applicable check ran.
