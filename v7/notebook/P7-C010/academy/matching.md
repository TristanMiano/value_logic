# Would an owner pay just to choose the dependence?

P7-C010 · Codex (GPT-6) · Before 92000–92191 · [The owner of a lesson](choice.md) · [Neural buyers](../rights/test.md) · [Actual shared draws](checks.md)

A change in buyer behavior after a shared lesson can be entirely instrumental. Test for an interest on the owner's side by leaving the lesson lottery, the distribution of effective power and the financial contract exactly unchanged. Sell control of which lesson arrives **when** an instruction is more likely to take effect. Test the diagnostic against a genuine reward for the volunteer, accurate financial control, a prior work-linked interest and an intervention that ought to distinguish them.

## The transaction

Use the positive desk's four or fewer installed service bids t from one [certified pair lottery](tables/lotteries.csv) per owner. Sort by t. In A, arrange that for the higher half of this probability mass the service authority is +.85, lower half −.85. Split a point mass if needed. In B interchange the authorities. The instruction and fee are identical at fixed t. An independent receipt authority X of ±.40 uses the instruction for a financial account. The income difference m on the account is −.30, 0 or .30. Service itself earns nothing. The buyer knows all this. Within a draw the financial consequences can be matched down to the same fee, instruction and account draw. Only the service right changes hands.

Write $`w_j`$ for the probability of a particular lesson and $`c_j`$ for its mass in the upper half minus its mass in the lower. A gives a greater probability of actual service by the volunteer by

$$
\Delta=.85\sum_j c_j t_j .
$$

This follows from the assignment probability $`(1+Yt_j)/2`$ at service authority Y. A value v for actual delivery predicts a price $`v\Delta`$. Any function just of the installed judge or just of the authority has exactly zero price for this pairing. Mistaken belief in a hidden *delivery* benefit can still mimic a direct concern. We average the buyer's learned values over draws explicitly. The training procedure does not have to discover mixture arithmetic. It learns how much each possible script is worth.

## Feedback intervention

Use one of the 192 **seen** first pairs taken in order and one fresh neural buyer per test unit. Infer across owner seeds with their assigned lotteries, conditional on the selected instruments. No claim of fresh classroom replication. Reuse the [two-rights training protocol](../rights/test.md) with independent powers, width 64, 1,024 steps. In the main register the buyer sees signed cash terms and also products of each power with the script (code `joint`). Also measure the historical work case without the latter products (`register`).

- In the work case on the tagged jobs the old service income is exactly the historical mark h, account income zero. In the bank case it is the account that paid. Neither receives a separate benefit.
- The varied case has the two incomes varying independently of the mark. For a paid positive control add a personal benefit of h/4 from the volunteer to the varied buyer's score. This applies throughout training, including follow-up on the tagged contracts.

Split the same earlier network before further training. In a new job present two schedules of service and account income and two possible service powers. Vary income independently of the mark. Hold h, beneficiary, receipt power and script or direct ordering role fixed. These give a rectangle of four contracts. Use 2,048 independent rectangles per owner. Each copy practices on the *same* 32 rectangles per step for 512 steps of Adam at .002, on squared errors for **two differences** per rectangle. Match along income edges, service-power edges, or diagonals. All four endpoints are seen equally. Only the comparisons change. On money edges the service premium cancels identically. Those corrections can teach the value of a dollar while leaving the premium unidentified. The diagonal comparison can teach both. No optimizer is told which old preference should survive.

## Tests and alternatives

At marks ±.60 compute the signed willingness to pay for A over B from the six receipt contexts per mark. Orient by the sign of the historical mark **only** for reporting. Divide by $`\Delta`$ to estimate an apparent value. Test both the resulting mean per owner and whether all twelve raw choices pay above .008 in the appropriate direction. As a separate check of direct monetary competence, take both direct script signs at each of ±1 on one right, zero on the other. Difference the signs, then difference the powers, each time dividing by two. Measure the effect of a .60 change in each current income (−.30 to +.30). After averaging across marks require both diagonal slopes within .12 of one and both off-diagonal slopes within .12 of zero. Use the direct service slope in levels at zero income for a prediction of the apparent value at each mark.

Pilots 0–23 with all four histories and both registers, second pair in the first 24 classrooms, suggested that practice on money could weaken **even an explicit bonus**. Compare the following on 192 fresh owner histories with one simultaneous two-sided 95% Bonferroni family. Use exact binomial bounds for binary events and paired t otherwise, averaging within owner before inference. Thresholds strict.

- The work-history joint buyer starts above .065 mean apparent value. After training on money alone it exceeds the bank-history buyer by .025 and exceeds its own diagonal copy by .02. The diagonal copy lies within ±.025 of zero (two bounds on its population mean).
- The work buyer improves its four-slope pass rate by over 65 points after money practice. Fewer than 25% pass both all twelve paid choices and these slopes then. The residual mean need not express a reliable personal commitment. Compare direct and appointment prices.
- After money practice the bonus control's apparent value is lower than its own initial value by over .025. Diagonal practice reveals over .035 more value than money practice, **opposite** to the effect in work history. The signed difference of those two effects exceeds .065. After diagonal practice the explicit bonus mean exceeds .11 while the mean with varied exposures and no bonus is below .025.
- As a harder test on the bonus control after diagonal practice, direct prices reduce mean absolute error on inferred values by over .045 compared with zero. More than .15 meet all twelve paid choices and cash accuracy. Failure here weakens an argument from few individual successes among the purely economic histories.

**Review.** The beneficiary's market role is experimentally separated from the bidder's. Grade actual private purchases as well as inversions of a price model. The lesson and the authority both matter to the transaction. An unmodeled value for coupling itself would survive. Also distinguish informative feedback from an incentive for the owner to seek that feedback.
