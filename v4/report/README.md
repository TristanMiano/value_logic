# Reading and building the phase-four paper

[Judging Judgment](../../paper_v4.md) · [PDF](../../paper_v4.pdf) · [Original questions and their answers](evidence.md#where-the-original-research-questions-are-answered) · [Claim-by-claim evidence](evidence.md) · [Independent mathematical and editorial review](review.md) · [First revision](revision.md) · [Second revision, taxonomy and audit](grounding_revision.md)

Edit the root Markdown manuscript. Its protected inline math and fenced display equations render on GitHub. The generated [LaTeX manuscript](paper_v4.tex) uses the [single-column preprint template](preprint.tex) and the vector figures for [ordered soil tests](cuts.pdf) and [candidate wirings](rings.pdf). The PDF resolves research and essay links to a pinned revision containing the claim crosswalk so a downloaded copy can be used on its own. The two editions share the scientific prose, equations, captions and references.

## Build

From the checkout root, with Python 3, Pandoc 3.13 and Tectonic 0.17.0 on the executable path, run

```sh
python v4/report/build.py
python v4/report/build.py --check
```

Use `--pandoc PATH` for a locally installed Pandoc executable, or `--tex-only` to regenerate the editable source. Tectonic obtains TeX packages on its first run. With the provided LaTeX and figures, `tectonic --outdir ../.. paper_v4.tex` from this directory also compiles the paper. The build checks for overflow, missing glyphs and unresolved references.

## Reproduce the figures and examples

The workshop replay uses Python 3.13 and NumPy 2.2.5. Figure regeneration also uses Matplotlib 3.10.3. Both figure formats are included.

```sh
python v4/report/cuts.py
python v4/report/workshop.py
python v4/report/workshop.py --figure
python v4/reviews/m4_delivery.py
python v4/notebook/P4-R8-C001/excellence_limits.py
python v4/notebook/P4-R8-C001/pell_short_dialogue.py
```

The first command draws both orders of the four soil conditions in Figure 1. The workshop replay checks all 4,410 combinations of practice and outside input at three complementary strike pairs, and enumerates the 2,520 marked wirings. For additional datasets, populations and pre-existing checkers, use the [evidence crosswalk](evidence.md) and the [W8 reproduction guide](../notebook/P4-R8-C001/reproduce.md). The [manuscript guidance](../../v3/report/guide/) and pinned extraction and synthesis prompts listed in the crosswalk describe how the evidence was assembled.

For the Section 8 table, run `python v4/notebook/P4-R9-C001/patterns.py` and `python v4/notebook/P4-R9-C001/pattern_edits.py`. They enumerate the designs and their allowed editing paths. The signed-team counts use `python v4/notebook/P4-R9-C002/orientations.py`.

For Tables 2 and 3, use a checkout of the [companion project at the paper’s source revision](https://github.com/TristanMiano/policy_value_isomorph/tree/29507dd72a325b0ebb82159333ceaf1acc6f4efe). Run `python v4/report/teaching_rewards.py PATH/TO/policy_value_isomorph/experiments` with NumPy and SciPy. The script reads the archived Checkpoint J fits and the three games’ group records directly, including their ZIP files. It reports gains in earned-prize units and simultaneous 95% paired intervals within each table’s comparisons.
