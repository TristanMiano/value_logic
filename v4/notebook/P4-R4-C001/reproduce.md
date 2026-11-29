# Reproduce the W4 results

Run the following commands from the repository root. The checker for each table or theorem is linked where the result is stated. The [assessment](assessment.md) identifies the principal results and the [subject index](../../results/README.md#w4-reflection-and-recursive-value) covers the full portfolio.

The research runs used Python 3.13.14, NumPy 2.2.5, pandas 2.3.3, SciPy 1.15.3, SymPy 1.14.0, Numba 0.61.2 and PyYAML 6.0.2. The two Lean files use the standard library shipped with Lean 4.35.0. Create an environment with those Python packages to reproduce the recorded versions. The empirical scripts download the authors' original data on first use and verify their digests or the source-specific binding documented in the script. They cache source files outside the checkout. Project records contain aggregate results; execution does not require identifying participants.

```sh
python v4/notebook/P4-R4-C001/select_a_pair.py
python v4/notebook/P4-R4-C001/orient_a_checker.py
python v4/notebook/P4-R4-C001/parity_evidence.py
python v4/notebook/P4-R4-C001/private_verification.py
python v4/notebook/P4-R4-C001/choosing_gold.py
python v4/notebook/P4-R4-C001/valuing_a_successor.py
python v4/notebook/P4-R4-C001/signed_successors.py
lean v4/notebook/P4-R4-C001/Reflection.lean
lean v4/notebook/P4-R4-C001/Docket.lean
```

| To check | Additional entry points in this directory |
|---|---|
| A voluntarily amended word, its resource cost and late repair | [amendment.py](amendment.py), [private challenge](private_challenge.py), [surprise change](surprise_change.py), [late warning](late_warning.py) |
| Circular evaluation and human networks | [recursive evaluator and rational bounds](recursive_judge.py), [simultaneous games](peer_circles.py), [actual third reading](real_third.py) |
| Different evidence for the same current action | [archival game stress test](search_a_pair.py), [restricted and full interrogation](stronger_questions.py), [changing checker](changing_a_checker.py), [founding weights](founding_a_check.py), [small registers](memory_of_a_checker.py), [paired publication](paired_publication.py) |
| Buying and reusing real human judgments | [sparse data and held-out reader choice](sparse_readers.py), [ten controls versus ordinary checks](check_the_checker.py), [limited archive budget](buy_overlap.py), [bird certification](docket_certificates.py), [changing the gate](editing_a_gate.py) |
| Values and later authority | [real-effort menus](buy_authority.py), [forecast transition graph](reflection_receipts.py), [later forecasts](later_forecasts.py), [costed second opinion](buy_a_second_forecast.py), [prospective rule selection](select_a_forecast_policy.py), [value round trips](value_roundtrips.py) |

The paper or deposit for each empirical table is linked from its [result statement](../../results/README.md#w4-reflection-and-recursive-value). The sources include the TESS file-drawer survey, the Almaatouq group-estimation panel, the Bluebirds and CIFAR-10H labels, the Good Judgment Project forecasts, the curiosity studies, and the longitudinal real-effort study. Brier losses, classification accuracy, dollars from priced menus and fees assigned in a replay have different units. The source-specific programs print the comparisons on their own units.

Every Python file in this directory is executable without arguments. To rerun the whole cycle sequentially in PowerShell, use the following. On a transient machine failure the named program can be rerun individually.

```powershell
Get-ChildItem -File v4/notebook/P4-R4-C001/*.py | Sort-Object Name | ForEach-Object {
    python $_.FullName
    if ($LASTEXITCODE -ne 0) { throw "Failed to reproduce $($_.Name)" }
}
```

The [clock observations](timing.jsonl) use the project's monotonic clock. Reconstruct the total with `python v4/notebook/clock.py v4/notebook/P4-R4-C001/timing.jsonl --sum`. Source downloads, repository packaging, test startup and context recovery are accounted for separately from research.

**Validation at close.** All 66 notebook Python programs completed in a fresh rerun, and both Lean files compiled. Repository link, mathematical Markdown, path-budget and historical-evidence checks passed. Of 1,728 tests in the full Windows suite, one failed at `verification/test_v2_f14_protocol.py:95`. The same test failed in an isolated copy of the verified main merge (`aa227d24`): it compares Windows backslash paths with hard-coded forward-slash strings. The comparison and its implementation are outside the W4 changes.
