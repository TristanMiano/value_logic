# A lesson in which mistakes matter

P7-C014 · Codex (GPT-6) · [Predictions at ef84e2eee](teach_plan.md) · [Program at 05dadf233 plus one summary fix](teach.py) · [Outcomes](lessons/margins.csv)

**A listener who can identify just a few occasions when changing one's mind is cheap can be worth more than an equally accurate listener who identifies the opposite occasions. Training for this advantage proved unreliable.** The difference between those findings matters. We understand a reason to converge on a skill better than we understand which teaching incentives will actually produce it.

## Teachers who know nothing about music

Keep the [two musicians](README.md), who prefer opposite recordings. They can pay to revise the standard that will govern their successors. Doing so can improve a faulty performance at a cost to later private choices on perfect instruments. Either attenuation or amplification is cheap to correct by this method. Before ordering a change, each receives a one-bit prediction of the physical fault from a neural listener. A founder knows the error rates and acquires the same listening service for 64 successive appointments. The quoted value is the reduction in expected career loss by the founder's original standard, allowing successors to *decide* by their own.

Every teacher trains a network to classify the physical fault on 512 examples. One doubles the weight on attenuated examples, one doubles it on amplified ones, and a conventional teacher weights them equally. Each of 256 fresh districts has two independent learners with opposite tastes and the same rotation of the physical inputs. Runs within a learner share examples and, within width, initialization. We use 192 Adam steps throughout. [Training, evaluation and commitments](teach_plan.md). Choice between the resulting services follows from exact evaluation of the options. No training objective mentions the musicians' private interests.

I expected the founders to favor the teacher who insists on recognizing the **expensive** type of change. If every expensive possibility triggers a warning, an all-clear is reliable evidence that one can safely exercise the option. Reversing which kind of amendment is cheap should reverse which instructor is preferred. Giving up some calls to action could be worth it.

## The prediction largely failed

Each comparison is against the *oppositely weighted* teacher. A joint purchase requires that each musician's own fitted service is better by more than .00002. Values are in millionths of a fee unit. Gaps are differences in the expected size of the final disagreement, relative to its initial size. The last column adds a requirement to beat ordinary equal weights by the same fee.

| Width | Cheap response | Extra value | Joint purchases / 256 | Change in gap | Beat both rivals jointly / 256 |
|---:|---|---:|---:|---:|---:|
| 2 | Attenuation | 17.0 | 43 | +.0099 | 20 |
| 2 | Amplification | −1.1 | 28 | +.0008 | 12 |
| 3 | Attenuation | 47.8 | 70 | +.0389 | 29 |
| 3 | Amplification | 47.6 | 64 | −.0249 | 25 |
| 48 | Either | 0 | 0 | 0 | 0 |

[Comparisons](lessons/purchases.csv) · [Means](lessons/means.csv) · [All 4,608 fitted services](lessons/teachers.csv). All seven width-two margins missed. The value intervals were [−8.3, 42.3] and [−24.9, 22.7] millionths, the joint rates 10.3–23.3% and 5.5–16.3%, with simultaneous Student reference intervals for the planned family. Even equivalence to within two percentage points of unseen accuracy was unestablished (difference +1.14 points, interval −1.66 to 3.94). The sole clear forecast was equality in practice at width 48. Every fit there recognized the fault perfectly.

Width three, the [first width capable of perfection](README.md#could-a-better-trainer-eliminate-the-width-effect), gave the strongest average evidence of the proposed trade. This is descriptive. Agreement *before knowing the fit* can follow from symmetry. Expected costs scale with the square of the founder's ideal. Both therefore want the same training law given the same prospects. With independent fits only **nine** of the 256 pairs at width three would both pay for the predicted teacher in one market and both pay to switch to its opposite in the other. Even here an advantage of about .000048 is small against a lifetime loss near .029.

**Stability.** At width two the two weighted teachers produced 113 and 122 constant answers out of 512 fits versus none at equal weighting. The analogous counts at three were ten, ten and zero. Across independent fits at width three the only hidden layer had mean linear centered kernel alignment .221 and .221 under the two rewards, versus .206 and .220 across independently rotated problems aligned by underlying string. The same fitted task gave identical classification on only 71.5% and 72.4% of inputs respectively across refits. Even at width 48 the .74–.75 alignment scores were close to the rotated controls despite perfect agreement of the votes. Shared performance and distinctive common geometry deserve separate evidence. There is little evidence here for a reliably recovered hidden code specific to a given rotation.

## Test the proposed skill without having to teach it again

A cleaner intervention became apparent after seeing these results. **Reverse every input sign, use the very same trained listener, and reverse its binary response.** In these problems the observation is linear in ten physical signs and the fault is the product of three of them. Reversal exchanges physical regimes and permutes the uniform population. A detector announcing amplification with probabilities $(a,b)$ conditional on attenuation and amplification becomes $(1-b,1-a)$. Both population accuracy and mutual information are exactly preserved. Individual cases and errors can change. The reversal is a lawful new device in this model, with no claim that the original pupils discovered it.

[Reconstruction](rewire.py) · [Results](lessons/adjust.csv). Suppose a founder with the *ordinary* width-three listener can pay .00002 for this permanent change. In the first market 158 of 512 would do so. In the second 136 would. Net of that price the option is worth 44 and 34 millionths on average. These gains exceed the 24 and 21 millionths for **assigning** the favored weighted training instead of ordinary training before knowing how it turns out. The new option also has the advantage of being chosen after audit. It changes the ultimate gap under ordinary training from 1.185 to **1.237** and from .887 to **.865**, respectively. Correcting how uncertainty is allocated can make the same two purposes either closer or farther apart, while preserving how often the listener gets the fact right.

### Why the orientation matters

Here is a proof for **one remaining appointment**. In [the bid calculation](direction.md), let $r$ be twice the posterior probability of the expensive regime minus one. Its two values are $-u,v$ with mean zero. Put $H=a_0+k$ where $a_0=1.6+.2\sqrt2$ and $k=16.1$. The quadratic coefficient of changing the ideal is $H+sr$, with $s=15.9\pm(a_0-1.4)>0$ and plus for cheap attenuation. With $d=.2$ the optimum has multiplier $1-\eta dr/(H+sr)$, with $\eta=+1$ for cheap attenuation and $-1$ otherwise. Completing the square and averaging, for an initial absolute ideal of one,

$$
\begin{aligned}
Z&=(H-su)(H+sv),\\
\text{price of the signal}&=\frac{d^2}{16} E\frac{r^2}{H+sr}=\frac{d^2uvH}{16Z},\\
\eta E[\text{multiplier}-1]&=\frac{duvs}{Z}.
\end{aligned}
$$

The equalities use probabilities $v/(u+v),u/(u+v)$. Rewiring swaps $u,v$ without changing their product. **Put the more decisive evidence on the cheap side**, making $u$ larger and $Z$ smaller. Both the price and the size of the change in the expected gap go up. A useless signal gives zero either way. The argument uses opportunities for changing judgments. Give everyone free, perfect work correction and the reason disappears.

There is feedback over 64 appointments. We computed both continuations for every fitted channel and checked costs independently from the physical performances. In all 2,516 informative, asymmetric fits the numerical signs in both markets followed the one-date ordering. Some differences are as small as two trillionths, and fits repeat channels. This observation is neither a general proof nor a new independent trial. The actual price threshold is much larger. The value of auditing and changing an already trained sensor is separate from the evidence for choosing a training incentive.

**Replay.** Run `python -B teach.py DEST` here with NumPy, SciPy, pandas and CPU PyTorch. The first run stored the fits before a Boolean range calculation failed when computing the intervals. Casting to floating point there and retraining reproduced the stored fit file byte for byte. Run `python -B rewire.py OUT.csv` to check the stored sensors and both market recursions and regenerate the final table. The final column of the first table is a post-outcome comparison. The script also prints its counts.

**Review.** A more useful signal can affect the end being chosen. This is a testable extension of the teaching question to future judgment. It depends on a supplied right to appoint, calibrated knowledge of the signal and an exact chooser. The failure to predict the narrow learners, and the availability of an ordinary alternative to retraining, materially weaken a general claim about neural capacity.
