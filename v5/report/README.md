# Phase 5 paper

[When must agents with different goals learn the same facts?](../../paper_v5.md) · [PDF](../../paper_v5.pdf) · [Editable LaTeX](paper_v5.tex) · [Evidence and replay](evidence.md) · [Manuscript assessment](assessment.md)

## Rebuild

Edit the [Markdown paper](../../paper_v5.md). From the checkout root, run the following with Python 3.13, Pandoc 3.13 and Tectonic 0.17.0 on the path. Tectonic may download TeX packages on first use.

```sh
python v5/report/build.py
python v5/report/build.py --check
```

The first command regenerates `v5/report/paper_v5.tex` and `paper_v5.pdf`. The second compares fresh conversion with the checked-in TeX, including the sequence of nine formal claims, 22 numbered equations, two figures and five tables. It does not compare binary PDF bytes. Use `--pandoc PATH` to locate Pandoc or `--tex-only` to omit PDF compilation. To compile the edited TeX alone, run `tectonic --outdir ../.. paper_v5.tex` from this directory. A subsequent conversion replaces direct edits to TeX.

The [converter](build.py) and [template](preprint.tex) follow the project's [Phase 4 publication workflow](../../v4/report/README.md). Bibliography links are part of the text. The PDF resolves repository links at the [evidence and figure revision](https://github.com/TristanMiano/value_logic/tree/c0f4c01943ba281140cfe06c7611388318f4aa1f). It uses vector figures. GitHub uses the equivalent PNGs. Both sets are checked in.

## Reproduce the figures and tables

The [claim map](evidence.md) gives inputs, evidence types, original protocols and commands. Install NumPy, SciPy, Numba, Matplotlib and SymPy for the wider numerical replay. The following additional commands check the entropy margin in Appendix A, reproduce the exploratory representation comparison in Section 8 from the archived arrays and rebuild both figures.

```sh
python v5/notebook/P5-C005/category_bounds.py
python v5/notebook/P5-C004/teach_extra.py
python v5/report/figures.py
```

The [figure script](figures.py) solves (8) and evaluates the original [finite-horizon program](../notebook/P5-C005/marker_finite.py). Recompile after regenerating figures. The paper build itself needs neither the training data nor a numerical Python environment.

## Publication checks

The December 14 build used Python 3.13.14 on Windows. Tectonic printed a local Fontconfig configuration warning. The compiled file contained all 23 font resources, with no missing characters, unresolved references or overfull boxes reported. Rendered pages were inspected, and the PDF and Markdown had the same 66 distinct link destinations after resolving repository links. For the scope and aim-balance review, see the [assessment](assessment.md).
