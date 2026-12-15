# Manuscript

## Intake and claim map

Use the material available for the requested sections. An existing draft is a starting point for the story and a record of author claims. Check uncertain claims against the underlying evidence when it is available. If essential facts are missing, continue with supported material. Collect any questions that would change the scientific content in one short list.

For each central claim, record the scope or condition, evidence location, defensible wording, and destination in the paper. For example, a comparison supported by one benchmark belongs in the text with its benchmark and evaluation protocol. A suspected mechanism requires its own test before presenting it as an explanation. The closest-work distinction needs a verified source and a specific difference in mechanism, assumption, scope, or cost. When a citation is unknown, leave an author TODO and preserve the bibliography keys already in use.

Use the paper's main contribution to shape the argument.

| Contribution | Argument to develop |
| --- | --- |
| Improved method or new capability | Identify the prior limitation and the condition where it matters. Explain the observation that makes the proposed approach possible, the design that follows, and the comparison that supports it. |
| Empirical trend or re-examination | State the question or prior expectation, the sweep or controls that make the test informative, the pattern observed, and where that pattern holds. |
| Mechanism or theory | Motivate the phenomenon or formal problem. Specify assumptions, give the explanatory mechanism or main result, and distinguish proof, illustration, and empirical test. |
| Dataset, benchmark, or platform | Explain the missing evaluation or capability, the design and coverage, and the evaluation or finding the resource enables. |
| Measurement or instrumentation | State the measurement tradeoff, the sensing principle, the validation method, and the demonstrated operating range. |

## Draft or revise sections

- **Title and abstract.** Name the problem and distinctive contribution in the title. In the abstract, establish the task and specific gap, explain the operative idea, and give the main result and scope. Use one or two headline quantities where they materially support the central claim. If analysis is pending, write an appropriately scoped draft and identify what evidence the abstract still needs.
- **Introduction.** Move from the concrete problem through relevant prior work to the gap and why it persists. Explain the insight before listing components. Use the closest-work comparison to clarify what has changed. Close with the supported contributions or finding. Give each paragraph one job. When Figure 1 appears early, refer to what the reader should notice.
- **Method.** Introduce the inputs, outputs, and assumptions that the reader needs. For each important component, explain why it is there, how it operates, and what property follows. Keep symbols stable between equations, figures, and prose. Write equations only for specified mechanisms.
- **Experiments and results.** Tie each comparison, ablation, or sensitivity check to a claim. Record metrics, units, baselines, splits, conditions, uncertainty, and sample sizes when relevant. State the finding before describing detailed table entries. Distinguish a measurement from an interpretation and handle mixed results and limitations where they affect the conclusion.
- **Other sections.** Use the venue's conventions for related work, discussion, limitations, and supplementary material. Cite identified sources. Keep limitations and conditions visible when omitting them would overstate the result.

For substantive rewrites, preserve the author's voice and supply a short change note if it helps the author review decisions. Remove duplicated claims and generic background before cutting definitions or evidence.

## Integrate with the manuscript

Keep the template, bibliography workflow, float rules, and project paths already in use. In LaTeX, give each figure a stable label, put it after the caption, and reference it by label. Use the class's supported teaser or full-width placement when appropriate. Inspect the built PDF for actual float order, placement, and legibility. In Markdown, use project-relative paths and include descriptive alt text. Prefer venue requirements when they prescribe the first figure's placement, format, or caption.

For Matplotlib panels, follow the [PGF inclusion example](rendering.md#export-a-matplotlib-plot-for-tikz). Keep the caption and label in the manuscript. Regenerate the fragment whenever the analysis changes and check the values in the abstract, body, tables, and caption against the new plot.
