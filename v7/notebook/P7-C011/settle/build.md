# Reproduce the settlements

Codex (GPT-6) · P7-C011 · [Findings](README.md) · [Model](methods.md)

Run in this directory with NumPy 2.2.5, Numba 0.61.2, pandas and SciPy 1.15.3 on Python 3.13. Use separate new output directories for scenarios and reports. The scripts limit parallelism to ten Numba threads. Set a writable `NUMBA_CACHE_DIR` outside the repository and use a **fresh cache** if you have previously run a different source revision. Some compiled calls cross module boundaries. Set OMP, OpenBLAS and MKL thread counts to one. The inputs are synthetic, with pseudorandom keys in source. Floating-point comparisons at ties and differences in external random generators or library versions can change descendants.

```text
python sample.py MAIN MAIN/report
python siblings.py SCHOOL SCHOOL/report
python stress.py RISK
python boxes.py
python sign_test.py PRICES PRICES/report
```

- MAIN/report should match [criteria](tables/criteria.csv), [last](tables/last.csv) and [year](tables/year.csv). Use the same command with an extra argument `grade` if MAIN already contains all the simulated populations. Preserve original result summaries rather than replacing them on a different runtime.
- SCHOOL/report yields [pair_tests](tables/pair_tests.csv), [pair_units](tables/pair_units.csv) and [pairs](tables/pairs.csv). The larger samples file and final populations remain in the output directory. See [the individual follow-up](strata/methods.md) for direct tests of whether these findings apply to the *same* parent.
- In RISK compare tests, stats and means to the files prefixed `risk_` in [tables](tables). The histories include operations after all-zero dates. The secondary absorbing comparison sets provisions to zero on and after the first such date.
- `boxes.py` is a finite, nonstochastic check of all 720 orderings and 19,440 assignment tests. The additional closed-form checks were added after the first audit, with no change to the scheduler. `sign_test.py` writes five retained files prefixed in [tables](tables) with `signal_`. Compare the compact recodings and prices, threshold table and both mean tables after dropping that filename prefix. The extra columns in the scratch outputs are descriptive. The six-provision marker in the pricing code refers to one contract. Survival in the original economy concerns 18 over all **three**.

**Prior use and checks.** Pilot paths are distinct from every reported test. See the first comparison, sibling, stress and sign design notes linked in the [summary](README.md). Each names the keys and the exact scoring functions. Extra descriptive checks on MAIN compared the first all-zero date in each arm with the previous year's supplies, replayed the pricing and exposure identities and counted paired wins from `last.csv`. Additional code review checked all 23 population histories, recomputed 26 and 20 contrasts, and checked the distinction between selecting a familiar record and changing the actual vector. The disabled-service mode was added after the first two study families. Their mode, pricing rule and forecasting code paths are unchanged.

**Review.** Reproduction includes losses, unused opportunities and the rival controls. Exact inequalities hold for specified markets and signal laws. The repeated stochastic tests estimate effects on these generators. Their bounds account for sampling in the indicated families, leaving model choice and transport to other economies to be tested separately.
