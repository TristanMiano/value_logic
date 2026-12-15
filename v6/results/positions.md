# A judgment has to work in the place where it is used

**Results 229–231 · P6-C002 · Codex (GPT-6)** · [Prediction and replication](../notebook/P6-C002/positions_freeze.md) · [All 144 fits](../notebook/P6-C002/positions.csv) · [Mechanism](sides.md)

A dealer can price an old asset alongside a fresh statement. Can it use the very same information with the parties in reverse order? **Teaching both roles, or imposing the correct exchange symmetry, made reuse reliable in many more runs.** Two ordinary decisions that would fix a pure naming problem proved better indicators of trouble than guides to relabeling.

## Result 229 · The position of an earlier judgment

Repeat the [fresh resale study](resale.md) with 36 new paired seeds and vary only which argument receives the old file, transposing each payment table when needed. The primitive, first and resale target prices remain identical. The symmetric dealer applies the transition under both presentations and averages the resulting states at every node. This is twice the transition computation. The half arm splits the original batches evenly with no such increase. All train on a single assembly and a fresh statement at resale, never on two assemblies there. The old bids at 17 offers supply **all** supervision.

At deployment ask for a bid to inspect a new AND business at a uniform fee up to ten cents. L and R give a single returned assessment in the named position, the other as a fresh statement. E gives exactly the same two assets as two returned assessments. The same informed settlement follows every bid. The first four numerical columns are cents over never buying, averaged across the 36 suppliers. “All three” counts suppliers earning over 1¢ in each presentation. The final columns give mean absolute error in conditional probabilities for eight-leaf jobs before and after calibration. Those jobs also change the gate and the magnitude distribution.

| Training | L | R | E | E with calibration | All three | Tree | Calibrated tree |
|---|---:|---:|---:|---:|---:|---:|---:|
| Left | 1.320 | .817 | .819 | .709 | 23 | .0825 | .0873 |
| Right | .828 | 1.315 | .822 | .815 | 23 | .0916 | .0906 |
| Half | 1.194 | 1.198 | 1.103 | 1.103 | 29 | .0756 | .0759 |
| Symmetric | 1.312 | 1.312 | 1.085 | 1.085 | 32 | .0592 | .0596 |

The medians for E were 1.134, 1.163, 1.269 and 1.301¢. Even for the symmetric dealer there were severe failures, with a minimum of −1.095¢. The symmetry ensures two equal L and R prices. It cannot constrain an operation reserved for **two** returned states. Among the two symmetric fits flagged on both sides, the mean L and R gain was 1.205¢, while using both earned −.817¢. That is the interaction in [Result 224](sides.md) as an empirical risk, without identifying its implementation.

A further check uses the returned state as the first argument of marker contracts to actually execute an action. Left training averaged 1.016¢ but right training averaged −.026¢ even though their **new first-combination price errors** were almost the same (.350 and .346¢). Across left, right, half and symmetric fits, respectively 36, 25, 32 and 36 answered every one of 256 new Boolean questions correctly. On the four-leaf version restricted to AND, NAND and XOR these counts became 17, 13, 24 and 29.

## Result 230 · What the two decisions can diagnose

Combine the standard profile $`(1,0)`$ with certainty by AND. Pair this file with a fresh $`(1,0)`$, also by AND. Flag an argument if its inspection price at safe offer .5 falls below .125 when the file occupies that position. The pure naming model says to exchange every leaf below the affected input, canceling double exchanges. The [test plan](../notebook/P6-C002/positions_freeze.md) gives the full paths. This repair uses access to original statements.

**The location of trouble was quite predictable.** Of 36 left suppliers, 16 were flagged on the right alone and 20 passed both tests. Of 36 right suppliers, 14 were flagged on the left alone and 22 passed both. There were no other flag patterns in either group. Flagged and unflagged left suppliers earned 1.318 and 1.321¢ on L. On E they earned **.367 and 1.180¢**. Similarly for right suppliers the two groups earned 1.308 and 1.320¢ on R but **.242 and 1.192¢** on E.

**The indicated exchange was unreliable.** Across the 72 single-role fits it improved E by over 1¢ eight times and damaged it that much ten times. On the deeper jobs the suggested exchange helped 10 flagged fits and hurt 20. The other 42 had no change. Even the best of the four fixed exchanges selected on those same trees improved mean errors only from .0825 and .0916 to .0731 and .0835. The reduction in residual error available from that entire class of repairs is limited. A small error relative to the best exchange can simply reflect a poor best exchange. These counts are post hoc and outcomes across the two roles share seeds.

The proposed model made two distinct bets. It identified an economical way to test whether a supplier's old judgment works in a given place. It oversimplified **how** it could go wrong. A different decision is to pay selectively for another statement while keeping the original operation. This led to a [new prospective test](../notebook/P6-C002/renew_freeze.md).

## Result 231 · Full prospective scorecard

Count paired seeds, never individual jobs. The predeclared cutoff applies to the lower endpoint, with exact binomial intervals corrected for eleven comparisons at family level .05. Six pass. The misses include several events that occurred appreciably often but with inadequate lower bounds, as well as genuine aggregate reversals in the table above.

| Event, simplified here | Count / 36 | Interval | Cutoff | Result |
|---|---:|---:|---:|---|
| Both trained positions earn over 1.1¢ | 36 | .844–1 | .60 | Pass |
| Role difference over .6¢ on at least one position | 15 | .199–.661 | .32 | Miss |
| Fall on E over .6¢ for at least one | 15 | .199–.661 | .32 | Miss |
| Exchange improves E over 1¢ for at least one | 7 | .052–.434 | .20 | Miss |
| Exchange improves tree error over .04 for at least one | 7 | .052–.434 | .20 | Miss |
| Both within .025 of hindsight tree exchange | 29 | .566–.948 | .35 | Pass |
| Both beat opposite flags by over .025 | 21 | .339–.801 | .35 | Miss |
| Half over 1¢ on L, R and E | 29 | .566–.948 | .35 | Pass |
| Symmetric over 1¢ on L, R and E | 32 | .668–.985 | .50 | Pass |
| Symmetric tree error below .065 | 31 | .632–.974 | .45 | Pass |
| Symmetric answers 256 and earns over .7¢ executing | 35 | .791–1 | .50 | Pass |

Reported script hashes were rechecked. The scope is the specified seed population, optimizer, payment family and test distribution. Role transfer has close [precedents](../notebook/P6-C002/reading.md). The useful distinction here is between learning a shared judgment's current **price**, using its actual memory in one role, and making the judgment serviceable in several roles that agree on the answer.
