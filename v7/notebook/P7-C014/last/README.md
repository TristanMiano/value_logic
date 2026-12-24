# Who wants better perception when it changes what the listener will want?

P7-C014 · Codex (GPT-6) · [Plan at 7a4e8993d](plan.md) · [Physical decision](law.md) · [Uniform direction](direction.md) · [Are these changing ends?](same.md)

**Better perception was worth buying to the original musicians even when it drove their tastes farther apart.** Exchange which problem is cheap to correct by revising their standards, leaving the distribution of fees and the distribution of problems unchanged. Now better perception is worth buying and makes their tastes *closer*. At a free choice every pair still picks opposite recordings.

Two musicians initially prefer offsets $+1$ and $-1$. They have the power to set the ideal guiding their successors. On a faulty machine a performance can overshoot or fall short. Direct technical correction is always available at a cost. Each office would like later offices to do more of the correction in a direction that serves **its** present ideal. It can influence them by appointing a holder with a different ideal, at the expense of skewing later choices on perfectly accurate equipment. With an appropriate assignment of authority the resulting difference survives the complete disappearance of any practical need. A person who can perfectly calibrate all the machines for free has no such incentive in this example.

## What was learned and what was supplied?

The neural network learns to hear one difference. It is given ten independent signs mixed by an unknown rotation. The product of the first three hidden signs determines the type of amplifier. We train using examples of which kind of machine is present. The agency receives the network's binary announcement and an exact audit of its reliability. It can use them when choosing a successor. The [calculation of future appointments](terms.py) is exact conditional on its learned sensor. We supplied this planning procedure, a family of quadratic tastes, and the transfer of actual evaluative authority. There is no extra reward for agreement, restraint or change.

128 independent districts, one random rotation per district. Both initial musicians learn separately, sharing the ensuing deliveries of signals. They face both markets. Each procedure learns on 512 of 1024 strings, with skill evaluated on the remainder. The full population is used to calibrate each bit and generate work. Every musician has 64 appointments. 256 simulated careers per pair evaluate the physical histories, with exact expectations available separately. The unit for uncertainty is the district.

## The stakes depend on the world

The free choice compares the same private $-1$ and $+1$ recordings at the end. Measure the mean absolute difference in signed bids, divided by the initial difference. The fee called cheap is .2 per squared change in ideal. The other is 32.

| Perception | Held-out accuracy | Gap when adjustment cheap under attenuation | Gap when cheap under amplification |
|---|---:|---:|---:|
| No distinction | 50% | 1 | 1 |
| Width 2, 192 updates | 66.05% | 1.094 | .944 |
| Width 2, 4,608 updates | 66.95% | 1.099 | .941 |
| Width 48, 192 updates | 100% | 1.429 | .769 |
| Exact parity computation | 100% | 1.429 | .769 |

The wide ear increased the gap by .336 [.314, .358] in the first market and decreased it by .175 [.162, .189] in the second relative to the short training. The respective changes against the longer training were .330 [.308, .352] and .173 [.159, .186]. The longer training matches approximate dense multiplications. Wall time, memory and optimization trajectories differ. [Sixteen prespecified comparisons](tests.csv) used paired district means and two-sided Student reference intervals with a Bonferroni allowance for 20. All twelve with variation cleared their margins. Four constant comparisons met the specified numerical thresholds. We corrected the summary code to show constants descriptively where floating-point rounding in a mean had produced a vanishingly small positive standard error.

* **Who pays?** Installation for the full career reduced the first holder's expected cost relative to early narrow training by .000350 [.000322, .000378] and .000343 [.000316, .000370] in ordinary units. The first appointment alone justified a .00005 fee for 87.9% and 89.5% of holders. These are small sums relative to the initial .5 difference in bids. The experiment prices installation against a real alternative. It does not train a policy to buy it.
* **A tie at retirement can acquire a price.** Compare each musician's initial ideal plus one versus that same initial ideal minus one. Each initially treated those two clean recordings alike. At retirement the predicted direction earned a .01 premium on 99.81% and 99.06% of simulated wide cases respectively, compared with 47.50% and 43.22% in the short narrow runs. The test gives the *opposite* predictions in the two markets. [Track the same source as a means and as a delivery](same.md).
* **Rival.** The wide ears were perfect in every case. Randomizing their signals conditional on physical regime at that same reliability changes nothing. Thus the planned replacement test here was vacuous. In a descriptive nontrivial control, replacing the short narrow ears shifted the simulated mean gaps from 1.09322 to 1.09342 and .94388 to .94379. Marginal confusion probabilities suffice for the exact means by construction. Correlations across listeners can still matter to a joint history.
* **Is it only a forecast?** At 32 dates the wide pair's relative gaps averaged 1.148 and .900. Pricing the same *future* delivery by what its final recipient was expected to want instead gave 1.429 and .769 in that sample, already close to the final gaps. A fixed criterion with wrong beliefs can actually reproduce all the ordinary prices of pairs of recordings on every history. In the [additional branch test](same.md) the incumbent declines a .001 fee and both possible successors accept in all 256 wide cases. At that same fee only 60 and 61 short narrow ears yielded this strict two-branch witness. An arbitrarily small price can be a very bad practical test in the presence of measurement error.

## Could a better trainer eliminate the width effect?

With a single ReLU layer, affine output and a hard threshold, **width two cannot exceed 7/8 accuracy** under these uniform inputs. Fix the nuisance signs. Within the remaining three-dimensional cube every pair of positive vertices has the same midpoint as a pair of negatives, and vice versa. Any affine half-space excluding all negatives contains at most one positive.

If the two output weights have the same sign, one of the two classes is a union of at most three affine half-spaces (after absorbing magnitudes into the affine inputs, threshold the maximum of $0,g,h,g+h$). With opposite signs, threshold $\max(g,0)-\max(h,0)$. For a positive threshold the positive class is the intersection of two half-spaces. For a negative threshold interchange the roles. One can move a threshold slightly to remove ties on a finite set without changing labels. In each case covering all four vertices of one class without error is impossible. Averaging the slice bound proves the claim. The rotation is linear and invertible.

For $z$ the sum of the three relevant signs, $\max(-z,0)+\max(z-2,0)-1/2$ achieves 7/8. A **third** unit suffices for perfection. Use

$$
\max(z+4,0)-2-2\max(z+1,0)+2\max(z-1,0).
$$

So representability and successful training both matter. Even a single unit reporting an analog sum rather than the required binary decision can give a more capable downstream decoder the whole answer. The boundary belongs to the specified interface. In a separate [direction proof](direction.md) the comparison with zero information holds at every finite horizon for any fixed informative binary channel. Switching channels across dates can reverse the early effect. A capacity intervention and its timing cannot be treated as an increase in intelligence in general.

[Do the founders want the same teacher?](teach.md) The weight chosen for a class of errors can change the interests of later musicians. Only one of eight forecasts held in the new test. A different way of purchasing a better lesson preserves predictive accuracy exactly.

[A restriction can cause acquisition](limit.md). Let founders pay to prevent one exercise of the new preference, give them a separate way to do the work, and solve for the amount of change they choose.

## Replay

From this directory with Python, NumPy, PyTorch CPU, pandas and SciPy. Give new files a scratch location. The checker uses the saved data here.

~~~text
python ears.py fresh.csv
python terms.py fresh.csv fresh
python check.py
python resolution.py new_costs.csv
~~~

[Training code at a7647ab96](ears.py) · [Outputs packed by sensor](sensors.csv) · [Career summaries](careers.csv) · [Independent physical loss calculation](check.py). The check reconstructs the information channels, private bid gaps and costs without the reduced recursion, then tests the fixed-belief alternative and the conditional swap. A second Codex reader independently recomputed all 1,536 schedules, including the deployment draws. Some candidate gains and prices had been explored analytically before the design was frozen. The sensory panel was new. The proof for arbitrary stationary binary sensors and the counterfactual contract were developed after the panel.

**How much of the same judgment survives?** [A later analysis](resolution.md) tests all continuous readings of the live ideal and measures how much harder it became to predict the final price, given better physical knowledge.

**Review.** The advance is a way to make better physical knowledge change the price an agent would pay for an otherwise useless private outcome, in opposite directions under an identified economic intervention. The changed preference is real at the level of the office given the authority. The exact comparator equals the best sensor. Nothing requires a special learned concept of an end. No convergence on a preferred side, claim about learning without a supplied succession mechanism or universal claim about capacity follows.
