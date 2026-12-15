# Figure planning

## Pick Figure 1's role

Start from the manuscript's lead claim. Use Figure 1 to make that claim understandable to a reader entering the paper. Combine complementary panels when each advances the same takeaway. For a graphical abstract, honor the venue's separate dimensions, text, and placement requirements.

| Role | Reason to use it | Layout starting point |
| --- | --- | --- |
| `pipeline` | The sequence or dependency between stages explains the contribution. | Map inputs through the decisive steps to outputs. Use a branch for parallel or conditional work. |
| `prior-vs-ours` | A change in mechanism, assumption, cost, or capability explains the advance. | Align comparable old and new steps. Mark where the paths diverge. |
| `before-after` | The same input or controlled condition yields a meaningful visible difference. | Match the crop, ordering, scale, and display settings across columns. |
| `teaser-result` | A verified headline measurement or qualitative outcome carries the thesis. | Give the result the most space. Add only the context needed to interpret it. |
| `problem-setup` | Readers need to see the task, failure mode, or evaluation setup before the method makes sense. | Annotate one representative input, ambiguity, test case, or prediction target. |
| `concept` | The main insight is best understood as an interaction, geometry, or theoretical relationship. | Show the essential relation with simple shapes and label illustrative content. |
| `overview-framework` | The contribution is a system, dataset, or benchmark whose components matter together. | Give components a hierarchy and show their relations or task coverage. |
| `analysis-finding` | The contribution is an observed trend, regime, or controlled empirical finding. | Use the plot that exposes the pattern and annotate the decisive region. |

A small comparison inset can support a pipeline without making comparison the primary role. Use a result teaser for a demonstrated advantage and an analysis figure for a phenomenon the paper investigates. If the result panel cannot be backed by available data, a mechanism or problem setup can carry Figure 1 while the result remains pending.

## Find precedents by argument

The [offline sample](atlas-sample.jsonl) has three Fig1 Atlas examples for each primary role. With Python 3.9 or later, substitute the actual skill-folder path.

```bash
python3 paper-figure-workflow/scripts/atlas.py --role prior-vs-ours --tags efficiency,distillation --limit 5
python3 paper-figure-workflow/scripts/atlas.py --role prior-vs-ours --limit 5
python3 paper-figure-workflow/scripts/atlas.py --query "token correction" --limit 5
```

Search by role with topic terms, then by role alone to uncover useful structures from other topics. Run a topic-only query when a promising precedent may have a different role. The optional `--index PATH` accepts a local copy of the upstream [JSON Lines index](https://github.com/pengzhangzhi/Fig1-Atlas/blob/main/data/index.jsonl) or a JSON array with the same fields. The script runs offline and prints only selected matches. Without Python, read the sample or browse the [Fig1 Atlas site](https://pengzhangzhi.github.io/Fig1-Atlas/).

Treat atlas annotations as leads. Inspect the original figure when accessible and check the paper before repeating a claim from an annotation. If only a text description is available, say what was inspected. When proposing options, give each paper's link, its role, concrete panels for the author's work, and the tradeoff. Use structural ideas to draw original artwork and credit the source paper when a specific layout is adapted.

## Plan the rest of the figures

Give each figure a sentence-level purpose. Use a method figure for the detailed mechanism that would overload Figure 1. Use results figures for comparisons, qualitative examples, uncertainties, and ablations that answer distinct questions. Use a table when exact lookup matters and a plot when shape, separation, or a trend matters. Label a schematic as illustrative, and label missing evidence as pending. Do not populate a scientific panel with guessed measurements, sample images, or statistical significance.

For a quantitative panel in Figure 1 or a later figure, choose the visual comparison before the plotting tool. Use the [Figures4Papers templates](scientific-figure-making/demos.md) for examples of grouped comparisons, learning curves, annotated heatmaps, and other Matplotlib layouts. Check that the selected axes, scales, and summary statistics suit the paper's data. Replace every example value and label before presenting a panel as evidence.

Write a first-pass caption before drawing. Follow its takeaway with panel order and enough conditions to interpret the visual, including any units, error bars, sample size, or crops that affect the interpretation. Match symbols and colors to the manuscript and other figures.
