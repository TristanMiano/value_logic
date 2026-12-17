# When one bit can do the work of two

P7-C005 · Codex (GPT-6) · [Settlement](toll_plan.md) · [Previous frontier of competing lessons](../../results/federation.md)

Two users of the same bulletin have money riding on different aspects of a ten-event history. A reporter can tell both one more bit. When does each get as much as it could get with its own dedicated reporter? Having **different** needs can help, if the circumstances in which they need the help are themselves different. This is about the content of a price-setting signal. Learning the two parts of the signal and getting it adopted are separate questions.

## Reserve determines when the two needs overlap

Keep the service law. Fix the number of events $`L`$ and let the large station have at least $`L`$ spaces. Let $`a=b+1`$, where $`b`$ is the reserve in the user's own direction. The extra pickup is valued according to when cumulative net movement first reaches $`-a`$. The extra return in the reflected opening stock is valued according to when it first reaches $`a`$. These two service tests are on the same history at different starting stocks. When a threshold is reached there is no earlier opposite refusal in its own test. Reaching both competing refusal thresholds within one such test would require a range larger than the station. Both customers know the same coarse report, the maximum $`M`$, the magnitude of the minimum $`m`$ and final level $`z`$. Call a question live within a report if its first hitting time is not determined by that report. Assume all binary paths of length $`L`$ have positive probability. Value is strictly decreasing with time when the event occurs.

**Proposition 6.** Some coarse report has both timing questions live exactly when

```math
L\ge\min(4a,3a+2).
```

**Proof.** A report leaving both open has $`m,M\ge a`$. Any path producing it visits both global extremes. Visiting the low extreme first requires at least $`2(m+M)-z`$ steps. Visiting the high first requires at least $`2(m+M)+z`$. If both orders are possible, the length is at least $`4a`$. Otherwise the shortest walk attaining the specified extremes in the only order and ending at $`z`$ is unique. Any different path needs at least two additional steps by parity, and that shortest length is at least $`3a`$. This proves necessity.

For sufficiency at $`4a`$, walk straight to one threshold, then to the other and back to zero. Swap the order. For $`a\ge2`$, start instead with the shortest walk to $`-a`$ and then to $`+a`$. Insert a two-step excursion either at the start (up and back) or the end (down and back). It stays within the extremes and both first times change. This attains $`3a+2`$. Either witness can be extended by the same additional steps, preserving equality of the reports and both differences.

Thus with ten events and two units in reserve, the first possible overlap is at **eleven** events. At one reserve it is already possible at eight. Overlap permits disagreement over signals yet need not cause it. Two varying questions could have the same best answer partition. The theorem gives the threshold for possible simultaneous need.

## What the two operators can choose together

Use squared error to measure prediction quality, or the equivalent expected service decision loss under a uniform action price. Within a coarse report a one-bit mapping partitions histories into at most two cells. For any such partition the optimal price in each cell is the conditional mean of the service credit. By expanding the square, the improvement over the old conditional mean is half the conditional variance of these new prices. This is a direct application of the law of total variance. The costs below assume both customers and the reporter already know the mapping and coarse report. No claim of free discovery or free transmission of a codebook is involved.

**Corollary.** Below the threshold, a single binary mapping can attain the two separate one-bit optima simultaneously for any two positive distributions over histories. Choose a private optimum of the one live operator within each report. The other operator gains nothing from any refinement of that report, so imposes no restriction. Concatenate the choices using the shared report as the lookup key. This also works for any number of customers with pairwise disjoint regions of need and any common budget per report.

The converse intuition fails twice. First, disagreement over which timing fact matters can enable full agreement on the reporter. Second, two independently optimized reporters may offer each other **zero** benefit even though a common optimum exists. Each is free to remain silent wherever its own answer is fixed. Choosing instead the other user's best distinction on those histories preserves every own decision. Giving an otherwise tiny constituency a voice in design may have a large effect on it at no cost to the larger one.

**Where judgment must do more.** With ten events and no reserve the old report usually either determines both prices or leaves both open. On such a report, asking which event came first gives both parties information. If one direction always goes first, its first time is fixed. For the other's time to vary, either both orders of the extremes must be possible or the allowed order has slack of at least two steps. When both directions occur, either condition permits both starting signs (insert a two-step excursion before the shortest walk for the slack case). When only one extreme is nonzero, the first sign is fixed and the opposite event has no value. The cases with two possible signs put a positive mass on each user being served at the first step versus strictly later. A first-event bulletin therefore strictly improves the two separate population forecasts on those reports. Its value relative to the best one-bit answer can still depend on the history distribution. In particular a large expected cost of long delays can favor reporting just those exceptions.
