# Figures4Papers template directory

Choose a script by the comparison or relationship it shows. Reading the data definitions first reveals which labels, shapes, units, limits and summary statistics need to change. The included values and generated samples belong to the examples. Use the manuscript's evidence for publication plots.

| Project | Templates and uses |
| --- | --- |
| Brainteaser | [Composition breakdown](../../scripts/figure_Brainteaser/plot_brute_force.py), [category](../../scripts/figure_Brainteaser/plot_correctness_by_category.py) and [subcategory](../../scripts/figure_Brainteaser/plot_correctness_by_subcategory.py) comparisons, [rewriting](../../scripts/figure_Brainteaser/plot_rewriting.py) and [self-correction](../../scripts/figure_Brainteaser/plot_selfcorrection_math.py) panels |
| CellSpliceNet | [Annotated comparisons](../../scripts/figure_CellSpliceNet/plot_comparison.py) and [paired ablations with a reference line](../../scripts/figure_CellSpliceNet/plot_ablation.py) |
| Cflows | [Ablations with error bars](../../scripts/figure_Cflows/plot_comparison_Ablation.py), [dataset panels](../../scripts/figure_Cflows/plot_comparison_GeneRegulatory.py), [trajectory metrics](../../scripts/figure_Cflows/plot_comparison_Trajectory.py) and a [diffusion matrix with a Swiss roll](../../scripts/figure_Cflows/diffusion_swiss_roll.py) |
| Dispersion | [Shaded sphere and point samples](../../scripts/figure_Dispersion/plot_idea.py) and [geometric comparisons](../../scripts/figure_Dispersion/plot_illustration.py) |
| ImmunoStruct | [Vertical and horizontal metric bars](../../scripts/figure_ImmunoStruct/plot_bars.py) with [sibling data definitions](../../scripts/figure_ImmunoStruct/raw_data.py) |
| MACL | [Retention overview](../../scripts/figure_MACL/plot_overview.py) built from three scenario scripts, each with its own learning curves and aggregate comparisons for [question answering](../../scripts/figure_MACL/plot_exp_qa.py), [subdisciplines](../../scripts/figure_MACL/plot_exp_sub.py) and [heterogeneous tasks](../../scripts/figure_MACL/plot_exp_task.py) |
| RNAGenScape | [Throughput and annotated heatmaps](../../scripts/figure_RNAGenScape/plot_comparison.py), [throughput with error bars](../../scripts/figure_RNAGenScape/plot_comparison_speed.py), [sweep curves](../../scripts/figure_RNAGenScape/plot_sweep.py) and manifold illustrations [with](../../scripts/figure_RNAGenScape/plot_hole_manifold.py) or [without holes](../../scripts/figure_RNAGenScape/plot_manifold.py) |
| VIGIL | [Radar comparison](../../scripts/figure_VIGIL/plot_comparison_radar.py), [post-training trends](../../scripts/figure_VIGIL/plot_posttraining.py), [ablation panels](../../scripts/figure_VIGIL/plot_ablation.py) and [distribution and manifold concepts](../../scripts/figure_VIGIL/plot_concept.py) |
| Ophthalmology review | [Monthly trends with event annotations](../../scripts/figure_ophthal_review/plot_trend.py) and [annotated count matrix](../../scripts/figure_ophthal_review/plot_composition.py) |

Keep the sibling files together for ImmunoStruct and the MACL overview. Use the [tutorials](tutorials.md) for adaptation steps and [rendering guide](../rendering.md) for dependencies, the shared PGF exporter and the manuscript build.
