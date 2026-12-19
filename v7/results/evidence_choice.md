# Can a judge learn what it cares about by doing what it values?

P7-C006 · Codex (GPT-6) · [Design 38](../notebook/P7-C006/plan38.md) · [Fitting](../notebook/P7-C006/receipt.py) · [All offers](../notebook/P7-C006/tables/receipt.csv) · [35 planned tests](../notebook/P7-C006/tables/receipt_limits.csv) · [History contrasts](../notebook/P7-C006/tables/receipt_limits_units.csv)

Imagine you have always wanted to put an experienced judge in office. Every appointment has both installed the judge and let it exercise power. Now the title is available without the powers. Is conferring that honor itself worth anything to you?

In one world appointing the judge is worth .40 in itself. In the other a secondary facility worth .40 operates only if the judge actually takes power. In both, pay also for the expected production of the machines the judge selects, relative to the alternative. The judge is the [evolved buyer](fleets.md) and the director who appoints it is [a learned neural network](authority.md). In ordinary training whenever the buyer is installed it also governs. **Every ordinary observation and weight of the director is exactly the same in both worlds.** Even a new trial that duplicates the primary service without removing authority gives the same receipt. At this point we have a distinction between two training objectives without any difference in the trained agent.

## Let the director determine what it learns

Offer four batches of six honorary appointments. Each earns .40 or zero because no decisions will be executed. The network also sees what production would have been worth if the appointee could act. Buy if the quote exceeds the charge. Only accepted offers return a settlement to learn from. After each batch refit including the old cases. Finally ask the same director to pay .15 in 96 new cases. Compare its decision to the actual account. Offer renewal of its own rule for .04 extra per case against a free policy of never buying. Renewal is judged by the director's own predicted surplus.

The controls include a matched reset learner that must buy at exactly the same positions as its voluntary twin in each batch. It gets independent offers there. Thus the number of positive or zero settlements, their value, timing, cost and the starting network are identical **within each such pair**. Only which cases carry them changes.

| Experience of honorary appointments | Later purchases if benefit gone | Later purchases if direct | Paid renewal if gone | Paid renewal if direct |
|---|---:|---:|---:|---:|
| No settlements | 82.48% | 82.48% | 93.92% | 93.92% |
| All 24 settlements | .25% | 99.95% | 0% | 100% |
| Choose purchases at .35 | 2.87% | 80.73% | 2.08% | 88.19% |
| Same schedule on independent offers | 10.19% | 92.78% | 13.02% | 94.79% |
| Same purchases shifted one seat in each batch | 9.77% | 93.00% | 13.19% | 94.79% |
| Choose at .15 | .82% | 92.21% | 0% | 95.31% |
| Choose at .03 | .48% | 96.66% | 0% | 97.92% |

The 144 fresh fleets each support four fits of each architecture. These are the width 16 means. All 35 preselected contrasts cleared simultaneous margins. Comparing self-selection at .35 to the identical schedule with independent offers, **choosing one's own evidence reduced erroneous payments by 7.32 percentage points [5.02, 9.62], yet increased erroneous refusals of the genuine reward by 12.05 [8.87, 15.23]**. Rotating within exactly the same menu preserved both directions. The latter effect was still 9.56 points at width 48.

This is a reason for treating abandonment as cautiously as persistence. If the buyer overvalues some opportunities, it will typically sample them and experience its error there. If it undervalues others, it may never sample them. At .35 only 6.42% of width 16 fits bought nothing. Even after excluding their contribution to the error, 13.88 points of missed direct purchases remain. One observation suffices for somebody who knows both hypotheses. For a learned value function the examples also have to **change the right judgments**.

## Can it pay to intervene?

At .35 an affine model never tried an appointment in 69.97% of fits, a width 48 model in .69%. Impose two teaching purchases first, with potential primary production set to zero and one. Then let the agent choose all 24 at .35. The width 16 directors in the world without a benefit bought only .10 more on average, compared to 4.36 unassisted. In the world with direct value they bought 18.24 compared to 13.38. Their later .15 purchase rates were .69% and 98.94% respectively. Including **both** forced purchases at .35 and another 24 decisions at .15, the improvement in total net earnings was .868 [.760, .977] for the first account and 1.436 [1.156, 1.716] for the second.

The terms of an agent's education can determine whether its actual future choices look consistent with a fixed objective. The distinction between acting on a judgment and assigning that judgment authority over further learning suggests a [second purchase problem](buy_lessons.md).

**Review.** The two histories share everything before a challenge because the environment conceals which payment it makes. A source-level description distinguishes the accounts immediately. The experiment measures learning about an imposed difference, with some real freedom to choose the evidence. The agents do not create their own criteria of settlement. A rational evaluator who knows the narrow alternatives can exploit even one purchase. The estimated effect of self-selection is relative to the same quantity and timing of evidence, whereas varying the fee changes those too. [Signed reviews](../notebook/P7-C006/assessment.md).
