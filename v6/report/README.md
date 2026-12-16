# Are judgments made of judgments?

[Read on GitHub](../../paper_v6.md) · [PDF](../../paper_v6.pdf) · [Claim and experiment crosswalk](evidence.md) · [Editable LaTeX](paper_v6.tex)

## Rebuild the paper

From the checkout root, with Python 3, Pandoc and Tectonic on the path, run

```sh
python v6/report/build.py
python v6/report/build.py --check
python v3/checks/math_markdown.py
```

Edit [paper_v6.md](../../paper_v6.md) first. The build uses the [preprint template](preprint.tex) adapted from [Phase 5](../../v5/report/preprint.tex). It converts GitHub inline math and fenced math, formats the five numbered claims, eight tables and three illustrations, checks equation numbering, writes the TeX and compiles the PDF. Tectonic may fetch packages on first use. The build rejects missing glyphs, unresolved references and overflowing boxes. The `--check` option compares the Markdown conversion with the tracked TeX, without compiling. Use `--tex-only` to regenerate just the TeX. The PDF links to a fixed snapshot of the underlying evidence. The GitHub edition follows the files in the checkout. The tested versions were Python 3.13.14, Pandoc 3.13 and Tectonic 0.17.0.

The prebuilt figure pairs are sufficient to compile. To redraw them, run `python v6/report/figures.py` before building. The tested environment included NumPy 2.2.5, SciPy 1.15.3, Matplotlib 3.10.3 and PyTorch 2.8.0 CPU. Figure 1 uses the pricing law, Figure 2 reads [reuse.csv](reuse.csv) and Figure 3 replays a [saved player](../notebook/P6-C004/replay.py). The [evidence crosswalk](evidence.md) gives the input directories for [extract.py](extract.py), steps to recover the table entries and links to the original protocols. No retraining is needed to rebuild either edition.

## Review a revision

For an optional live check after pushing, use Python Playwright with a Chromium browser. With Edge installed, run `python v6/report/github_check.py --channel msedge` from the root. Omit the channel for Playwright Chromium. Supply `--screens DIR` to save display screenshots outside the checkout. This compares the formulas at the published commit with the corresponding Git source. It depends on the current GitHub MathML markup and intentionally checks this edition's table sizes and ending. If the site changes, inspect the page directly and update the selectors as needed.

Keep the equation number in the expression on GitHub. Native TeX tags can pass the syntax checks and still stack symbols vertically in a browser. The build restores native tags in the PDF.

Inspect each rendered page, including the captions and table headings. Compare the source links, all equations and the end of Appendix C. In addition to the local math check, open the published revision on GitHub. Scroll through the full document to load expressions and figures, and check for unrendered delimiters, math errors and missing sections. The repository checker tests portable source syntax, while a live check exercises GitHub's current renderer.
