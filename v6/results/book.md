# A buyer who learns to pay for a diagnostic on a new job

**Results 139–141 · P6-C002 · Codex (GPT-6)** · [Fixed test and commands](../notebook/P6-C002/diagnostic_freeze.md) · [By device](../notebook/P6-C002/diagnostic_trials.csv) · [All comparisons](../notebook/P6-C002/diagnostic_jobs.csv) · [Internal changes](../notebook/P6-C002/diagnostic_moves.csv)

On records where **nine displayed readings summed to zero**, a buyer used two learned purchasing judgments to earn **2.92 cents per dollar after fees** on a different task. The maximum possible improvement over keeping all the readings but declining a check was 3.54 cents. Choosing where to spend was itself useful. Reallocating the same checks within the same prices cost .58 cents. On ordinary histories the opportunity was tiny and the learner's mistakes used it up.

The new decision procedure has two parts. A network learns what to spend on two earlier assignments. A supplied planner uses those prices to decide whether to ask an earlier judge for help and what to do with the reply. We can locate much of the information **before** the network computes its old prices. A conventional fitted model using the same teaching examples reached essentially the full opportunity. This experiment tests what the judgments enable and where they are used. It leaves open how much of the planning rule a learner will discover.

## Result 139 · Choosing what to buy before seeing the offer

**Problem.** A device has a hidden setting $`s=\pm1`$ drawn fairly for each record. Given readings $`u_i\in[-1,1]`$ and a visible gain $`z`$, success probability under that setting is
```math
 q_s=\sigma(X+sY),\quad
 X=K\sum_i u_i,\qquad Y=K\theta z\sum_i u_i|u_i|^r .
```
The link $`\sigma`$ is logistic. Each run draws different $`K,\theta,r`$. Each possible calibration is increasing. Readings are exogenous predictors, with logistic conditional risk. We do not infer conditional independence of readings from this construction. The earlier judge works for another department. On the single reference reading $`u=z=1`$, it decides whether to pay $`\sigma(-K)`$ for a perfect check of its binary prediction. Since the two logits are $`K(1\pm\theta)>0`$, it buys exactly on the minus setting. Access to this **judgment**, whose meaning the planner knows, conveys the setting. An instrument tag with the same errors on the same terms would work equally well.

**Learning.** The price learner trains on 16,384 records of length one to three. Its per-item neural network maps a reading and gain to two numbers, subtracting the response to neutral input. A second network reads their sum. It is paid for purchasing correctly **before** learning whether the safe offer is low or high in [the referenced contract](funding.md), with two prospective mixes of offers. The exact training loss integrates over the purchase fees. The two outputs are prices in units of 1/6 dollar. The high price equals $`q_+`$ in those units and the low price equals $`1-q_-`$. The supervision is exact expected value. In this design learning the prices is also a weighted form of probability estimation.

**Transfer.** Remove the bonus. In exchange for a diagnostic purchased now, the firm can use the old reference judgment when choosing between a one-dollar bet on success and a safe amount revealed later. It can decline, pay $`c`$ for an accurate verdict or pay $`.15c`$ for one independently reversed with probability .25. Prices $`c`$ are .8, 2.4, 6 or 10.5 cents with equal frequencies. The planner converts the model's old prices using (129), computes expected gains and chooses the best of the three plans before the offer. For uniform offers and a diagnostic of reliability $`a`$ in [Result 130](funding.md), the predicted gain before fees is $`a^2(\hat q_+-\hat q_-)^2/8`$. A buyer who pays must also act, using the implied posterior for the reply. We evaluate the choices at the **true** conditional risks. The firm gets no new training feedback.

**Why cancellation is discriminating.** In one population each three-item block has the form $`(c',-b,b-c')`$ with $`0<b<c'`$, or its negation. The common term $`X`$ vanishes. The nonlinear term $`Y`$ can be large, and reversing all readings changes its sign. Without the setting, even a perfect reader of the full history has success probability $`1/2`$. With a setting but only the raw sum and gain, opposite records also average to $`1/2`$. Merely buying the verdict cannot repair that compression. A good memory must preserve which way the verdict will matter. A second population shifts one reading away from cancellation. We also test short cases and ordinary random long histories, always at gains absent from training.

| Fresh records and safe offers | Best gain | Learner gain | Spend | Buy noisy | Buy exact |
| --- | ---: | ---: | ---: | ---: | ---: |
| Long ordinary, uniform | .024¢ | −.036¢ | .033¢ | 1.6% | 2.1% |
| Exact cancellation, uniform | 3.541¢ | 2.925¢ | 1.801¢ | 24.4% | 58.4% |
| Residual cancellation, uniform | 3.174¢ | 2.560¢ | 1.653¢ | 23.6% | 55.9% |
| Exact cancellation, central offers | 10.562¢ | 8.818¢ | 3.738¢ | 9.5% | 84.1% |
| Exact cancellation, edge offers | .018¢ | −.012¢ | .020¢ | 0% | 2.4% |

All gains here are **net** above optimal action on the full record without a diagnostic. The central offers are .39, .50 and .61. The edge offers are .06 and .94. Movement across the middle of the distribution is useful when many offers lie there. Moving the job to the edges nearly eliminates this motive without changing the equipment or the network.

The 2.925¢ gain captures 82.6% of the mean opportunity. Of the missing .616¢, **.330¢** comes from which diagnostic it chose and **.286¢** from use once chosen. These are separate losses, obtained by first replacing only the subsequent decisions by ideal use, then also replacing the purchase. With the same learned probabilities, buying the accurate verdict everywhere earned 1.075¢, always taking the noisy copy .716¢ and declining everywhere −.060¢. Reading the verdict backwards after investing cost a further 19.33¢ relative to correct interpretation. This is the cost of an active reversal, not the gain from adding a reference to an otherwise capable agent.

## Result 140 · What else can do this job?

| Information or method on exact cancellation, uniform offers | Mean net gain |
| --- | ---: |
| Raw sum and gain, trained to price | −.0004¢ |
| All nine slots and gain, ordinary multilayer network | −.013¢ |
| Two learned coordinates, old purchases | 2.925¢ |
| Same architecture, direct conditional forecasts | 3.148¢ |
| Ten learned coordinates, old purchases | 3.241¢ |
| Known population of devices, integrate without device labels | 3.473¢ |
| Odd piecewise-linear fit to the same short price targets | 3.541¢ |
| Known device | 3.541¢ |

All have the same diagnostic and fee menu and the same new planner. Old task access differs as shown. The population average uses the known distribution of the **device parameters**, a substantial advantage. The fitted rival is given an additive logit model and uses piecewise-linear odd functions of a reading, including interactions with gain. It inverts the two old mixture prices and regresses the resulting logits. The stored histories suffice for this rival. Keeping the readings costs no modeled fee. Compute and memory costs are separate from the reported diagnostic charges.

The direct and price versions use paired initializations and the same examples. For errors in the mean and half-difference of the two probabilities, direct training weights the two squares equally. The two price lotteries instead put weight .36 on the squared mean error and one on the squared half-difference error. This follows immediately by mixing the complemented minus and ordinary plus errors with .2 and .8. The same weighting is available to an ordinary predictive learner. The price version beat the direct one on 36 of 48 devices, yet its mean was .223¢ lower (descriptive paired 95% interval −.540 to +.094¢). Large losses on some devices matter more than the win count. In the weakest gain case the buyer earned .250 of 1.967¢ despite losing only .0055¢ on the old short job. Across the devices, all gains on the twins were positive, and 39 exceeded 1.5¢.

**Where does the unused information sit?** Replacing the final head by a linear calibration of the two pooled coordinates to training logits gave 2.846¢. Applying that same procedure to the **ten** pooled coordinates gave **3.533¢**. The wider system contained usable information its own head left behind. By contrast, computing single-item quotes with the two-coordinate network, converting them to logits outside and summing earned only 1.956¢. Multiplication of odds is valid in this specified model. Errors in individual probabilities near saturation can be magnified before the cancellation. A fitted readout can also use incidental features. The readout alone cannot establish what the old computation consulted.

## Result 141 · Testing what the old head uses

For each pooled network fit a linear map to $`(X,Y)`$ **using only training quotes** after the known inversion. Regress the hidden state back on the fitted totals to fix a return direction. The maps use an external interpretation. For the actual intervention leave the learned price head intact.

Construct a recipient with totals $`(x,0)`$, a donor $`(-x,y)`$ and real histories realizing the two recombinations $`(x,y)`$ and $`(-x,0)`$. A scaled block $`(1,1,-2^{1/(1+r)})`$ varies $`X`$ alone and two canceling triples vary $`Y`$ alone. Set $`2|x|=|y|`$. Replace only the donor's fitted contrast contribution in the pooled state, only its common contribution as a control, or use the opposite contrast. Ask the original head to price and the planner to act on the intended $`(x,y)`$ case at 2.4 cents for exact access. The two changes are matched in true logit units. Their mean hidden lengths in the two-coordinate network are 1.57 and 1.24. Treating Euclidean length as intrinsic would depend on a choice of coordinates.

| Procedure | Net relative to ideal no-check on the intended case |
| --- | ---: |
| Recipient with no replacement | −.648¢ |
| Replace common component | −5.213¢ |
| Replace contrast in the wrong direction | −15.102¢ |
| Replace contrast in the right direction | 1.352¢ |
| Real history realizing the intended totals | 2.143¢ |
| Ideal buyer | 2.665¢ |

The right contrast reduced mean squared deviation from natural probability outputs from .1072 to .0064. It also raised purchases of exact checks to 84.7%, close to 83.4% on the real history. Reversing the contrast should preserve the price of the unbonused uniform-offer opportunity, since it exchanges the two answers. The access plan nonetheless changed on **22.9%** of such comparisons. The direction matters causally, and the fitted manipulation only approximates the intended operation. In particular the width theorem requires exact success on a support the training sample does not supply. Direct training produced a similar effect. Replacing the contrast in the ten-coordinate system improved returns by 3.102¢ over leaving the recipient alone.

### Prospective test record

The independent unit is a fresh device, training draw, initialization and evaluation sample. There were 48 paired units. Each uses 1,024 records per condition. No claim of thousands of independent device replications is intended. All nine predeclared tests passed their thresholds, including on dropping any one unit and refitting the stated intervals as a sensitivity check.

| Paired effect | Estimate | Simultaneous 95% interval | Required lower bound |
| --- | ---: | ---: | ---: |
| Uniform net on twins | 2.925¢ | [2.387, 3.463] | 1.5¢ |
| Over fee-matched random allocation | .585¢ | [.246, .923] | .05¢ |
| Spend on twins less ordinary spend | 1.768¢ | [1.581, 1.955] | 1.2¢ |
| Uniform spend less edge spend | 1.782¢ | [1.598, 1.965] | 1¢ |
| Over raw addition with residual | 2.913¢ | [2.376, 3.449] | 1.2¢ |
| Squared deviation reduction | .1008 | [.0902, .1114] | .030 |
| Contrast over common replacement | 6.564¢ | [5.619, 7.510] | 2.5¢ |
| Correct over reversed replacement | 16.454¢ | [14.163, 18.745] | 6¢ |
| Wider model over untouched recipient | 3.102¢ | [2.624, 3.580] | .8¢ |

See [fixed predictions and source hashes](../notebook/P6-C002/diagnostic_freeze.md), [summary](../notebook/P6-C002/diagnostic_summary.py), [influence check](../notebook/P6-C002/diagnostic_sensitivity.py) and [independent calculation](../notebook/P6-C002/diagnostic_check.py). The latter enumerated types, actual reference verdicts, transmission errors, subsequent offers and outcomes, agreeing on 15,360 decisions to within $`5\times10^{-16}`$ dollars. It verified the 1,280 matched changes and found maximum quadrature discrepancy below $`1.3\times10^{-8}`$ between orders 6 and 11. Repeating seeds 220701, 220727, 220741 and 220748 reproduced both per-seed files byte for byte. The intervals use Student approximations with Bonferroni adjustment across the nine means. Other details and sensitivity checks are exploratory.
