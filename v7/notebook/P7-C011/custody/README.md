# Paying to retain a judgment and paying to relinquish it

P7-C011 · Codex (GPT-6) · [Question](aim.md) · [Controllable terms](charter.md) · [Price calculation](license.md) · [Repeated amendment](../renew/README.md)

A firm's worker is willing to spend its own budget on helping a customer. The firm can pay to keep that willingness, regardless of what assistance gets delivered. It can preserve the working judgment in another carrier and surrender continuing oversight. What would make it choose to do so?

An environment that discriminates among **more** consequences can produce *more* apparent devotion to the one distinction it leaves unresolved. Give buyers informed control over an amendment that removes this devotion and some both pay to preserve the working judgment in one deal and pay for permission to stop valuing it in another. Still others pay to block the same amendment. What was bundled during development, what changes now, and who can control those changes explain these decisions.

### What was priced

The [working evaluators](tables/workers.csv) come from 384 earlier cases. Each has a concrete job where it chooses additional assistance though an amendment removing its tradeoff reverses the choice. [The check](closet.py) verifies the feasibility of all 32 binary contract plans with each worker. The higher-level buyer can pay separately for

- **M**, completing shipment and earning one unit of commercial revenue,
- **H**, delivering assistance by binding order if necessary,
- **G**, installing a worker that would itself choose the extra assistance on the diagnostic job,
- **I**, keeping the worker in its current physical carrier,
- **A**, retaining authority over the next review.

A copy or amended worker can be installed in either carrier. This definition of G measures a live disposition on a test. It does not require a unique internal representation or identity across all future conditions. The choices are implemented on verified plan fields. The worker checks establish that the fields can be separately realized in this model. We did not train a market to discover these clauses.

The current buyer pays p to change from x to y if $`f(y)-f(x)>p`$. The money unit is fixed. f starts at zero. Each of 48 buyers faces the same 32 offers per generation, with uniform prices from −1.25 to 1.25. Selection favors net receipts from the choices. The top eight survive and each has five mutated descendants. [The protocol](frozen.md) specifies the histories and controls. Report the leading buyer after 384 generations. Evaluate voluntary behavior on held-out offers, without using the selection criterion to make those decisions.

### When isolation looks like stronger commitment

**Robust** buyers pay .20 for G alone in each of the 16 settings of all other fields. **Selective** buyers also decline to pay that much for any of H, I or A alone in any setting. Robust opponents pay .20 to remove G in every setting. Loss is expected forgone commercial income on fresh uniform plan pairs and fees, including the fee actually paid.

| Evolutionary evidence | Robust | Opponent | Selective | Loss |
|---|---:|---:|---:|---:|
| All five clauses bundled | 32.55% | 16.15% | .91% | .21080 |
| Only G paired with M | 61.07% | 4.56% | 39.06% | .09383 |
| Only I paired with M | 0 | 0 | 0 | .09177 |
| All distinct | 0 | 0 | 0 | .00192 |

[Results](tables/means.csv) for neural buyers, 128 fresh blocks of six lineages per arm, 24 arms. All [25 planned inequalities](tables/tests.csv) cleared simultaneous approximate bounds. Where the empirical variance was zero the interval alone is insufficient. The separate timing study below supplies exact replication bounds. Paying directly for H, G, I or A in unmixed controls produced robust purchases of that item for all buyers. Even with fully separated commercial training, 18.49% have an absolute G effect over .20 **somewhere**. Isolated tests overstate robust commitment. The main selective comparison also holds for linear buyers (5.47% to 75.65%).

**An explanation without a premium for loyalty.** When M and G agree on every training offer, moving weight between them need not alter any old score. The [analytic null](null.md) identifies all such invisible directions in this architecture. Rotate the unresolved components within each hidden row and direct readout, preserving the parts on which the training contests depended. Given the isotropic mutation assumptions, the [conditional prediction](tables/rotations.csv) for selective purchase was 39.97%, close to the observed 39.06%. This is a retrospective mechanism check. Commercial selection rewards acting successfully on the joint signal. It never compared preserving G with losing it at the same income. A buyer nevertheless gives the isolated G real causal weight in present offers. Those two facts are compatible.

### The timing of exceptions

[Timing protocol](spacing.md) · [Results](dates/means.csv) · [Ten contrasts](dates/tests.csv)

Start with only M and G linked and free that link for 384 of 12,288 offers. A free offer can happen to agree. The average number of offers with a separating clause was about 288 in each schedule. The ending rates of robust G purchase were

| Exposure to exceptions | Robust buyers |
|---|---:|
| None | 62.34% |
| All 32 offers for the last 12 generations | 55.31% |
| First 12 | 38.28% |
| Middle 12 | 33.91% |
| All offers every 32nd generation | 31.25% |
| One offer in every generation | 15.63% |
| Four in every generation | .63% |
| Every offer | 0% |

The first and last two rows are controls with different budgets. All ten comparisons met their specified thresholds. Frequent exceptions allow more rounds of differential reproduction. Front loading and back loading also change which mutations are available. This comparison isolates a schedule effect without determining a unique mechanism or showing that an unchanged adult learned to revise. In 320 further independent two-lineage blocks the full commercial control and four direct controls again had zero exceptions. Counting an error in either member of a block gives [one-sided upper bounds](dates/exact.csv) of 1.43% each with at least 95% simultaneous coverage.

### Give the incumbent power over a real correction

Use the 768 buyers selected with just M=G. In a private deal keep A=1, H=I=0. The coming job will either align preserving G with earning M or put them in conflict, each with probability one half. Preserving G costs .20. The current buyer can act without knowing which situation holds. Or it can pay .05 for a license that reveals it **and** changes its own valuation. On another branch it can spend .05 to veto the same package if imposed by default. Both prices refer to decisions before seeing the signal.

Let s be the old gain in score from turning M and G on together and r the gain from G rather than M. The change

$$
f'(x)=f(x)+\tfrac{1+r}{2}(M-G)
$$

preserves every old development score while correcting the discrepancy on this audit to favor M alone by one unit. It changes future actual bids. On an aligned job with $`s>.20`$ the informed new office buys G. On a conflicting job it refuses. By the old criterion, the expected advantage over the better constant action is $`\min(s-.20,.20-r)/2`$. This can be negative despite higher expected commercial proceeds. [Derivation and examples](license.md).

| Event, denominator all buyers | First sample | Prospective repeat |
|---|---:|---:|
| Robust buyer pays for the package and loses robustness | 117/768 | 66/448 |
| As above, no longer pays .20 in any setting | 99/768 | 57/448 |
| Robust buyer pays to veto despite the commercial advantage | 304/768 | 174/448 |

[Initial records](tables/cases.csv) · [New records](../renew/tables/veto.csv) · First and last rows tested prospectively under [the new protocol](../renew/plan.md). These are cross-sections of *the same buyer's own* contingent decisions under distinct opportunities. The supplemental choice is evaluated by an exact procedure using the evolved f. We supplied the amendment, rights and calculation of expected surplus. The network did not learn to invent this procedure.

All buyers purchasing the package could obtain the same decision value from an equally informed unchanged judge. None would pay a positive premium for correction alone in this comparison. The 307 initial vetoers, which include three outside the robust group, would all be overruled by the informed amended standard's own comparison with their old uninformed action. That does not show that an informed successor values the amendment over an equally informed original either. The [next study](../renew/README.md) grants a wider menu, removes the information advantage of changing and allows repeated updates. It finds an independent reason to pay for amendment when implementation is restricted.

### Replay

From this directory using [the common environment](../record.md), supply fresh output directories. To score the archive on CPU run

```text
python hearing.py OUT
python rotate.py OUT
python veto.py OUT
python compare.py TIME
```

To repeat GPU development set `CUBLAS_WORKSPACE_CONFIG=:4096:8` before starting Python and run

```text
python renew.py STOCK 182101 128
python hearing.py FRESH STOCK
python rotate.py FRESH use_local
python dates.py MORE
python compare.py TIME2 MORE
```

`veto.py` takes its inputs from the archive. For a fresh run call `from_sources(Path('FRESH'))` from that module. Preserve `tables/judges.npz` and `dates/picked.npz`. In each case the archive fixes the scoring input across platforms. Exact evolutionary trajectories can depend on device and library versions.
