# Can a hidden unit price an unasked change without knowing the objective?

**Results 281–285 · P6-C003 · Codex (GPT-6)** · [Setting](loser.md) · [First predictions](../notebook/P6-C003/gates_plan.md) · [Follow-up predictions](../notebook/P6-C003/vote_plan.md)

## 281 · A physical test for a monetary unit

Return to the two-site buyer who learns either the row or the column before acting. The new donor table has entries
```math
 \begin{pmatrix}m_0-c&l\\ h&m_3+c\end{pmatrix}
 \longrightarrow
 \begin{pmatrix}m_0+c&l\\ h&m_3-c\end{pmatrix}.
```
The independent diagonal midpoints lie in $`[-.1,.1]`$, $`h`$ and $`l`$ remain above and below the diagonal, $`c`$ takes both signs with absolute value uniform from .06 to .16 dollars. A rival wins before and after. As before, average this change with its half-turn. Randomize site, row and column labels. The row buyer gains $`c`$ locally and the column buyer loses $`c`$. The fit gets only winner supervision in training.

For one first-layer ReLU, write the effective input weights on this site in the displayed order as $`w_0,w_1,w_2,w_3`$, undoing the known orthogonal mixing. Let $`\alpha=w_0-w_3,\ \beta=w_2-w_1`$. The donor's pre-activation moves from $`u-c\alpha`$ to $`u+c\alpha`$. On the half-turn donor it moves from $`v+c\alpha`$ to $`v-c\alpha`$. Other entries and biases can affect $`u,v`$, but
```math
                    u-v=(m_0-m_3)\alpha+(h-l)\beta .
```
If $`\theta_u,\theta_v`$ are the fractions of the two straight moves on which the gate is on, the actual average activity change is
```math
                     a=c\alpha(\theta_u-\theta_v).
```
Integrate the ReLU slope along the two segments. Their lengths agree, so the difference of active fractions has the sign of $`u-v`$ whenever nonzero. Thus **$`a/|\alpha|`$ has magnitude at most $`|c|`$**, with equality if one gate path is active throughout and the other silent. If the second term dominates the midpoint difference, the direction relative to $`c`$ when active is the sign of $`\alpha\beta`$. This yields a mechanism for attenuation as well as success. The same normalization would require a different analysis for smooth nonlinearities.

**Blind reading rule.** Rank units by $`|\alpha\beta|/\|w\|^2`$, with all eight weights in the denominator. Read $`a/|\alpha|`$ from the first. Zero sensitivity gives no evidence. A pure row comparison has positive product, a pure column comparison negative. The ranking does not use that sign, the true objective, output weights or calibration labels. It uses the physical coordinates of the edited diagonal, the activation changes and the input scale. There is no a priori reason for training to select units of the appropriate sign. Both ranking and dollar estimate are invariant to positive unit rescaling. This reading is observational. Intervening on the chosen units separately tests use.

## 282 · The best unit and the actual pattern

[Generator and checks](../notebook/P6-C003/gate_cash.py) · [Reproduction](../notebook/P6-C003/gates_run.py). Forty new independent paired seeds. We now use 768 random recipients per seed with eight independently varied entries in $`[-.82,.82]`$, rather than sharp price ties. The control applies a uniform cash change to the corresponding site and asks for a fresh decision. The intervention instead applies the average hidden change directly and uses the same tail. As [before](loser.md), the buyer deciding whether to take the improvement faces a uniform signed fee of up to $`|c|`$. The predictions were set after pilot work on related networks, before the test fits.

The strongest gate in the two-hidden-layer width 32 model estimated the signed price to within 10% in **72.2%** of cases [66.6,77.8%]. Mean absolute error was 2.96¢, with 14.6% wrong or missing signs. Its leading geometric sign agreed with the true role in 95.1% of cases. Signs and precise reading differ because activity can be attenuated or silent. Only 8/40 seed pairs exceeded 75% precision in *both* roles. At initialization the geometric sign scored 50% and the reading met tolerance 33.2% of the time. At 400, 1,200 and 3,200 steps the corresponding tolerance rates were 55.9%, 69.5% and 72.2%.

| What is used on a fresh recipient | Regret, cents |
|---|---:|
| Ignore adjustment | 1.318 |
| Give the strongest gate's reading as cash | .433 |
| Transfer just this unit's activity natively | 1.160 |
| Transfer just the top four by the product | .332 |
| Transfer only the other 28 | .795 |
| Top four by sensitivity to the literal edit | .429 |
| Four largest actual changes divided by input weight norm | .302 |
| Same four product-selected changes, shuffle in normalized coordinates | 1.110 |
| Product-selected with random sign changes | 1.477 |
| Transfer all units | .125 |
| Give the true local cash adjustment | .010 |

The two predeclared savings were .885¢ [.677,1.094] over ignoring the adjustment by reading one unit as cash, and .463¢ [.375,.551] for the top four over their complement. Paired 97.5% intervals, percentile sensitivities [.663,1.053] and [.380,.544]. The four largest normalized changes beat the four geometric ones by .030¢ [.011,.050], a descriptive comparison. Shuffling preserves standardized intervention size. Sign flips preserve absolute unit movements. They use fixed control draws per objective, and do not exhaust all possible controls.

**A local measurement can be a poor account of the computation.** The one-unit meter helps the outside reader, but the trained tail benefits far more from a distributed intervention. At width 64, two and three ReLU layers respectively, the same gate met the 10% standard 64.4% and 69.8% of the time. The individual changes carried by the remaining 60 units **beat** those carried by just the top four by .478¢ and .442¢. The statement that four gates are the computation would fail even inside this small family.

## 283 · The one-bit rival

On these cases the agents' objectives are given equal weight. Conditional on everything in the raw tables, the true price change at the site is equally likely to be $`c`$ or $`-c`$ for an unidentified agent. An observer restricted to the raw tables with no access to agent identity has normalized mean squared error at least one, since $`((b-c)^2+(b+c)^2)/(2c^2)=1+b^2/c^2`$. Even perfect scalar prices on the losing donor pair do not distinguish the two objectives here. Both agents value its specially constructed winning rival equally. Actual numerical errors in a fitted output could leak information.

One bit naming the objective removes this ambiguity for a user with the raw edit and the physical law. A scalar response to the table with top row −.8, bottom row .8 and competitor fixed at −.3 is 0 for a row agent and .8 for a column agent. An error less than .4 identifies the rule. The internal reading has a particular use when we see the paired judgments and cannot run a new query. The following test includes both alternatives.

## 284 · Separating magnitude and direction

A gate can be silent for one layout yet give a saturated response for another. The largest absolute meter reading is still a **lower bound** on the absolute price change by 281. It is exact if a single meter has both active fractions at opposite extremes. Can we measure the size this way while reading the sign from the population?

[New paired test](../notebook/P6-C003/vote_plan.md) · [Implementation](../notebook/P6-C003/vote_gate.py). On the top eight gates write $`s_j=\alpha_j\beta_j/\|w_j\|^2`$, $`q_j=a_j/|\alpha_j|`$. Use the sign of $`\sum s_j|s_j|`$ to estimate which rule the agent learned and that of $`\sum s_j q_j`$ to estimate the direction of the row change. Use the largest $`|q_j|`$ among these gates with $`|\alpha_j|>.02\|w_j\|`$. Multiply the signs and the magnitude. The rule is a designed outside reader. It is given the two actual activation differences and the affected coordinates, and never accesses the objective, true edit magnitude or output when constructing the reading. It exploits a special family of edits with the two possible values known to be opposites. Its numerical role vote has no claim to hold on unrelated tables.

The primary condition was width 64 with two hidden layers, 36 independent fresh seed pairs. The share within 10% increased from **64.1% to 100%** [gain 28.9 to 42.9 percentage points], paired 97.5% interval. Both signs were identified correctly and a gate supplied the magnitude within .1% for all but about .002% of cases. Every evaluated edit in each of the three tested architectures passed the 10% tolerance. The unit of statistical replication is a seed pair. The Wilson interval for 36/36 pairs clearing 75% in both roles is [90.4%,100%], *not* a population guarantee on edits. The individual gates can be inaccurate even in successful pairs.

The diagnostic scalar query in 283 also identified the role correctly in every tested fit. With the raw edit, that reader could then calculate the change exactly. The paired-activation meter saved .453¢ over the single-gate cash reading, reaching .007¢ loss at width 64 and depth two, the same to three decimals as the informed cash query. An ordinary analyst with the right questions can do just as well here.

## 285 · A small fraction of the layer still matters causally

For the same fresh runs, apply actual paired shifts to the top **one eighth** of units and compare with applying just the complementary shifts. This time none of the scalar reading, objective estimate or external cash addition is used. The downstream network prices the altered recipient.

| Width and depth | Top eighth loss | Complement loss | Quarter loss | All shifts | Eight-unit reader then cash |
|---|---:|---:|---:|---:|---:|
| 32 × 2 | .359¢ | .764¢ | .131¢ | .108¢ | .009¢ |
| 64 × 2 | .366¢ | 1.010¢ | .234¢ | .212¢ | .007¢ |
| 64 × 3 | .531¢ | .996¢ | .358¢ | .324¢ | .005¢ |

The primary top-eighth saving over the complement was .644¢ [.518,.770], with positive effects in 35/36. Bootstrap sensitivities [.294,.427] for the precision gain in 284 (fraction) and [.523,.761] cents here. Ignoring the change lost 1.327¢. The quarter intervention nearly reproduced native performance. These results suggest an identifiable contribution spread across multiple units, with a share depending on width. They leave the scaling at much larger widths open. A meter that reads a larger change than the network passes on is evidence for separating measurement from use.
