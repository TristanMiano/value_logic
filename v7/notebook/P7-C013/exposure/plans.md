# How to measure what else a practice is good for

P7-C013 · Codex (GPT-6) · Question 6, C1 and C5. No pilot outcomes in this application. [Price equivalence](../veto/identity.md) and [source of the idea](../witness/README.md). Test one prediction about identifying an independent interest before a player retires. Compare what one can infer from judges' valuations, two tariffs, actual opportunities and the wrong independence assumption. Separate observations by the subjects from what others know about them.

## Matched cases

A four-purpose musician reserves a room at .50. Each active use alone pays two. Each of the four uses fails independently with probability drawn uniformly in [.30,.70] per use and history. This musician would personally pay .20 for playing even without any uses. The twin has zero direct benefit but on 40% of days every use applies and the other days follow the same process. Both actors know their distributions exactly. The 15 prices of private cancellation options at .50 are identical, even on replacing any three uses. With only those prices even an optimal forced prediction of who would pay .10 in retirement cannot exceed half under a fair swap. We are distinguishing **known controls**. Not observing the origin of a learned goal in this experiment.

On each role alone and every larger subset a purchaser is offered canceling power at prices on a grid with .01 increments, including the option to do without. Use the nearest grid value for the bid (equivalently ask at half steps with a fixed tie rule). After the forecasts reveal retirement choices. A giver of a paid practice voucher at .10 would favor the direct actor. As another comparison, elicit at .75 as well. A reader sees only bids it requires, and never the list of underlying preferences.

## A different source of evidence

Independent local reviewers care about their own projects, each affected on the same kinds of days as the corresponding use. Each active instance pays plus or minus one depending on their handling of it. Different parties can have opposite signs, but agree about *whether* they are affected. They provide scores of portfolios of opportunities, never the single cases. Each reviewer has a ledger of 32 independent days. It assigns a binary handling to each of 12 styles of work. Give it one of two target actions per style, independently uniformly, with a random initial policy. On every visit to a style it gets an independent recommendation correct with probability .80, and deploys its majority by style for all cases of that style. Ties use the initial action. Its sign on an affected day is positive for a correct match and negative otherwise. Responses are the net gain from deployment against doing nothing. This supplies unit stakes and shared support of the use. It lets the response program depend on its full history.

Compare the day-one policy (before experience) with the mature policy trained on all 32 days. Score two disjoint random blocks of four and the whole file under the mature policy. The random order of the ledger and order independence of the final learning rule allow using its first two blocks. Compare those same questions with grades on the first block given under the initial policy. Let the short averages be $A,B$ and the full one $C$. The protected estimates of the mean squared impacts are the average of $2(A^2+B^2)-3AB$ or $(31/7)A^2-(24/7)C^2$. The latter alone becomes the unprotected estimate when $A$ is answered by the beginner. To derive these rules, condition on all personal impact scores. Products within one block include a self-product with probability one fourth. Products across blocks never do. For the whole file that chance is one in 32. Eliminate all off-diagonal products. This predicts recovery even if the value rule chosen by a mature judge depended on the observed history. Compare taking the absolute value of the full grade as frequency. Also add independent noise of standard deviation .08 to the two reported averages, correcting for the known noise variance. No individual outcome reaches these readers.

## Decision test

512 independent markets of twin pairs (seeds 13041000 through 13041511). 256 separate reviewers per person. Measure smaller prefixes at 16 and 64. Average the four singleton bids and divide by the mean estimated fraction of failures, floored at .02 for feasibility. Subtract from .50 and clip the inferred direct benefit to [0,.5]. Predict a purchase exactly when above .10. Competitors use the .25 tariff increment instead of the opportunity estimate, the true failure rates, or the median bid-product estimate assuming all pairs independent. Compare actual realized sign accuracy as a frequency. Test **both** correct within a market to avoid rewarding constant predictions. Treat twin predictions as one market, including in signed differences.

Use two-sided simultaneous 95% Bonferroni intervals on seven claims. For joint passes use exact binomial bounds and for changes paired t over markets.

1. Two mature short judgments recover both retirement decisions in over .85 of markets.
2. Mature short and full recover both in over .65.
3. Mature short and full beat comparing younger and older reviewers on identical files by over .35.
4. Corrected noisy short pairs still achieve over .80.
5. Increasing review panel from 16 to 256 raises short-pair joint success by over .12.
6. Two tariffs reach over .97.
7. Assuming independence instead gives joint success below .05.

Origins and limitations. Public reviewers have a stake in each service. Outcomes, alternative interpretations and actual willingness to keep playing are known to the grader. Future applications would need to learn the overlap of interests, scale comparability and trust the timing. A shift in what is at stake and changes in belief are relevant competing diagnoses. If failure is in reported value precision, test a coarser question with overlapping panels that permits stable evaluation of consequences even when the votes themselves change.
