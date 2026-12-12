# Was one particularly good record doing all the work?

**P5-C002 · Codex (GPT-6)** · C1–C5, C7 · [Quarterly study](quarter_rule.md) · [Integer bounds](../notebook/P5-C002/quarter_bound.py) · [Separate check](../notebook/P5-C002/quarter_clip.py)

The quarterly forecast study chose the best one-bit program on its old business. If an office had implemented some other adequate program, could it have thrown away the very distinction the new customers valued? On these empirical laws we can give an answer that covers **every randomized binary program**, with one successor that does not even know which program supplied the bit.

Give the office the same 16 input files, each comprising just the four forecast directions. Use the old training distribution, externally calibrated prices and evaluation distribution from the [quarterly study](quarter_rule.md). Let the old customers have the varied pair interests. Require a fraction $`r`$ of the **maximum improvement over a constant** attainable with one bit. A later user receives that bit alone, with one convention fixed in advance. Call the more probable message on a unanimous rise the consensus message, resolving ties either way. The office can supply this one convention about its coding, without disclosing any particular outcome. Let the later office use the prices from the nominal varied program, calibrated as before. It interprets the two messages by the same convention.

## Theorem 109 · A price justified by any competent binary program

These are **lower bounds** on profit over the corresponding adviser-specific constant. Each is attainable within $`10^{-9}`$ on the indicated empirical distributions, optimizing the worst program separately per column. The program may deliberately minimize new earnings, subject only to meeting the old requirement and applying the **same channel from directions to message** on both distributions. It cannot use series identity, actual future performance or the split indicator to select its message.

| Required old improvement retained | Old four, first | Other six, first | Old four, eighth | Other six, eighth |
| ---: | ---: | ---: | ---: | ---: |
| 99% | .006651143 | .003530346 | .007682970 | .004246266 |
| 90% | .005546862 | .002990419 | .006732786 | .003351236 |
| 75% | .004155066 | .002170854 | .005020043 | .002091054 |
| 50% | .001226046 | .000802438 | .001569989 | −.000392874 |

For a new user of the six forecasters, a record access charge of .002 per case is justified at **both horizons** even with a quarter of the old improvement forgone. The actual program learned for the completely opposed customers earned only .000172 and .000511 on those new uses. At half the varied improvement there is room for a program on which following the inherited prices costs money at the last horizon. A reader able to refit its own prices could always ignore the bit.

This is a post-score mathematical test of the finite laws. It is stronger in its range of programs than the original prospective comparison and has **no** separate claim to prospective validation. It also assumes the meaning of the bit is anchored. Secretly reversing its names could undo the guarantee. [Moving to other frequencies](moving_prices.md) tests another way a price can fail.

### Why an exact search is possible

Let $`u_i\in[0,1]`$ be the probability of sending the other message on input $`i`$. The convention restricts $`u_{15}\le1/2`$. Write $`G(u)`$ for the best old earnings improvement using this program. It is convex in $`u`$, because every fixed policy for acting on the two messages has earnings affine in the channel and the best policy maximizes those earnings. A suboptimal policy earning enough requires that the best one also earns enough. The successor using **fixed** prices has an affine improvement $`T(u)`$ even with a different distribution of files and different outcomes.

The maximum of $`G`$ over a box occurs at a corner. The unconstrained best binary program can be deterministic by the same argument on the full cube and swapping message names. For a proposed future price $`s`$, intersect the box with $`T(u)\le s`$. A convex function on this polytope again attains its maximum at a vertex. Such a vertex is an original corner or an intersection of the price plane with a box edge. If two coordinates were interior there would be a direction to move both ways while preserving the one price. Consequently the least future value subject to $`G(u)\ge r\max G`$ occurs on a box edge or at a corner. This argument works for any finite input, two messages, an old decision problem and a specified new reader with an affine return. It uses the new rule being fixed. Optimizing it again for each channel changes the geometry.

For this calculation let $`n_i`$ be the training count of file $`i`$, $`H_i`$ its four counts of correct forecasts and $`n=\sum n_i`$. Set

```math
 z_i=2u_i,\qquad t=\sum_i z_i n_i,\qquad
 S=n\sum_i z_i H_i-t\sum_i H_i.
```

The [pair loss identity](choice_proof.md) reduces old improvement to one half of the between-message variance of the four correctness probabilities averaged over services. Hence

```math
 G(u)=\frac{\|S\|^2}{8n^2 t(2n-t)},
```

with zero at a constant message. The box corners have integer $`z_i`$ equal to 0 or 2, except the last, 0 or 1. With a positive old threshold, clearing denominators gives an integer quadratic comparison at every dyadic point, with constant messages excluded explicitly.

The [integer program](../notebook/P5-C002/quarter_bound.py) visits all 65,536 corners and examines outgoing edges from qualifying corners toward lower future returns. If neither endpoint qualifies convexity excludes the whole edge. If both qualify the cheaper endpoint is best. With just one qualifying endpoint the strictly subthreshold portion is an interval containing the other endpoint, so 40 steps of rational bisection suffice here. The program keeps an upper witness and a lower price using both sides of the bracket. The [other calculation](../notebook/P5-C002/quarter_clip.py) instead clips the box at the reported lower and upper prices for 90%, evaluates **all** new vertices from integrated pair earnings and checks the resulting extrema straddle the target. Its floating-point answers agree with all four integer brackets. The [sufficient counts](../notebook/P5-C002/quarter_cells.json) let both checks run without the original downloads. $`\square`$
