# A price change hidden in a losing offer

**Results 277–280 · P6-C003 · Codex (GPT-6)** · [Why prices might transfer](increments.md) · [Prospective design](../notebook/P6-C003/offers_plan.md) · [Reproduction](../notebook/P6-C003/offers_run.py) · [Every layer and checkpoint](../notebook/P6-C003/offers.csv)

**A learner taught only the price of the winner developed a usable judgment of a change to the loser.** In the primary experiment its first hidden layer transmitted about 87% of the available gain on a new decision. The final output had almost none of it. When given the freedom to ask different questions, a user of the ordinary output did even better.

## 277 · Opposite predictions on the same physical changes

Two sites each have a two-by-two table of monetary returns. Pick one site. One agent then learns the row by a fair draw and chooses the column. The other learns the column and chooses the row. The first values the site at the average of the row maxima, the second at the average of the column maxima. Each values the whole opportunity at the higher site price. Train separate fully connected networks only on that last number. Both see the same eight entries drawn independently and uniformly between −1 and 1, with the same fixed random orthogonal mixing per seed. They have no architectural provision for separate offers, comparison or monetary intermediates. The only training difference within each pair is which price is right.

Take a site and edit as follows, in dollars.
```math
 \begin{pmatrix}0&-.6\\ .6&0\end{pmatrix}
 \longrightarrow
 \begin{pmatrix}.3&-.6\\ .6&-.3\end{pmatrix}.
```
Its value goes **up 15¢** to the row agent and **down 15¢** to the column agent. If the competitor is worth .54 the site loses before and after. The correct overall output never moves. Now turn both tables in this edit through 180 degrees. Each agent sees the same economic change. The two physical changes sum to zero.

Take an independent recipient with the high and low entries exchanged. Adding the first literal edit here gives exactly the **opposite** local economic changes. We want to transfer what the donor's change was worth. Add the average of the two donor hidden differences at one layer of the recipient and let the same network finish:
```math
 h_\mathrm{received}=h_\mathrm{recipient}
       +\tfrac12\big[(h_1'-h_1)+(h_2'-h_2)\big].
```
This formula has no sign switch for the objective, no amplitude calibration and no fitted probe. Compare its output change to actually paying the same economic increment on every entry of that site in the recipient. Let $`\Delta`$ denote the positive absolute change in the example, .15. In the experiment it varies from .10 to .165. The two agents require different signs and three different responses.

| Recipient's site before the transfer | Correct change, row | Correct change, column | Observed row | Observed column |
|---|---:|---:|---:|---:|
| Ahead by $`1.6\Delta`$ | 1 | −1 | .791 | −.734 |
| Behind by $`.5\Delta`$ | .5 | 0 | .367 | .028 |
| Behind by $`1.6\Delta`$ | 0 | 0 | −.018 | .024 |

All entries are in units of $`\Delta`$. Results are means of the first hidden intervention in the primary model. The response shrinks and sometimes misses a switch, but depends on the recipient's competition. The analyst selects a donor pair and adds a change. The learner itself must evaluate it in the new situation. This is an externally elicited counterfactual use, with no claim that the network would initiate the transfer. It tests more than access to the numbers.

## 278 · An actual decision

Accept the corresponding change in the recipient for a price uniform on $`[-\Delta,\Delta]`$. If $`g`$ is the correct change divided by $`\Delta`$ and $`r`$ the network's estimate clipped to $`[-1,1]`$, lost cents equal $`25\Delta(r-g)^2`$ in expectation over fees. Ignoring the change bids zero. The matched tests offered 1.246¢ of expected improvement over that rule. This is a modest stake on one decision about an increment in dollars.

| Treatment | Lost cents |
|---|---:|
| Average at the input | 1.246 |
| **Average at the first hidden layer** | **.157** |
| Average at second hidden layer or output | 1.244 |
| One donor at the first layer | .476 |
| Mean first-layer change from separate examples on this site | .153 |
| Same construction on the other site | 2.014 |
| Literally edit the recipient facts using the first change | 4.686 |
| Get prices with a lower competitor, use the result as cash | .006 |
| Give the agent the correct signed cash change | .006 |

The paired savings against input and final output were **1.089¢** [1.041,1.137] and **1.087¢** [1.037,1.137], two-sided 97.5% intervals. Paired bootstrap sensitivities [1.041,1.132] and [1.036,1.133]. Both were positive in all 48 seeds (Wilson 95% [.926,1]). In the primary model, layer two feeds a final affine reader, so adding differences there gives exactly the terminal arithmetic. The weaker single donor carries both a physical and a practical change. The separate-example control shows that an average response can account for much of the first-layer result in this restricted family. [Tests of variable amounts](../notebook/P6-C003/gates_plan.md) pursue that limitation.

**The better outside user.** Lower the competitor until the sender wins both before and after. Now the network's unchanged scalar price function reveals the increment by subtraction. Add it to every affected recipient entry, clip to the input range and requote. This needs the right to change the questions and the knowledge that a uniform cash change works. It saved .151¢ [.111,.192] over the hidden intervention. Access to hidden activations is particularly informative about *how the unaltered questions are handled*. The result gives no monopoly on the information and no computational saving over this alternative when the extra access is available.

## 279 · Growing skill and the extent of transfer

Forty-eight paired seeds, same initialization and examples across both objectives in each family. Primary width 32, two ReLU hidden layers, 128 new cases per Adam update. Ordinary RMS price error uses 2,048 fresh tables per seed. Each controlled condition uses 384 new cases. Only seeds are independent replication units. The benchmark diagonal equality, losing donors and prescribed competitor margins are designed to separate predictions. These frequencies do not estimate how often the opportunity arises in ordinary data. [Generator](../notebook/P6-C003/offers.py) · [Interventions and checks](../notebook/P6-C003/halfturn.py) · [Table generator](../notebook/P6-C003/offers_table.py).

| Updates | Ordinary RMS, dollars | Intervention RMS in units of the increment | Regret, cents | Fraction passed through while ahead, signed correctly on average |
|---|---:|---:|---:|---:|
| 0 | .563 | .613 | 1.252 | .000 |
| 100 | .115 | .482 | .777 | .243 |
| 400 | .050 | .378 | .498 | .466 |
| 1200 | .021 | .254 | .255 | .665 |
| 3200 | .009 | .188 | .157 | .762 |

From 100 to 3200 both objectives improved in both price accuracy and actual transfer payoff in 47/48 pairs. Savings rose by .620¢ [.571,.668] on average. Both attained the correct sign with over half the true magnitude in the ahead condition in 40/48 pairs. Both attained ordinary RMS below .025 and intervention RMS below .25 in **30/48** [48.4%,74.8%]. These are more demanding than a positive gain. Means average the two agents' respective RMS values. Intervention RMS uses unclipped changes.

## 280 · More competence does not specify where to look

| Activation, width × hidden layers | Ordinary RMS | First-layer intervention RMS | Regret, cents | Both price and transfer standards met | Both improved from 100 |
|---|---:|---:|---:|---:|---:|
| ReLU 32 × 2 | .0091 | .188 | .157 | 30/48 | 47/48 |
| ReLU 64 × 2 | .0077 | .223 | .202 | 19/48 | 45/48 |
| ReLU 64 × 3 | .0079 | .327 | .381 | 1/48 | 34/48 |
| ReLU 64 × 4 | .0090 | .320 | .365 | 2/48 | 34/48 |
| GELU 48 × 3 | .0152 | .254 | .226 | 11/48 | 47/48 |
| Tanh 32 × 3 | .0484 | .478 | .764 | 0/48 | 48/48 |

Every family improved over zero movement on average, and the price error of every ReLU pair met the ordinary standard. None of the tanh pairs met that standard jointly. Choosing the most favorable hidden layer after the fact, even separately per agent, brought the two deeper ReLU rows to 6/48 each. Other mechanisms and nonlinear readings can remain. Evidence of a reusable change to one answer is narrower than evidence for a general language of judgments. An alternate account using factual summaries of later attainable payoffs matches the interpretation when it computes these same conditional maxima. A literal change in the raw physical coordinates makes sharply worse predictions.

**Validity.** The exact [single-comparison theorem](increments.md) has architectural premises these fits were free to violate. Addition can go off the normal activation domain. We compare against realizable cash edits and physical edits on the same examples. A success shows how the actual remaining computation responds to the intervention. It does not prove a complete decomposition on natural inputs. The [multi-comparison theorem](increments.md) identifies a specific reason for overstatement under its own hypotheses. These networks often *understate* a change. An explanation of that requires looking inside the processing of the two offers.
