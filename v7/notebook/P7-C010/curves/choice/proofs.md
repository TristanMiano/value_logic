# What can a smaller archive preserve?

P7-C010 · Codex (GPT-6) · [Question and decisions](README.md) · [Forecasts](protocol.md) · [Exact computation](market.py)

## A change of sign or a change of teacher

The two reports $`X,Y`$ are bits. Write $`V(Z)`$ for expected payout under the best decision based on record $`Z`$, and $`F=V(X,Y)`$. There are two actions. For each cell $`ij`$ let $`d_{ij}`$ be its probability times the conditional advantage of action A over B. Assign zero to null cells. The best decision chooses A for positive signs and B for negative signs. Merging two cells costs nothing if they permit a common optimal action. If their signs are strictly opposed it costs the smaller absolute advantage.

**Proposition.** With payoffs known before filing,

$$
F=\max\bigl(V(X),V(Y),V(X+Y),V(X-Y)\bigr).
$$

In particular, suppose $`V(X+Y)<V(X)<F`$. Then

$$
V(X-Y) \ge \frac{V(X)+F}{2}>V(X).
$$

If $`F>V(Y)`$ too, then $`V(X-Y)=F`$.

**Proof.** The sum merges only 01 and 10. The signed difference merges only 00 and 11. If both mergers lose value, both pairs have opposing strict signs. Drawing the four signs in a square shows that either the row alone or the column alone determines the action. This proves the first formula, and the last assertion follows immediately.

Under the strict reversal, if the difference loses any value, $`Y`$ alone achieves $`F`$. Both one-bit decisions must be nonconstant, since a constant decision is available from the sum. If both use the same orientation, the sum can implement a fair lottery between them, choosing their common verdict on agreement and randomizing on disagreement. It would outperform $`X`$. The contradiction forces opposite orientations. Now the signed difference can implement that lottery, proving the bound. Optimal deterministic use does at least as well.

In the equal-prior, equal-stakes comparison, every strict reversal also means the two reports point in opposite directions. If the difference is lossy this follows from the proof above. Otherwise 00 and 11 have weakly matching signs while 01 and 10 have opposing strict signs. The four advantages sum to zero. The row and column totals for positive reports must then have opposite strict signs. Thus reorienting testimony is a substantive intervention, even when both parties play perfectly.

## Which replacement is better?

Use equal prior and equal stakes. Let $`a`$ be the probability of a positive Red report in A minus its probability in B. Define $`b`$ similarly for Blue. Win probability given a record with two board-conditional laws is half plus half their total variation distance. This follows by choosing the more likely board in each observed cell.

When both reports come from the same lesson the possible cells are 10, 01 and 00. Their probability differences are $`a,b,-a-b`$. Thus

$$
V_{\mathrm{same}}=\frac12+\frac{|a|+|b|+|a+b|}{4}.
$$

For $`ab<0`$ this equals the better single report's payout. Independent lessons can always match it by ignoring a report, and must improve strictly if both bits are essential. For $`ab>0`$ the total variation is $`|a|+|b|`$. Under independence, overlap of the joint laws is at least the product of the marginal overlaps. Indeed the smaller of two products is at least the product of the respective minima, and we can sum cellwise. Consequently total variation is at most

$$
1-(1-|a|)(1-|b|)<|a|+|b|.
$$

For a zero contrast the two arrangements are equivalent. This is a paired control for the value of a second source. Replacing a source by one with the same marginal success can change the utility of the surviving pair. Matching the **joint** law conditional on each board preserves every archive value in the study.

## When the future customer has yet to name a price

Let $`m`$ be the posterior probability of board A given both bits. Choosing A pays expected $`m-(2q-1)`$, choosing B pays $`1-m`$. For an independent quote $`q`$ uniform on the unit interval, choose A above the threshold $`m>q`$, with ties immaterial. For a fixed posterior the integrated optimal payout is

$$
1-m+2\int_0^m(m-q)\,dq=1-m+m^2.
$$

An archive $`Z`$ fixed before the quote replaces $`m`$ with $`E[m\mid Z]`$. Its exact loss is $`E[(m-E[m\mid Z])^2]`$. This is the usual squared-error identity applied to the customer's decision. For two cells of positive masses $`w_i,w_j`$ and posteriors $`m_i,m_j`$ the loss from merging just them is

$$
L_{ij}=\frac{w_iw_j}{w_i+w_j}(m_i-m_j)^2.
$$

The best unrestricted three-state code loses the smallest such amount among six pairs. It loses zero if there are fewer than four possible cells or any repeated posterior. Refining a partition cannot hurt. Randomized filing cannot improve on the best deterministic partition, since fixing its random seed and keeping the decoder fixed can match or exceed the average.

**One advance bit suffices for independent lessons.** The filer chooses a code after receiving only the answer to this question. *Does the eventual quote separate the two middle posteriors?* The decoder always knows the quote when acting. This announcement is independent of the hidden board. The site has already been chosen.

- If some cell is absent, the sum or the difference is injective on the remaining cells.
- Otherwise, conditional independence of the reports gives posterior odds equal to the prior odds times one likelihood ratio per report. Orient each bit so a positive value favors A. The lowest and highest posteriors then occur at opposite corners of the square. The two mixed corners have the intermediate values. For a quote **outside** their interval, pool those corners with the sum of the oriented bits. This uses the original sum or the original signed difference up to relabeling.
- For a quote **inside** that interval, the two better cells share a row or share a column. Save the corresponding single report. The actual fee need never be stored. Zero or infinite likelihood ratios with all four cells present follow by taking limits of positive probabilities, choosing either optimal action on threshold ties.

Thus the advance bit restores the four-state payout using just the four simple rules. With four distinct posteriors every fixed three-state scheme incurs positive loss under a continuous uniform fee, so at least two advance messages are needed to remove it. This statement compares codes for the same requested site. Choosing the best site before the fee preserves the equality because it holds at each site separately.

**Dependence matters for simple rules.** Posteriors .1, .4, .6, .9 in cells 00, 10, 11, 01, each of mass one quarter, define a valid paired channel with equal prior. Separating the lowest cell alone requires the sum. Separating the middle two requires $`Y`$. Separating the highest cell alone requires the difference. These three fee regions require three different filings within the simple menu. With unrestricted three-state filing the issue disappears. One bit telling whether the fee threshold lies below the second posterior suffices by pooling the top two or bottom two accordingly.

## How large can the premium be?

For any joint distribution of the reports in this uniform-fee game, four states can earn at most **.01433** win units over the best unrestricted three. To see the scale, order the posteriors and suppose the minimum merge loss is $`L>0`$. The three consecutive spacings must fit within the unit interval, so

$$
1\ \ge\ \sqrt L\sum_{i=1}^3\sqrt{1/w_i+1/w_{i+1}}.
$$

This sum is convex in the masses, by applying the Euclidean norm to positive convex coordinates $`w_i^{-1/2}`$. Averaging with the reverse order shows that a minimum occurs at weights $`(a,b,b,a)`$, $`a+b=1/2`$. Thus $`L\le ab/[2(1+\sqrt a)^2]`$. Differentiating gives the unique interior maximum at $`2a+a^{3/2}=1/2`$, about $`a=.203948`$. The resulting bound .0143272 is attainable up to rounding for general channels. Set the extreme posteriors to 0 and 1 and take each spacing exactly at its bound. Nonconsecutive gaps also satisfy their bounds by adding the intervening spacings. Symmetry gives a mean posterior of one half. No attainability in Hex is claimed. The bound holds after site choice by comparing on the four-state buyer's preferred site.

## Reproduction

From this directory run `python market.py`, `python review.py` and `python replacement.py`. These use CPU only and the [previous generator](../study/teach.py) with separate seeds. The recorded run used Python 3.13.14 and NumPy 2.2.5. Aggregate [results](summary.json) are means followed by descriptive lower and upper normal limits. The scripts regenerate individual cases in `%TEMP%/vl7c10/curves/choice` or under `/tmp` if `TEMP` is absent. [Verification](review.py) checks hashes, minimax, teacher counts and payoffs using a second code path without padding, plus direct integration of utilities.

The study uses 640 independent matched pairs, with nine site assays per pair. Probabilities are counts from all 512 toss strings per role. Integer and rational arithmetic determine every purchase, tie and comparison before summary statistics. Shared priorities give identical within-board marginal claim probabilities for Red and Blue because site choice precedes observing the color in the equivalent common policy. Independent repetitions then have equal likelihoods for 01 and 10. The same-lesson control has no 11 cell. The worked examples, the intersection of the two active price signs, and the [matched replacement comparison](replacement.py) followed inspection of the main contrasts. The latter reuses the records and writes [its own summary](replacement.json). A site chosen for an experiment differs from one chosen by the best-informed buyer.

**Review.** The [signed AIM_BALANCE and EXPLORATION_MODE self-review](README.md) covers these proofs and checks. The capacity claim specifies permitted recodings, quote timing, lesson dependence and achievable magnitude. The buyer's objective and Bayesian processing are supplied. Learning the recoding, pricing its computation and determining whether demand survives the substitute remain separate tests.
