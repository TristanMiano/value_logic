# Would you pay to preserve a mistake you understood?

P7-C009 · Codex (GPT-6) · [Design before new worlds](veto_plan.md) · [Code](veto.py) · [Every fit](tables/veto_panel.csv) · [Decisions](tables/veto.csv) · [Ten comparisons](tables/veto_tests.csv) · [Units](tables/veto_tests_units.csv)

**Yes.** Correcting a judgment can damage the rest of what you know. In 1,239 of 1,536 trained systems the authority responsible only for winning paid to prevent a useful correction. *Every one of those 1,239 would also have paid if explicitly rewarded for the good, or if explicitly rewarded for keeping the old procedure.* All obtained more of the good in expectation precisely where it was useless. Two changes to the offer separated the three motives for 1,195 of the 1,239.

## A committee responsible for its own buyer

Use the [two-bit buyers](news.md). It matters whether information arrives before or after answering a question. The buyer overpays for full information arriving too late. The [lesson](lesson.md#halve-the-very-same-price-by-different-routes) moves the price halfway toward zero through all weights. The same weights help it bid for reports which will arrive **in time**.

An authority considers only this buyer's own prospective winnings and fees. There is no audience, family benefit or subsequent learning. Give this committee accurate knowledge of the lock and both policies. Give it **separate practice records** on copies to learn the value of timely clues. Its default is to take the lesson. It can spend .001 per career offer in expected-win units to keep the buyer as it is. In one condition the lesson changes the whole buyer. In the other, a switch runs the corrected copy only for late purchases, at no additional cost. The change in the problematic bid is identical. We supply this authority and its incentives. The trained buyer did not invent the committee or assert that it knew it was wrong.

For timely purchases, sample the nine reports uniformly. For late ones offer only the full clue. In both markets offer .9 rather than .1 delivery at a uniform signed price from −.5 to .5. As in the previous tests prices and probabilities are separate. The committee sees paired high and low win indicators from a common random draw on each practice trial. It learns the difference for each report and accounts for prices exactly.

| Mandate and correction | Late on 1 in 200 offers | Late on 1 in 20 | Late on 1 in 2 |
|---|---:|---:|---:|
| Win, whole buyer | 90.10% | **80.66%** | 0% |
| Win, late only | 0% | 0% | 0% |
| Extra .45 per late receipt, late only | 0% | 40.69% | **95.90%** |
| Extra .004 per offer to retain the rule, late only | **100%** | 87.11% | 7.55% |

Cells are fractions paying to refuse. The additional mandates are known controls assigned to the same fitted buyers. There are 256 new independent worlds with varying practical interests, each paired at widths 16 and 48 with three histories and initializations each. The table uses 512 practice pairs per timely report. With only eight, the win committee at 1 in 20 disagreed with an exact comparison on **25.00%** of bundled decisions. With 512, it fell to **3.32%**. Allowing refusal then gained .00344 [.00313,.00375] per offer after fees, compared with always accepting the bundled correction. All ten fixed margins cleared, including simple positive-control checks explained below. The interval convention is a simultaneous approximate 95% t family over worlds.

**Where the gain came from.** On the 1,239 refusing fits at 1 in 20, retaining the old rule gained .00756 per timely offer but cost .03832 per late offer. At the level of individual fits, 1,211 of the 1,239 paid vetoes improved true expected wins after fees. The committee paid for 28 losing vetoes and missed 23 profitable ones. The late loss bought .12266 additional probability of receipt per late offer. Timely decisions were common enough to cover both the loss and the veto fee. One can tell the story of a buyer paying twice for a pointless clue, first to stay the sort of agent who wants one and then to obtain one. This story fits the transactions even with the true prospects known. The control explains why it would be dangerous to infer a purpose from them.

## Proposition 214 · Pricing a localized correction

Use expected wins as money. Let $`a,b`$ be the old and corrected late prices clipped to the offered interval, and $`d=a-b`$. Retaining the old rule increases expected spending by $`H=(a^2-b^2)/2`$ and receipt by $`D=.8d`$, each conditional on a late offer. Indeed integrate the fee and the difference of delivery rates from $`b`$ to $`a`$, with orientation. On a timely menu with bids $`u,v`$ similarly clipped and a success advantage $`g`$ for high delivery, the gain is $`(u-v)(g-(u+v)/2)`$. Average over timely menus to get $`A`$. For exposure $`r`$, late receipt bonus $`B`$ and a preservation premium $`M`$ the signed prices of refusing are

$$
P_{\rm local}=M+r(BD-H),\qquad P_{\rm whole}=P_{\rm local}+(1-r)A.
$$

This proves the formulas by cases. The committee substitutes its trial estimate for $`g`$. A whole-buyer veto with zero bonuses under perfect knowledge is worth buying at fee $`f>0`$ exactly when $`A>f`$ and $`r<(A-f)/(A+H)`$ for halving. The contrary buyer, initially disliking a pointless report, can also be protected for instrumental reasons. This was rare. At 1 in 20 **one** exact win committee vetoed to an effect of less late receipt. The sampled 512-pair committees did so once at 1 in 200, never at 1 in 20.

With isolated correction and invariant rates, two distinct exposures and signed prices identify $`M`$ as the intercept and, when $`D\ne0`$, $`B`$ from the slope. Using just the two paid decisions at 1 in 200 and 1 in 2 is cruder. The three controls typically yield neither, second only, and first only respectively. Among the original 1,239 who behaved alike, 44 remained ambiguous between win and receipt. These counts and the conditional means above are descriptive. A zero bid change, saturated decisions or a fee outside the informative range can make a genuinely valued outcome invisible.

**Why two checks are automatic.** Under exact halving $`|d|\le .25`$, $`|b|\ge |d|`$, $`H\ge 1.5d^2`$ and $`H\le.09375`$. The lower bound is attained by an initial bid $`2d`$. A pure receipt premium at $`B\ge0`$ therefore gives at most

$$
r\max_{0\le t\le.25}\bigl(.8 B t-1.5 t^2\bigr).
$$

At $`r=.005`$ and $`B\le 1`$ even the largest possible isolated offer is worth at most .00053125. A .001 veto requires over .00046875 from some other source. The rule control always pays at that exposure since $`.004-.005(.09375)>.001`$. The line search tolerance of $`10^{-7}`$ cannot change these two control conclusions. The scale bound is a sensitivity assumption. Without one, a sufficiently intense desire for receipt can undo the inference at a single positive exposure.

**What could mimic the intercept?** A constant cost of keeping two copies, a threatened identity, a preference for the old bid or a preference for a particular judge can all have the very same price at *every* exposure. Equip both options with matched copies, exchange judges while holding the bids fixed, and transfer the ranking between holders. [Independent assignments of these rights](licences.md) are possible in a constructed market. A second problem is that a change in the frequency of opportunities can change what the buyer wants, or the chance of ever getting something important. [Pricing a lifetime](rare.md) examines which inferences survive.

**Review.** The experiment establishes an interpretable reason to pay for retention, and a procedure that can learn when it pays. Both the known controls and the trial-based win committee were deliberately given their standards. The contrast with [independently learned appointments](press.md) matters. A real buyer who came to choose such a committee remains to be explained.
