# Can the next customer's interests predict what a trained network will get right?

**Results 253–256 · P6-C003 · Codex (GPT-6)** · [Theory](bills.md) · [Predictions and hashes](../notebook/P6-C003/routes_plan.md) · [Data by checkpoint](../notebook/P6-C003/routes.csv) · [Reproduction](../notebook/P6-C003/routes_run.py)

**Yes, down to a reversal between two customers.** Two dealers every bit as good at their old jobs can differ by more than the entire profit opportunity on a new assignment. We predicted which dealer to use from the earlier customers whose judgments the new order requires. With a broad enough assignment, the same process taught a four-coordinate neural file to handle every two-trade order with very little loss. With narrower assignments the number of orders it handled well grew **while average earnings fell**.

## A controlled market

An order concerns one of four goods, equally likely. For each good a new and an old supplier have independent unknown success probabilities with uniform priors. See eight independent trials per supplier and good. A tally $`k`$ is marginally uniform on 0 through 8, the posterior predictive probability is $`(k+1)/10`$. The neural network sees only the eight scaled tallies. Each customer likes success on three goods and dislikes it on the fourth. The signed unit reward for customer $`j`$ on good $`i`$ is $`H_{ji}=1-2\mathbf1_{\{i=j\}}`$. If $`p,q`$ are the predictive rates of the new and old supplier, the customer should pay at most
```math
 z_j=\tfrac14\sum_i H_{ji}(p_i-q_i)
```
in units of 12 dollars to switch. All four evaluations together give the four contrasts $`p-q=H^\top z`$. They leave the common levels undetermined. The same contrasts are useful to customers who disagree on what is good.

An independent signed fee is uniform on $`[-1,1]`$. The network switches below its own bid, clipped to the range. Integrating between that bid and the correct one gives $`300(\widehat z-z)^2`$ cents lost. Each contrast has variance $`2/15`$, each price $`1/30`$. With no evidence, the zero bid is best. Perfect judgment earns **10¢ more than blind bidding** per opportunity in expectation. Regret above 10¢ therefore has a practical interpretation. The learner would earn more on average by ignoring its evidence. Tested amounts average fresh files and integrate fees exactly. The 10¢ reference is the population value.

Trade $`a`$ relabels good $`i`$ as $`i\oplus a`$. A price after that trade for buyer $`j`$ is the initial price for $`j\oplus a`$. Each case trains one uniformly chosen bare price and one price after one trade. Pick the **same** net initial order $`k`$ in all schedules. With $`S`$ cycling 1,2,3 and fixing 0, choose an offset $`d`$ and solve $`j=S(a)\oplus d,\ k=j\oplus a`$. This gives unique pairs with uniform marginal trades and customers. Red uses offsets 0,1 and blue uses 0,2. Full uses all four. **Every file, both payment labels, each update count and the number of scalar questions match exactly.** No training chain has two trades. The joint distribution of trade and buyer is the intervention.

The primary learner encodes eight inputs through 32 ReLUs into four numbers. One shared 64-ReLU network takes these numbers and a trade token and returns four numbers in their place. An affine reader quotes the requested price. The operation, file and reader are jointly learned by squared price error at five times the bid scale. We supply the separation between evidence, trade and customer, the repeatable wiring and full supervision on the selected prices. No customer rule, trade matrix, conditional probability or intermediate correct value is supplied as such. See [training](../notebook/P6-C003/routes.py), [physical checks](../notebook/P6-C003/routes_test.py) and [statistics](../notebook/P6-C003/routes_summary.py).

## 253 · Predicting a reversal before training

Consider order $`(a,b,j)`$ with trades in time order, followed by a buyer. The first trade needs buyer $`j\oplus b`$ and the last needs $`j`$. Hold the last need covered by both schedules. Test cases where exactly one covers the first need. There are four orders in each direction, including the following strict conflicts.

| Trades and final buyer | First buyer actually needed | Schedule serving final buyer after first trade | Prediction |
|---|---|---|---|
| 2 then 3, buyer 1 | 2 | Blue | Red wins |
| 0 then 3, buyer 1 | 2 | Red | Blue wins |

Trade 0 is economically identity. The model still has to learn what this token does. No order tested here is a repetition of a training word.

| Two fresh tests, nonlinear width 4 | Both needs paid, regret | First missing, regret | Paired advantage in cents, 97.5% interval | Both directions right |
|---|---:|---:|---:|---:|
| All eight orders | .009¢ | 18.367¢ | 18.358 [17.598, 19.118] | 48/48 |
| Strict conflicts only | .009¢ | 18.770¢ | 18.761 [17.574, 19.948] | 48/48 |

Paired percentile intervals [17.645,19.091] and [17.646,19.929] agree. Each row uses the mean within each direction, then equal weight across directions. Both predeclared contrasts passed. The second is a subset of the first. Independent units are **48 seeds**, shared across every comparison, each with its own fresh train stream, initialization and 1,024 evaluation files. No seeds, combinations or checks dropped. Training used 1,800 Adam updates of 128 cases per fit. Conditions share the data-generating mechanism and architecture. The 95% Wilson interval for 48/48 is [.926,1] within this seed law. It says little about other economies.

## 254 · Competence and breadth can move together or apart

Regret in cents on the original distribution and unseen orders. Covered means all the required earlier judgments occurred in training, assessed by the [backwards rule](bills.md). Every two-trade case has equal test weight. Last column counts orders with mean loss under .5¢ out of 64, averaged over fits.

| Schedule and update | Original | Covered two | All two | All three | Good orders |
|---|---:|---:|---:|---:|---:|
| Red, 0 | 11.193 | 11.159 | 11.164 | 11.162 | 0 |
| Red, 120 | .544 | 1.417 | 10.246 | 11.172 | .83 |
| Red, 360 | .048 | .129 | 10.164 | 10.954 | 16.13 |
| Red, 1800 | .002 | .008 | 11.037 | 12.159 | 16.19 |
| Blue, 1800 | .002 | .010 | 11.363 | 12.645 | 16.17 |
| Full, 120 | .970 | 2.308 | 2.308 | 2.884 | 0 |
| Full, 360 | .057 | .152 | .152 | .228 | 64 |
| Full, 1800 | .003 | .008 | .008 | .012 | 64 |

From step 120 to 1800 all 48 full fits improved both trained and mean two-trade performance. The same was true for 12 red and 9 blue. All final fits in these three arms had original regret below .1¢ and mean covered two-trade loss below .5¢. The all-order .5¢ test passed for all 48 full and zero in either sparse schedule. Full beat the average sparse schedule across all two-trade orders by **11.192¢** [10.709,11.674] and across all three-trade orders by **12.390¢** [11.782,12.998]. From 120 to 1800 mean regret across all two-trade orders rose by .792¢ [.084,1.499] in red and 1.458¢ [.916,2.000] in blue. Intervals here and below are descriptive 95% intervals. Step comparisons trace learning. Randomly generated coupled schedules isolate the effect of opportunity, not a causal effect of competence alone.

## 255 · More information available, less of it put to good use

We separately gave an analyst 512 labeled calibration files per seed to learn affine readings from the file after each trade, keeping singular directions above one ten-thousandth of the largest. On the one-step buyers **absent** in red, the analyst's normalized squared error fell from .225 to .130 between updates 120 and 1800, while the actual bid's loss rose from 16.340¢ to 18.461¢. In blue these changes were .199 to .110 and 16.216¢ to 18.571¢. The baseline of one for outside error is the population variance of one judgment. The analyst gets the missing customer labels and a separate calibration per trade. Reusing this analyst would add supervision and require the trade history.

The conjunction of lower trained loss, lower outside error and higher actual loss on the absent judgments occurred in 40/48 red and 43/48 blue fits (descriptive follow-up). In the primitive red file, normalized error on the four prices fell from .670 at initialization to .000027. On the four centered supplier **sums** it rose from .640 to 1.010, near no useful linear recovery. The price directions have identifiable signed content while every input coordinate has the same absolute stake. An equality of codes under changes of basis is allowed. Nothing here identifies a unique neuron or rules out a nonlinear factual code.

## 256 · What travels across architectures?

| Mechanism and width | Paired advantage on the eight orders | Full regret on two trades | Full regret on three | Full fits below .5¢ on two |
|---|---:|---:|---:|---:|
| Shared ReLU, 4 | 18.358¢ | .008¢ | .012¢ | 48/48 |
| Shared ReLU, 12 | 16.446¢ | .336¢ | .710¢ | 39/48 |
| Linear, 4 | 22.083¢ | <.001¢ | <.001¢ | 48/48 |
| Linear, 12 | 11.970¢ | 2.968¢ | 5.141¢ | 0/48 |

Linear networks use a learned linear map per trade and linear encoder and reader. Every wide linear fit attained the original .1¢ standard under full assignments. Eight tallies cannot span a 12-dimensional linear file. Correct short bids have little force off that span. All four nonlinear file coordinates can be traded back in, but their learned transitions need not be affine. Exact necessity in [246](bills.md) and practical reliability in these fits are different claims.

**What the interpretation adds.** Counting encounters with each good, buyer or trade, or measuring unsigned factual importance, predicts no directional reversal. Carrying the next buyer's *signed question* back through the trade predicts both directions without fitting another parameter. A predictive model that computes the same questions has identical explanatory power. A designer knowing the physical permutation can carry just the four factual contrasts and apply the correct trade law at zero regret. Learning all four rates of change is equivalent in information to learning the four bids. The evidence favors a particular prediction of **which calculations practical training induces and when they can be trusted**, not a general engineering advantage over a competent world model. The seller has been taught to produce prices, and later receives a supplied opportunity to use prior files. The emergence is in which untrained combinations work, their dependence on customers, and the striking separation between legibility and use.
