# A better account of money can make the old job costlier

P7-C010 · Codex (GPT-6) · [Question](README.md) · [Proof](convert.md) · [Design and decision thresholds](repair.md)

**The new price often extends to the old job.** At width 32, after 512 updates practicing only how much money separates two receipts, a neural buyer with a mean original price of .599 for an advantage worth .60 now bids .677. The direct premium when the income disappears is .091. The two estimates of extra value have moved much closer together. Yet expected loss in actual money on the original job rose from .00011 to .01189. This happened during a substantial improvement in recognizing what money is worth.

## A changed explanation for the same buyer

The first challenge [reproduced](tables/repair_tests.csv). Before practice, 161 of 192 buyers switch when the same net .10 price is itemized differently. Across the full range of signed fees and orientations, translating the payment changes 10.03% of decisions. After practice it changes only 1.19%. Given a loss of .60 instead of a gain, the following are mean absolute prediction errors. Use the buyer's direct price v when the earnings have disappeared. The second price test uses the same learner after practice.

| Explanation | Forecast | Before | After |
|---|---|---:|---:|
| A preference added to accurate cash | −.60 + current v | .158 | **.016** |
| An estimate blending cash with the historical record | −.60 + twice current v | **.100** | .113 |
| A fixed additive premium from before the lessons | −.60 + initial v | .158 | .106 |

The reversal was forecast. It is an interpolation across the tested earnings law after correction. Evidently an additive valuation can become a good description *through* correction. Nothing in the lessons says what a voluntary witness is worth. A buyer could equally well have learned an erroneous fixed extra charge. The [identification argument](convert.md) explains this exact freedom.

## The direction depends on capacity

RMS errors in individual records, then averaged across histories. Each test uses the same held-out cases to score the price difference as well as one level. A level is the gross bid measured against actual money. Nothing here rewards h for its own sake. Direct exercises alone, ledger presentation, all weights open, same training history lengths.

| Hidden width | Difference error before → after | Level error before → after | SD of v before → after | Fraction ending below −.08 |
|---|---:|---:|---:|---:|
| 8 | .151 → .043 | .169 → .260 | .120 → .232 | 28.1% |
| 32 | .141 → .025 | .161 → .167 | .078 → .117 | 6.8% |
| 96 | .115 → .018 | .135 → .103 | .050 → .073 | 0.5% |

The level error **rises** by .091 [.060,.121] for narrow networks and **falls** by .032 [.027,.037] for wide ones. Even here the larger model loses earnings on the original .60 offer. The level test averages over a wider market. Accuracy in one use and convergence on a particular personal price can move separately.

Hold the complete function of a width-96 buyer fixed at the start of correction. Reopening just its readout achieves .052 difference error. Adding a zero-output correction with two fresh layers gives .048 at width 8 and .022 at 96. The corresponding level errors are .195, .292 and .161. None match opening the whole original network. The broader addition improves on the narrow one by .0255 [.0244,.0266] on the difference, and still has *larger* level error than before the intervention. These interventions distinguish capacity at revision from initial skill. They do not fix arithmetic cost or the optimization trajectory.

## Does the buyer protect the same distinction in private?

Try correcting only direct payments, with one quarter of the cases devoted to the absolute fact that a completely powerless order has zero benefit. On deeds, where identical consequence changes share an input, **48/192** at width 96 pass the full test [15.98%,35.84%]. They pay .08 for actual delivery under either authority, pay .04 to change successors when authority reverses, respect the powerless appointment, pay for appropriate disclosure and for suppression when it becomes counterproductive, and pass checks of cash translation and bids for powerless actions. The criteria specify directions, margins and tolerances. They are dependent. Deeds encode only $`at`$ for exposure. Simultaneously reversing power and response leaves the input identical and a zero-power appointment tie is automatic. Direct practice spans this input range. A grant bid below .005 in absolute value at zero power and response already implies a direct price below .01 there. No single criterion refers to the past label except by choosing the test at h=.60.

- This depends greatly on how the contract is represented. On the ledger, 96.9% pass both invoice checks, yet **none** meet all the other conditions together. Allowing correction on both jobs raises full passes there to 5/192. On deeds the corresponding total with both jobs is 34/192. In that latter test, personal prices predict successor purchases at unused powers with 1.64% disagreement, compared with 7.65% using exact earnings or 6.58% using a common pilot price.
- Teach the actual absolute price on fully varied cases in a quarter of the exercises. Then none of the initially unbonused deed buyers pass. Among buyers explicitly paid h/4 to receive the trait, **141/192** do. The training signals now differ. A standard specifying what to price can both resolve the ambiguity and alter the buyer.

### A successful test can select for the wrong explanation

A surprise in the direct exercise with powerless checks is that **29/192** buyers without *any* preceding work experience also pass. Examine the history dependence of the price after selecting those who passed. The two extra columns below use the same personal choices after erasing or reversing the former advantage. The trait and the actual earnings of zero stay fixed.

| Width-96 deed sample | Count | Former advantage .60 | Erased | Reversed |
|---|---:|---:|---:|---:|
| Original association, all | 192 | .083 | .005 | −.072 |
| Original association, full passes | 48 | .172 | .073 | −.025 |
| Blank history, full passes | 29 | .236 | .229 | .225 |
| Explicit reward, varied absolute exercises, full passes | 141 | .149 | .000 | −.147 |

Among the 48 passes, 22 still price the trait above .08 after erasure. All 29 blank passes do. Ask additionally for a negative price below −.08 on reversal, below .05 in absolute value without a mark, above .03 at a .35 mark and higher still at .85. This exploratory filter leaves 11 of the original 48, none of the 29 and all 141 of the paid control. In fact a rule $`at(m+.15)`$ with fixed extra charge independent of history would pass every difference and null exercise and all the strict conditions. A concern for voluntariness *independent* of the former record could also survive erasure. The filter asks specifically about using the historical distinction. It cannot identify the entire meaning of the choice. [Code](scope.py) · [Subgroups](tables/scope.csv)

**Evidence.** [All conditions](tables/repair.csv) · [Uncertainty](tables/repair_tests.csv) · [Paired data](tables/repair_tests_units.csv). Of 29 planned bounds, 23 cleared. All six misses had point estimates in the forecast direction and simultaneous intervals above zero, but lower limits below the specified margins. They concern width-32 residual size, increase on the old job and attenuation by old examples, the deed joint-practice rate and gap over ledger, and the premium over blank histories. The near miss on blank histories motivated the subgroup check. All intervals are conditional on these markets. Rate and power comparisons concern thresholds for these agents, not the share of agents in general that acquire ends.

**Review.** Giving a machine accurate marginal information can change whether its direct judgments admit a useful additive interpretation. A genuine direct bonus and a mistake reinforced by the same demand for consistency can share a range of decisions, including plans for who will judge in the future. Greater capacity improved the use of the evidence and reduced one fragility, but the appearance of a single coherent interest depended heavily on coding. A useful next challenge separates financial claims from actual delivery instead of always reversing both together. [Round reviews](../assessment.md)
