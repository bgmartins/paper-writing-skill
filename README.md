# Paper and Figure Workflow

A Codex-first Agent Skill for writing research papers and drawing editable figures. It uses the same evidence to shape the manuscript and Figure 1, so a reader can see the paper's main contribution early. It also works for a single figure, a graphical abstract, a methods schematic, or a results plot.

The skill combines manuscript drafting and claim calibration from Best-Paper-Writing-Skill, role-based precedent search from Fig1 Atlas, and a reproducible TikZ / PGFPlots workflow inspired by tikz-scientific-figures. The archive contains one skill folder, an offline sample of 24 annotated papers across eight figure roles, and an editable example that builds a manuscript with two figures. See [upstream sources and licenses](paper-figure-workflow/NOTICE.md).

The [author style profile](paper-figure-workflow/references/author-style.md) sets defaults for academic prose, section structure, terminology, citations, tables, and figures. The skill applies it when drafting or revising. Edit the profile to customize those defaults for another author.

![Example Figure 1. A fixed sampling interval feeds a conditional upload rule. The right panel shows the upload count in a synthetic trace.](examples/figure1-preview.png)

## Use from a GitHub URL without installing

In a Codex or Claude session that can read GitHub, paste this prompt. Replace `OWNER/REPO` with the published repository and `REF` with its branch, tag, or commit SHA. A SHA keeps the instructions and supporting files on the same revision.

```text
Use the instructions at this GitHub URL for this task only:
https://github.com/OWNER/REPO/blob/REF/paper-figure-workflow/SKILL.md

Read that file first. Resolve its references and assets relative to the skill
folder at the same ref. Use temporary files if needed and leave my skill
directories as they are.

My manuscript or notes: [attach them, paste them, or give their workspace paths]
My results, data, and venue template: [attach them or give their paths]
Task: Revise the abstract and draft an editable Figure 1 that explains the main
contribution. Provide its caption and identify any evidence still needed.
```

For figure-only work, replace the task with a specific comparison, schematic, or plot. A session with repository access can read the files through its GitHub tools or fetch a temporary copy. A browser-only session can read the Markdown and draft source in chat. If the session cannot reach GitHub, attach the skill folder as a ZIP or attach `SKILL.md` and the relevant references to the conversation. Compiling a figure requires a session with the necessary rendering tools.

## Install in Codex

Copy the whole [`paper-figure-workflow/`](paper-figure-workflow/) skill folder from this repository or extracted archive.

| Scope | Destination for the skill folder |
| --- | --- |
| Current project | `.agents/skills/paper-figure-workflow/` at the project root |
| All local projects | `~/.agents/skills/paper-figure-workflow/` |

Open Codex in the project, select the skill where your client offers a picker, or use the following prompt in Codex CLI or the IDE extension. If the skill does not appear, restart the client. [OpenAI's Codex skill guide](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills)

```text
Use $paper-figure-workflow to draft the introduction from notes.md and build
an editable Figure 1 that explains the paper's central claim.
```

After publication, you can also ask Codex to use `$skill-installer` with the GitHub URL of the skill folder, for example `https://github.com/OWNER/REPO/tree/REF/paper-figure-workflow`.

## Install in Claude

**Claude Code.** Copy the same skill folder to `.claude/skills/paper-figure-workflow/` in your project or `~/.claude/skills/paper-figure-workflow/` for all local projects. Start a session in the project and invoke it with `/paper-figure-workflow` followed by your request. [Claude Code skill guide](https://code.claude.com/docs/en/skills)

**Claude with custom skills.** From the repository root, create a ZIP that contains the skill folder as its top-level directory.

```bash
zip -r claude-paper-figure-workflow.zip paper-figure-workflow
```

Enable code execution if required by your settings. In **Customize → Skills → + → Create skill → Upload a skill**, upload the skill-only ZIP, enable it, and ask Claude to use Paper and Figure Workflow. [Claude custom skill packaging and upload](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills)

## Try the included example

The example uses deliberately synthetic telemetry. It shows how one claim carries through the abstract, Figure 1, caption, and a supporting PGFPlots figure. The [example brief](paper-figure-workflow/assets/example-paper/brief.md) documents the evidence and figure choices. For writing or figure planning, no additional software is required. Offline atlas search uses Python 3.9 or later and its standard library.

Run from the repository root to build the sample. Use a TeX distribution with `standalone`, PGF/TikZ, and PGFPlots. Poppler's `pdftoppm` is optional for previews.

```bash
cd paper-figure-workflow/assets/example-paper
pdflatex -halt-on-error -interaction=nonstopmode figure1.tex
pdflatex -halt-on-error -interaction=nonstopmode figure2.tex
latexmk -pdf -halt-on-error main.tex
```

Open `main.pdf` to see both figures in context. If `latexmk` is unavailable, run `pdflatex -halt-on-error -interaction=nonstopmode main.tex` twice to resolve cross-references. Edit the figure `.tex` files, the shared style, or the CSV to adapt the example.

## Publish this project on GitHub

1. Extract the ZIP and open the folder that contains `README.md`.
2. Choose an owner, name, and visibility, then create an empty repository. Leave the README, .gitignore, and license options unset. [New repository](https://github.com/new) · [GitHub's repository creation guide](https://docs.github.com/en/repositories/creating-and-managing-repositories/creating-a-new-repository)
3. On the new repository's page, choose **uploading an existing file** in Quick setup, or **Add file → Upload files** if a file list is already present. Drag the extracted contents into the upload area. Include `README.md`, `.gitignore`, `paper-figure-workflow/`, and `examples/` at the repository root. If your file manager hides `.gitignore`, reveal hidden files before selecting it. [GitHub's file upload guide](https://docs.github.com/en/repositories/working-with-files/managing-files/adding-a-file-to-a-repository#adding-a-file-to-a-repository-on-github)
4. Enter a commit message such as `Add Paper and Figure Workflow` and commit the upload. Check that the README renders and `paper-figure-workflow/SKILL.md` opens from the file list. Then use your repository URL in the prompt above.
