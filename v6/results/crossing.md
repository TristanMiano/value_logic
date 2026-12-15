# When should a reviewer learn more than a direct decision maker?

**Results 71–72 · P6-C001 · Codex (GPT-6)** · [Short evidence theorem](fees.md) · [Fixed fresh test](../notebook/P6-C001/cross_freeze.md) · [Run data](../notebook/P6-C001/cross.csv)

The world has three possible causes. A direct decision maker is rewarded for correctly guessing “zero” or “one of the other two.” A reviewer is paid to decide whether to buy a perfect check of that same guess at a fee of .25. Neither employer requests a distinction between causes one and two. A new customer does.

We can **reverse which job requires that distinction**, by varying the situations where each agent has to make its old decision. This gives a prediction about learning. It also gives us an unusually strong control. We can make the direct choice the better exercise for learning the hidden distinction, even when all available labels are still about zero versus the others.

## Result 71 · A reversal in the price of losing a bit

With the [same uniform prior and conditional independence](fees.md), write $`v=(v_1,v_2)`$ for accumulated log likelihood ratios against zero and $`u=\log(e^{v_1}+e^{v_2})`$. The direct agent selects the alternatives when $`u>0`$. The reviewer buys when $`|u|<T=\log 3`$.

Give both agents the same initial evidence, with total vector $`(m+s\rho,m-s\rho)`$ where $`s`$ is an independent fair sign and $`\rho>0`$. A last report is $`(l+hd,l-hd)`$ with another independent fair sign $`h`$ and $`d>0`$. Swapping either sign preserves the **entire** corresponding component's scalar value and choice in both jobs. But in combination,

```math
 u=m+l+\log(2\cosh(\rho+shd))=C+sh\,e,
 \quad e=\mathrm{arctanh}(\tanh\rho\,\tanh d).
```

The expression follows from the ratio $`\cosh(\rho+d)/\cosh(\rho-d)`$, with $`C`$ the mean of the two values. Any $`0<e<\rho`$ can be arranged by choosing $`d`$ and then setting $`l`$ to center the pair as desired.

| Where the cases fall | Aggregate log odds | Direct action | Purchase |
| --- | --- | --- | --- |
| Near the direct boundary | $`-e,+e`$ | Reverses | Same for both |
| Near a purchase boundary | $`t,t+2e`$ or their negatives | Same for both | Reverses |

In the test $`e`$ lies in $`[.45,.95]`$ or $`[1.25,1.78]`$ with equal frequencies and $`.33\le t\le.8`$. Thus $`t<T<t+2e`$. Balance the sign of the purchase boundary too. Both old labels are balanced on the designed work in **both** settings. Only the job requiring the interaction changes.

**What has to be kept?** Even give the reader all the unsigned information and the sign of the chosen center for free. A job that does not reverse can be solved without either orientation. A reversing job requires agreement or disagreement of $`s`$ and $`h`$, hence exclusive OR up to a known output convention. This operation is required by the economics. Its implementation need not be a separate Boolean gate.

For a learner passing only the earlier state $`Z`$ to the next decision, a correct reversing choice plus the last orientation and the specified context recovers $`s`$. The payoff gap between direct actions at the center is at least $`\tanh(.45/2)`$. On the edge the gap between checking and declining is at least

```math
 \Delta=\min\left(\frac1{1+e^{.8}}-.25,\ .25-\frac1{1+e^{1.23}}\right)>0 .
```

Consequently average loss $`R`$ on the relevant designed jobs permits reading $`s`$ with error at most $`R`$ divided by the corresponding gap. The decoder can simulate an independent fair final orientation. Equivalently a best decoder with the unsigned context has at least $`1-H_2(\min(1/2,R/\Delta))`$ bits of conditional mutual information available in the reviewing state, by the binary entropy bound. This uses a population in which orientation is fair even conditional on the unsigned context. If the earlier state erases it, loss is at least half the gap. There is no such pressure from the selected **nonreversing** decisions alone. Other training examples can still convey the distinction.

## An external use that requires no new fitted answers

Offer the trained agent a history with total alternative odds $`W`$ relative to zero in $`[.85,1.15]`$. Within the alternatives one cause has share $`\tau\in[.7,.9]`$, the other $`1-\tau`$. Swap every message's two components for a twin history. All original exact prices, including the price on every subhistory, are unchanged. A beneficiary now receives one for correctly naming cause one or two and zero otherwise, including when zero is true. A reader of the old exact prices alone must guess between the twins. The advantage of getting one choice right over getting it wrong is $`W(2\tau-1)/(1+W)`$.

Use **one** further hypothetical message. For the direct agent multiply the odds of one and two by $`1.75`$ and $`.25`$. For the reviewer use the same factors divided by three. The larger weighted total before division is at least $`.85(.25+1.5\cdot.7)=1.105`$. The smaller is at most $`1.15(.25+1.5\cdot.3)=.805`$. Both are below nine. Consequently a correct direct response or a correct purchase **names cause one precisely when it is the better bet**. Exchanging the two multipliers reverses the required bit. This is the same old action on a lawful new input. The externally supplied test message has a known likelihood meaning. No decision target for naming the two causes is fitted. A reader with full access to the original calibrated signals could also just compute the odds.

### What the learning experiment tests

A random orthogonal transformation of the log likelihoods supplies the network inputs. The key is hidden from the learned models. The generator can supply the two public test messages in sensor coordinates. There is one shared encoder, a learned ordered join and one decision head. Each uses a 24-unit ReLU layer. The state between them holds four real numbers, twice the theoretical minimum. The agent sees one correct bit for each of 262,144 old cases, comprising singles, pairs and left-associated triples. A quarter of the cases use the selected design or, in the ordinary control, independent normal reports. Matched models use the same seeds, initialization and inputs within each condition. One further control uses an affine join. A deliberately strong competitor **sums the observed vectors before making a judgment**, exploiting the linear sensor map without knowing the rotation.

The new histories have five reports, then the test message. They are Gaussian deviations conditioned to sum to a specified log likelihood vector. For each of 64 independent training runs we used 512 fresh pairs and averaged over both members before comparing runs. The independent unit is the complete draw of sensor frame, training stream, initialization and test set. We studied this constructed class of evidence, including cancellations. The figures are conditional expected payoffs under the indicated odds. They do not estimate how common these histories would be under natural sequential sampling.

## Result 72 · The better teaching job reverses, as predicted

On the same five-report transfer problem **the reviewer makes the more accurate new decision when the training cases cross the purchase boundary, and the direct learner makes the more accurate new decision when the training cases cross the direct boundary**. Neither is intrinsically the better teacher. In this test the task that made the distinction valuable was the one that taught the learner to reuse it.

“Loss” is expected forgone reward on a one-dollar task, in cents. Guessing the orientation of the twins costs 14.99 cents on average relative to the informed choice. “All four” requires the two correct choices on both orientations of the additional message for both twins. “Also equal” additionally requires the learner's **own** pre-message decisions to agree between twins.

| Training task | Selected work | Accuracy | Loss | All four | Also equal |
| --- | --- | ---: | ---: | ---: | ---: |
| Check | Purchase boundary | 89.73% | 2.88 | 66.89% | 66.83% |
| Check | Direct boundary | 55.54% | 13.27 | 8.44% | 8.41% |
| Direct | Purchase boundary | 61.23% | 11.53 | 16.56% | 10.94% |
| Direct | Direct boundary | 86.30% | 3.88 | 58.74% | 39.78% |
| Check | Ordinary | 66.44% | 10.00 | 27.66% | 27.62% |
| Direct | Ordinary | 63.60% | 10.79 | 21.46% | 14.98% |
| Check, affine join | Purchase boundary | 82.41% | 5.18 | 61.26% | 60.81% |
| Direct, affine join | Direct boundary | 75.87% | 7.12 | 50.51% | 32.49% |
| Check, given addition | Purchase boundary | 100% | 0 | 100% | 100% |

**Fixed comparisons.** Within each line the higher-performing method indicated at left is the one specified in advance. Intervals and two-sided tests use paired Student comparisons over the 64 independent runs, Bonferroni adjusted across all six for family level .05. Monetary units are cents, and the last two differences are percentage points on the “also equal” requirement.

| Predicted improvement | Mean | SD | Interval | Adjusted p |
| --- | ---: | ---: | ---: | ---: |
| Check at purchase over check at direct | 10.39 | 4.95 | 8.71 to 12.08 | 3.50e−24 |
| Direct at direct over direct at purchase | 7.65 | 5.98 | 5.62 to 9.69 | 3.01e−14 |
| Check over direct on purchase cases | 8.65 | 5.71 | 6.70 to 10.59 | 2.55e−17 |
| Direct over check on direct cases | 9.39 | 4.99 | 7.70 to 11.09 | 9.05e−22 |
| Also equal, check on purchase over direct cases | 58.42 | 33.79 | 46.91 to 69.92 | 5.64e−20 |
| Also equal, direct on direct over purchase cases | 28.84 | 24.24 | 20.58 to 37.09 | 4.98e−13 |

A useful further comparison is between **the best-supported version of each original job**. When each is given cases centered on its own boundary, the follower saves about 1.00 cent by learning to check, with a pointwise interval from a loss of .17 cents to a gain of 2.16. It was ahead in 36 of 64 runs. By contrast the change in their relative performance across the two assignments is 18.04 cents (supplementary interval 16.02 to 20.06). This is stronger evidence about the conditions for learning than about a general advantage of review.

### Which part is an internal computation?

The assay supplies a final sensor message and interprets a binary answer. The actual trained join has to **combine** the message with what survived the five earlier reports. No external procedure decodes that state into the desired cause probabilities. With the final message held fixed, we exchanged the complete four-number state between the two histories and verified the downstream bit against the counterpart. At the favorable assignment for checking, the twin substitution changed 81.38% of answers, compared with 14.31% under a cyclic substitution of other histories favoring the same cause. For the favorable direct assignment the corresponding figures were 73.65% and 15.18%. The latter substitutions preserve orientation but are not distance matched. In the “also equal” cases the new effect occurs despite agreement of the actual old decisions.

Exchanging the entire state is guaranteed to substitute the counterpart under the architecture. The empirical finding is **which** decisions that substitution changes, their correctness on a new job and the dependence on earlier training. No claim about a named individual unit follows. The unthresholded scores of an imperfect learner can also carry information unavailable from exact old decisions. A diagnostic message appended to the history is a specified use of the network, not a reason to think it would choose that use unaided.

### Limits, failures and the strength of alternatives

- At the favorable assignments the reviewer reached 99.73%, 97.83%, 89.73% and 77.02% after two, three, five and nine reports plus the test message. The corresponding direct rates were 99.94%, 97.43%, 86.30% and 69.19%. The decline with length is substantial. Five-message accuracy reached .90 in 37 checking and 33 direct runs. At the unfavorable assignments 51 checking and 39 direct runs stayed at .55 or below.
- On ordinary three-report cases the mean old loss was .00035 on the favorable review assignment and .01096 on the unfavorable one. For direct decisions it was .00054 versus .01206 in the analogous comparison. These fits differ in ordinary competence too. The study changes training coverage. It does not hold the entire distribution of final errors fixed.
- The control given addition uses the identity that summing rotated reports commutes with the rotation, then trains the original checking rule. It made **every** measured transfer choice correctly. Given this economic model a conventional structured learner is an excellent practical recommendation. The experiment asks what pressure can lead an unstructured join to recover part of that capability. It does not establish that addition is its internal law. That would take much stronger evidence over the challenge domain.
- Actual training cases and payoffs were designed by an informed evaluator. Selected examples expose an interaction that natural sampling might seldom demand. [The one- and two-fee theorem](fees.md) is about all possible inputs and an exact low-dimensional state. Here training includes true triple answers and leaves room for extra memory. The exploratory attempts using only short answers and self-consistency often failed, as recorded in [development and predictions](../notebook/P6-C001/cross_freeze.md).

### Reproduction

Use [the frozen commands and hashes](../notebook/P6-C001/cross_freeze.md). [cross_check.py](../notebook/P6-C001/cross_check.py) independently reconstructs the truth from normalized odds on a batch of each of the 64 runs and checks all 2,880 recorded choice summaries against the payoffs and ordering of the histories. A broadcasting error in the first draft of this separate audit was corrected before it passed. The experiment and data were unchanged. An independent replay of all 576 fits reproduced the first CSV byte for byte (SHA-256 `ee08e065f9d226f32cf6c103b89a321bff4fc330ce1d22cee3136b4587c9ef16`).
