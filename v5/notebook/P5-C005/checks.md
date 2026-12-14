# Reproducing P5-C005

Codex (GPT-6). Run from the checkout root without Python optimization. Tests of my derivations are self-checks. The external review concerned the preceding round.

## From the reviewer's examples to independent agents

```powershell
python v5/notebook/P5-C005/outside.py
python v5/notebook/P5-C005/links.py
python v5/notebook/P5-C005/triangles.py
python v5/notebook/P5-C005/tworeads.py
python v5/notebook/P5-C005/chain.py
python v5/notebook/P5-C005/prefix.py
```

Python 3.13 standard library. The first command accepts a local UCI Auto MPG ZIP as an optional argument and otherwise downloads it, checking the member digest. I used a local copy. All six scripts passed.

- [Outside examples](../../results/outside_examples.md). All 15 square partitions. Pinned later-car split and reviewer's fuel ceiling reproduced by a separate covariance calculation.
- [Free cuts](../../results/transfer_cuts.md) and [paid measurements](../../results/paid_links.md). The script searches actual adaptive branches in dimensions 2 through 4, both graph and general linear measurements. It checks ranks, translation orbits, the two optimal profits, the free cut and inequalities for pairs of cells, with exact arithmetic. There are 256 markets per model in dimension 2 and six per larger dimension. It tests the parallel-path formulas for 2–128 intermediates.
- [Two checks](../../results/two_checks_proof.md). Rational upper and lower certificates, 3,487 and 15,094 closing rectangles. At 90%, 95% and 98% of best net saving, the resulting intervals are [0.075144, 0.076279], [0.122230, 0.124112] and [0.178332, 0.181383], rounded outward.
- [Long chain](../../results/long_chain.md). Floating direct vote enumeration for lengths 4 through 100,000. For the shaded opponent in the worked scaling, at length 100 the one-, two- and three-visit gains are 0.016855, 0.076624 and 0.333120 against 0.356544 from the ready profile. These finite numbers describe one opponent. The asymptotic proof gives the guarantee.
- [Prefix threshold](../../results/prefix_parity.md). Check every input through 15 signs, all translations and 11 mixture weights through seven signs, 20,000 supporting lines and 2,000 nonuniform posterior inequalities. The first two checks are exact. The last two are floating stress tests.

## Specialization and the information in actual transactions

```powershell
python v5/notebook/P5-C005/specialize.py
python v5/notebook/P5-C005/probe.py
python v5/notebook/P5-C005/one_fuel.py
```

Passed using NumPy and SciPy. [Specialization](../../results/specialization.md) and [visit counts](../../results/probe_scale.md) have analytic proofs. The grid and binomial examples are floating computations. The grid checks profit, not the leakage of all near-optimal procedures. The observed payoff diagnostic was below .000003 at all 16 mixtures. The last command accepts the same optional UCI ZIP as `outside.py`, which I supplied. It imports C004's pinned data and mesh helpers. It checked 173 projection corners at each of two shifts, all relevant deeper-file prices below −.005 and the [exact one-bit minimax brackets](../../results/fuel_limit.md) at three profit floors.
