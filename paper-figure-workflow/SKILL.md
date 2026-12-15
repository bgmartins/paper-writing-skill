---
name: paper-figure-workflow
description: Draft or revise research papers around supported claims and design Figure 1, graphical abstracts, method diagrams, and results figures. Use when a manuscript and its figures need to tell the same story, or when asked to plan, draw, or update an editable scientific figure, including Matplotlib plots exported as PGF for TikZ.
---

# Paper and figure workflow

Use the author's draft, notes, results, figures, bibliography, and venue template as the source of truth. Work in the requested scope. For a figure-only task, use the relevant manuscript context and skip writing new sections. For a manuscript-only task, change figures only where requested. For a full paper, plan Figure 1 alongside the abstract and introduction so they make the same central claim.

Read the [author style profile](references/author-style.md) before drafting or revising manuscript prose, captions, tables, or figures. Apply the relevant preferences during drafting and review, with the current request and venue requirements taking precedence.

1. **Map the evidence.** Identify the gap or question, the main contribution, the evidence and its scope, and the strongest wording the evidence supports. Map each major claim to a source, figure or table. Distinguish observed results, schematic explanations, and planned work. Preserve the author's terminology, data, and verified citations. Mark missing evidence with specific author-facing TODOs. Put qualifiers where readers need them to interpret a claim.
2. **Choose what Figure 1 should explain.** Identify the one sentence a reader should take away. Choose a visual structure suited to the claim and available material. Use supporting panels for the problem, mechanism, or observed result only where they help explain that sentence. Put secondary evidence in later figures, tables, or the supplement. Use the role-based atlas when concrete precedents would help. If the user asks for options, return a short shortlist with a recommendation. If the user asks for a draft, choose a layout and proceed.
3. **Draft from the map.** For manuscript work, state the gap concretely and connect the method or finding to its evidence. For figure work, design at the venue's final size. Make the caption's first sentence carry the takeaway. Keep wording, units, panel labels, and result values consistent across the figure, caption, and manuscript. Use author-provided results or calculations traceable to them. When results are missing, build the supported schematic or leave a labeled placeholder for the exact data needed.
4. **Build and verify.** Preserve the project's established format and editable figure source. Use standalone TikZ for schematics and PGFPlots for straightforward data tables. For Matplotlib plots, follow [scientific figure making](references/scientific-figure-making/index.md) to adapt a template to the author's data and export a PGF fragment for the manuscript's `tikzpicture`. Build the figure and manuscript with the available tools and inspect at the expected print size. If the venue or template is unknown, choose a working width and report it. If rendering is unavailable, deliver the source and identify the unperformed check. Audit caption-to-panel references, numerical values, citation keys, and Figure 1 placement in the actual manuscript.
5. **Deliver.** Provide the requested manuscript edits, figure sources, caption, and rendered assets when available. Include unresolved author decisions and reproduction commands where useful. For figure planning, provide figure, intended placement, claim, panels, evidence needed, status, and caption takeaway.

## References

- [Manuscript](references/manuscript.md) for intake, paper types, claim calibration, section drafting, and LaTeX integration.
- [Figure planning](references/figure-planning.md) for choosing a Figure 1 role, searching by argument, mapping panels, and developing supporting figures.
- [Scientific figure making](references/scientific-figure-making/index.md) for the Figures4Papers [template directory](references/scientific-figure-making/demos.md), [tutorials](references/scientific-figure-making/tutorials.md), [plotting API](references/scientific-figure-making/api.md), [layout patterns](references/scientific-figure-making/common-patterns.md), and [design rationale](references/scientific-figure-making/design-theory.md).
- [Rendering](references/rendering.md) for standalone TikZ builds, Python-to-PGF export, LaTeX inclusion, accessibility, and visual QA.
