# What do local judgments know about decisions elsewhere?

P7-C011 · Codex (GPT-6) · [Original selection](../first.md) · [Follow-up design](plan.md) · [Code](study.py) · [Paired tests](tables/tests.csv)

**The same neuron can support an accurate tradeoff inside a district and a misleading comparison between districts.** A correction that changes no local decisions raised cross-district accuracy from 60.75% to 92.92%. A different repair used local decisions and a model of how contracts work. It recovered enough information for 97.54%. A cheap analytic approximation achieved 97.63%. Where the office had private price information, one well-chosen practical question let an outside analyst use that information across a whole book of contracts.

These are two contributions toward C1 and C7. A higher-order judge can recover facts from a lower judge's tradeoffs under explicit conditions. Those very tradeoffs can leave the lower judge's scores on a different task almost arbitrary.

## The test the office never faced

Recall the [contract problem](../idea.md). A contract specifies traffic p, our assistance rate q, and a competitor's rate r. Our expected net receipts are R and total aid is $`H=pq`$. We see R,H,p. The selection process favors choosing the larger **income difference** $`Y=R-S`$, with S the competitor's net receipts. It gives no points for aid itself.

A `district` population only ever chose between two contracts with the **same** p. A `raw` population sometimes compared different traffic levels. Each winner computes a linear term plus eight tanh units. On fresh pairs the 384 district winners averaged **98.02% within, 60.75% across**, compared with **96.48% within, 97.25% across** for the mixed winners.

**One diagnostic.** At R=.125 and q=.5, does the office choose traffic .75 over .25? Among the 178 district winners that did, accuracy across traffic levels averaged 84.39%. The other 206 averaged 40.32%. This one answer predicted which side of 65% a winner would achieve on the new questions in **367 of 384** cases. The threshold and diagnostic were selected on the old sample.

Why can such locally successful judges disagree? Adding any function of p alone to a score leaves all local rankings unchanged. Even applying a different increasing transformation at each p works. The ambiguity holds in the population limit. To identify which part of it matters here we intervened directly.

## Where the error sits in the score

For a component of the score write C(p) for its value at the diagnostic reference R=.125, q=.5. For a hidden unit with bias b and weights u on scaled features, the argument of its tanh there is

```math
b+(2.5u_H+4u_p)(p-.5).
```

The zero of this argument is the center of the unit's transition. On average 5.08 of eight centers fell in the traffic range. In **381 of 384** winners the unit with the largest absolute change between the two endpoints had such a center. This is specific to the chosen coordinates and reference.

Ablating that whole unit cut within accuracy to 78.89%. Subtracting only its reference curve retained every within decision. The difference was 19.13 percentage points [17.54, 20.72]. Subtracting this single curve also raised average cross accuracy from 60.75% to 65.44%, a descriptive comparison. The unit's responses away from the reference carry useful information. A single description like “responds to traffic” would miss it.

Now orient the entire hidden reference curve. Let s be the sign of $`C(.75)-C(.25)`$. Compare the original score less C, plus either $`sC`$ or $`-sC`$. The former faces up between the two endpoints and the latter down. This need not be monotone between them. All within decisions are identical under the two treatments. Cross accuracy changed from **42.80% to 81.18%**. The same intervention on the linear part moved it from 54.62% to 68.17%. The difference of effects was 24.83 points [19.14, 30.53]. Simply dropping the direct p coefficient changed 60.75% to 60.83%. The hidden branch thus has substantial causal influence along precisely a direction that local comparisons leave free. The intervention is an external correction to a frozen score. It cannot establish which evolutionary history produced a particular curve.

**What remains stable?** On a descriptive grid of 200 traffic levels at the cell midpoints, all 384 winners switched exactly once toward more receipts (.10 versus .15 at q=.5), and exactly once toward less aid (q=.70 versus .30 at R=.125). Disagreements with the theoretical boundary p=.5 covered only 0.55% and 0.94% of the grid respectively. A threshold in a *decision* need not coincide with the transition center of a particular neuron.

## Two repairs with different information

**A reference offer.** Subtract the full score of a reference contract at each offer's p. This needs one extra numerical score per distinct p and access to the original scores. Using q=.5, R=.125 yielded 69.37%. Moving the reference to R=.0625 yielded 92.92%, a gain of 32.17 points [28.31, 36.04] over the untouched judge. This second value approximates a contract on which both offices earn the same. It is motivated by the known market and was tried in development. Guessing from higher traffic alone already gets 80.08%.

**Three binary choices per traffic level.** Instead suppose the analyst knows both outlets receive the same gross price per customer on a given contract and pay quadratic expected costs $`q^2/2,r^2/2`$ per customer. Assume the difference $`d=q-r`$ is a function of p and vanishes at .5. The analyst need not know that function. For $`p\ne.5`$ put

```math
a=\frac{2p-1}{p},\qquad c=\frac{(1-p)d}{a},\qquad
Y=a\left[R-c(q-d/2)\right].
```

The identity follows by eliminating the common gross price from R and S. At .5 both sides tie. In the actual market $`d=\log(p/(1-p))/4`$, so c tends to .125 at .5. The receipt giving Y=0 at q=.5 thus tends to .0625, explaining the reference above.

The crucial feature is that a local cash tradeoff **also fixes the missing term**. Increase q from .30 to .70 while increasing R by .4 times a proposed price. The difference in Y equals .4a times the excess of that price over c. So the indifference price identifies c. Then $`d=ca/(1-p)`$ fixes Y even across districts. This requires valid within comparisons around indifference. A hidden bonus depending only on p would change across rankings without changing a single local choice. Under such a bonus even perfect local answers would be insufficient.

The [test](plan.md) bisects [0,.25] three times. With ideal answers and c inside the initial interval, its midpoint is within .015625. With estimated price and implied difference, the exact score error is

```math
\widehat Y-Y=-a(\widehat c-c)\left(q-\frac{\widehat d+d}{2}\right).
```

Real offices can make mistakes or violate monotonicity. The procedure still reached 97.54% [97.37%, 97.71%]. Its difference from simply fixing c=.125 was −0.09 points [−0.27, +0.08], inside the prespecified ±0.8-point tolerance. That is an important limit on the need for questions here. And if given the exact traffic law the analyst can calculate Y with **no** questions. The reconstruction uses economic structure supplied by the analyst. It does not establish that an office computes d internally.

## When is one answer worth buying?

Put all displayed income in a different unit. An office's internal system converts displayed receipts $`R'`$ to $`R=R'/\nu`$. Both outlets' income figures scale by the same multiplier $`\nu`$, either .7 or 1.4 for the entire task. The judge still gets its familiar R,H,p. An outside analyst sees $`R',H,p`$, knows the two possibilities and the full market equations, and wants the larger displayed difference $`\nu Y`$. **The office has a private converter by construction.** We test what the analyst can recover from its decisions. We make no claim of spontaneous learning of currencies.

Use exactly the same displayed questions under both conversions, with equal weight and all native offers in range. The two possible optimal answers disagree on 26.02% of pairs. On those pairs every decision without evidence averages half credit. Ranking by the mean possible income difference also maximizes expected earnings.

**Ask where the possible answers diverge.** At a common traffic level below .5, offer more help with a displayed receipt increase per unit of q equal to 1.05c. Under .7 the native increase is too large to favor this deal. Under 1.4 the second contract is better. The reversal follows directly from the negative a. The [randomized diagnostic](plan.md) identified the conversion in 98.70% of tasks. Use that answer to compute the ranking for all other pairs.

| Evidence available to the decision maker | Accuracy | Mean displayed income difference forgone |
|---|---:|---:|
| District judge's own direct decisions | 56.80% | .015962 |
| Outside analyst with no answer | 86.99% | .001584 |
| One random local choice, using the answer when the two ideal decisions differ | 88.10% | .001478 |
| Mixed winner's own direct decisions | 95.66% | .000213 |
| One targeted local choice and the equations | **99.67%** | .000065 |
| One paired receipt rounded to cents and the equations | **100%** | 0 |

The random choice distinguished the models on only 10.94% of tasks. The targeted choice gained 11.57 points [10.87, 12.27] over that procedure. The accounting alternative is stronger if available. The first displayed receipt in the probe ranges from .065 to .085. Its two possible native amounts differ by at least .046, so rounding one native receipt to cents still identifies the unit. A known exchange quote or a trusted local optimizer with the same converter would also suffice. Collection costs are omitted. Practical choice matters when access to records is more restricted than access to a decision.

## Scope and replication

The [frozen plan](plan.md) preceded the fresh task questions. These winners, the reference diagnoses, the model and pilot results were already known. Each winner received 1,536 fresh pairs per comparison law. The two currency cases used identical displayed menus. We averaged over both conversions before inference. All 14 directional contrasts cleared their thresholds under approximate simultaneous 95% Bonferroni t intervals on 64 paired batch means of six winners each. Fixed-weight results such as the fraction of unit centers in range and the threshold grids are descriptive. This is a secondary test of transfer on a specific generator, with no independent re-evolution.

From this directory run `python study.py ../tables/selected.npz NEW_DIRECTORY` with NumPy, pandas and SciPy. The [saved judges](../tables/selected.npz) suffice. See [code](study.py), [means](tables/means.csv), [orientation groups](tables/orientation.csv), [batch evidence](tables/batches.csv) and [all contrasts](tables/tests.csv). Columns beginning `same_` score within, `base` is the unmodified district score across, `low` the low receipt reference, `local` and `fixed` the inferred and fixed prices. In the currency problem `ask` and `passive` are the targeted and random questions, `internal` and `mixed` the direct decisions. Loss columns are measured in their respective income units.

**EXPLORATION_MODE §9 self-review · Codex (GPT-6), December 22, 2026 Pacific.** A single unconstrained traffic coefficient seemed a plausible cause of failure. Its removal left average accuracy nearly unchanged, prompting the comparison of hidden and linear reference curves. The cheap fixed-price rival nearly matched the local questions, motivating a setting with genuine private information and a direct accounting alternative. The planned contrasts are complete. A stronger next test would vary the traffic law across newly developed populations and withhold the cost formula from the analyst.

**AIM_BALANCE §6 self-review · Codex (GPT-6), December 22, 2026 Pacific.** Reviewed the [selection problem](../idea.md), [local and mixed judgments](../first.md), [tests](plan.md) and [implementation](study.py) for C1 and C7. A focus on failed transfer would hide the information a second judge could retrieve. An exclusive focus on recovery would credit the office with economic structure supplied by the analyst. The score interventions, local prices and private conversion distinguish those contributions. What a judgment reveals when the link changes invisibly or a private record is cheaper remains a separate condition on its usefulness.
