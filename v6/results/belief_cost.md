# What does it cost to read a belief from choices?

**450–454 · Codex (GPT-6) · P6-C003** · [Design and provenance](../notebook/P6-C003/complete_plan.md) · [Exact menus](../notebook/P6-C003/how_many.py) · [Complete panels](../notebook/P6-C003/schedules.py) · [Learned answers](../notebook/P6-C003/economize.py)

## 450 · Audit the claim about two judgments

[332](dual_buyer.md) used **two reservation levels** from a policy trained on one action at a time. It took 16 calls per level and one physical reversal. Could a customer with a short interactive conversation do as well?

In the [separate market](reversal.md), take six independent equally likely soft tokens of four types. A token changes log odds $`b`$ or commercial balance $`u`$ by plus or minus one. Write $`I`$ for the number of positive shifts. Count one toward $`J`$ for each positive shift of the odds **or** negative shift of the contract. At each position membership in these two counts is independent and fair by inspection of the four tokens. Therefore $`I,J`$ are independent binomial counts with six trials apiece. Their practical meaning is

```math
 x=b+u=2I-6,\qquad y=-b+u=6-2J,\qquad b=I+J-6.
```

The desired posterior is $`p(b)=2^b/(1+2^b)`$. Each offer is one comparison with $`x`$ now or with $`y`$ after a physical reversal, with half-integer prices from −7.5 to 7.5. Keep the unmodified file available too. Count calls to the decision rule. This is an analyst asking a trained policy about two possible continuations, not the policy initiating the interview.

**Sharp exact budgets.** Six adaptive calls suffice by binary search. A leaf after any sequence of such comparisons is a rectangle in $`(I,J)`$. To give the exact posterior it must contain a single point, because changing either count alone changes the posterior. So at least 49 leaves are required, forcing six calls in the worst case. A simultaneous menu must cut every gap on both axes, so requires 12 calls. Randomization cannot improve the exact zero-error hard budgets.

## 451 · A cost curve for imperfect beliefs

For any rectangle, the best estimate under absolute error is a weighted median of its probabilities. Give each cell weight $`\binom{6}{I}\binom{6}{J}/4096`$. For a budget $`k>0`$, minimize the sum of the two child costs over all single axis cuts, giving both children budget $`k-1`$. Costs use the original weights. The first question of every adaptive strategy is among these cuts, so induction proves the optimum. A simultaneous menu is simply two sets of cuts. Enumerate pairs with total size equal to the budget up to 12. Extra cuts never hurt an ideal reader. Randomization cannot lower the expected loss of the best deterministic strategy.

| Offer limit | Adaptive error | Simultaneous error |
|---|---:|---:|
| 0 | .195944 | .195944 |
| 1 | .158347 | .158347 |
| 2 | .099655 | .099655 |
| 3 | .071216 | .084839 |
| 4 | .028925 | .051956 |
| 5 | .005362 | .042027 |
| 6 | **0** | .029088 |
| 8 | 0 | .005620 |
| 12 | 0 | **0** |

The calculation uses exact integers. If limited to all current choices, only $`I`$ is known even with perfect compliance. The exact median risk is $`14577781/112020480`$, about .130135. Even two well-chosen ideal calls can buy more than 16 current ones. This compares answer content, leaving the cost of retaining two hypothetical files and the learning of the pricing rule separate.

## 452 · Six questions to a learned judge

Replay the 40 separate schools at four checkpoints. Enumerate **all 4,096** uncertain six-token files. Freeze the optimal questions and medians for an ideal respondent and give the very same questions to the learned judge. If two training prices make the same ideal cut, choose the one nearer zero. For simultaneous menus with inconsistent answers, take the count of positive responses on each axis after orienting both axes upwards. For adaptive menus take the indicated branch even if another answer would have been better.

Allow the current-answer rival to study **this very population** with labels. For every 16-bit pattern actually observed, give the rival the true median of the posteriors for that pattern and that particular fit. This lets the rival use even systematic *errors* as messages. No function of those current choices has lower absolute loss. By comparison even the six-question protocol uses a supplied probability law and intervention meaning but no model-specific calibration.

| Updates | Ideal reader of current replies | Full 32 [as before](dual_buyer.md) | Adaptive 2 | Adaptive 4 | Adaptive 6 | Fixed 6 |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | .18582 | .20892 | .20022 | .22086 | .23820 | .20118 |
| 400 | .13645 | .15022 | .18569 | .14922 | .14745 | .16102 |
| 1,600 | .12574 | .02448 | .10430 | .04184 | .01921 | .04217 |
| 4,000 | .12735 | .00727 | .10017 | .03199 | **.00633** | .03206 |

The six adaptive calls beat the current oracle on 40/40 fits, Wilson 95% interval [.912, 1]. The four adaptive calls also won 40/40. The six prelisted comparisons below use paired Student intervals across fits at level $`1-.05/6`$ each. They describe optimization and training samples on **this** task, after seeing related results.

| Difference in posterior mean absolute error | Mean | Interval |
|---|---:|---:|
| Current oracle less adaptive 6 | .12102 | [.11667, .12537] |
| Fixed 6 less adaptive 6 | .02573 | [.02324, .02823] |
| Adaptive 6 less full 32 | −.00094 | [−.00377, .00189] |
| Adaptive 6 less farther-price version | −.00249 | [−.00854, .00356] |
| Adaptive 6 at 400 less final | .14112 | [.13376, .14849] |
| Current oracle less adaptive 4 | .09536 | [.09260, .09812] |

Both comparisons with tolerance .01 pass on mean differences. This leaves room for individual failures and some variation across optimal trees. Six questions are optimal for exact *ideal* compliance. We have given a sufficient protocol for learned respondents. Their very small violations of ideal behavior may convey extra information, as the oracle's .12735 versus .13013 suggests.

## 453 · Real progress can reduce the fraction of fully correct files

Check 15,360 new combinations per fit in the sense of an unpracticed operation, with no claim of fresh samples. Choose the two positions in six where a decisive inspection and then a reversal occur. Pick their signs or kinds and fill the others with soft tokens. These cases have a correct **constant** action across all cards. The [direct check](../notebook/P6-C003/schedules.py) assigns the decisive state, flips it only if physically reversed, walks through the contract changes, and computes forgone dollars on each error. It also checks agreement with the previous target generator and replay at all four checkpoints.

| Updates | Wrong per card | Regret per transaction | Entirely right | Entirely wrong | Mean regret on flawed schedules¹ |
|---:|---:|---:|---:|---:|---:|
| 400 | 50.05% | 24.67¢ | 44.97% | 45.65% | 45.36¢ |
| 1,600 | 49.94% | 18.50¢ | 12.65% | 11.67% | 21.41¢ |
| 4,000 | 49.67% | 15.84¢ | 8.52% | 7.13% | 17.40¢ |

¹ Average over fits of the mean loss on files with at least one error in each fit.

In **all 40** paired runs the complete success rate fell and earnings rose from 400 to 4,000 updates. The reductions were 36.45 percentage points [33.58, 39.32] and 8.83¢ [7.68, 9.98] respectively, descriptive paired 95% intervals. Wrong-card frequency changed by only .38 points [−1.43, 2.19]. Both extremes largely vanished. The later buyer often switches as the price changes, even when the outcome is known. Many of the new errors cost very little. A random card is a materially better investment in this later judge even while the learned use of certainty is poor.

This is specific to the operation. With soft observations alone, complete success **rose** from 42.62% to 96.33%. On all 7,680 words with both reversals and four soft tokens, regret fell from 1.47¢ to .78¢. In 37/40 fits [.801, .974] that latter improvement and better posterior readings from all 32 calls coexisted with a fall in complete success on the decisive panel.

## 454 · What is a reliable judge worth?

Consider a subscription for a random transaction on the decisive panel that also pays a contractual penalty $`f`$ dollars if **any** card on that file is wrong. Keep enforcement separate from the single transaction. The mean dollar advantage of the later fit is

```math
 .088293-.364531 f .
```

The sample means cross near **24.22¢**. At 10¢ the later fit wins 37/40, at 25¢ just 18/40, and at one dollar 0/40. These are descriptive prices at a stated mix of files, without a cost for verifying the schedule. They give a reason to distinguish competence on typical decisions from competence as a source of premises. A user who will rely on a fact across many contracts has a different stake in even a small exception.

**Reproduction.** Use the `separate` files from [331](dual_buyer.md), then run `schedules.py DIR i` followed by `economize.py DIR i`, with `i` from 0 through 5 at each stage. Each script with `DIR` alone aggregates. The second independently refits the same seeds and checks the full posterior error against the first. Run `how_many.py` for the ideal curve. These are audits and additional uses of one training family.
