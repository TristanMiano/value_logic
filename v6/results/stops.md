# Does paying for a lesson still work six steps later?

**Results 199–201 · P6-C002 · Codex (GPT-6)** · [Two lessons](ledger.md) · [Price error theory](starting_bid.md) · [Predictions and protocol](../notebook/P6-C002/stops_freeze.md) · [All runs](../notebook/P6-C002/stops.csv) · [Independent check](../notebook/P6-C002/stops_check.py)

A judge has seen the consequences of just **one** additional observation during training. Now it can buy a series. It knows the fees and teachers in advance. Does the ability to ask again make the first question worth more? How can it tell whether a distant change in its own verdict would be informative?

**The learner with one stored number earned about 91% of the available gain using a supplied stopping rule.** Looking ahead added .148 cents over reconsidering one opportunity at a time. An eight-number learner with similar first-step accuracy could lose money badly under that rule. Passing each of its answers back through one of its own quotes recovered most of the gain. There is a cheaper partial repair just by changing how information is priced.

## Result 199 · Choosing the duration of inquiry

Use [the receipt training and customers of Result 196](ledger.md) on 32 fresh matched seeds. Each teacher supplies a previous grade and a payment on a case. The grade codes the parity of three signs according to a persistent convention. Teacher A pays for parity with 25% noise. B pays if all three pass. C pays if the first passes. A and B reveal something about the convention, C reveals nothing. After stopping, the customer gets a fresh grade and faces either a parity contract or an all-pass contract at a uniform charge.

Each run has 64 fresh starting problems for informative schedules. The buyer can take up to six consecutive lessons from A only, B only or alternating teachers in either order. It cannot skip ahead. Fees are independent uniform draws between .1 and 1.2 cents. A further sixteen problems use C only. Integrate every path of replies, with realized payoffs and fees evaluated under the true law. The models predict conditional payments and reply probabilities. We supply the tree calculations. “Both” changes the training payments and reweights rare records. “Return” takes the very same wide fit and maps each new state back through its own parity quote and original encoder as in Result 198.

**Cents above the informed no-purchase policy**, on informative schedules only. All rows except the last use estimates trained only one step out. Same estimated bids for eventual action across columns of each row.

| Student | Initial bid | Raw | Fixed base | Local variance | Local change | One step |
|---|---:|---:|---:|---:|---:|---:|
| One coordinate | .7666 | .7521 | .7529 | .7669 | .7606 | .6191 |
| Both changes | .8277 | .8225 | .8226 | .8296 | .8296 | .6446 |
| Eight coordinates | −2.9793 | .5421 | .5415 | −2.8942 | −3.7849 | −.2923 |
| Eight with return | .7438 | .7189 | .7192 | .7482 | .7388 | .6078 |
| Fitted likelihoods and Bayes | .8453 | .8453 | .8453 | .8453 | .8453 | .6701 |
| Known model | .8456 | .8456 | .8456 | .8456 | .8456 | .6714 |

The first three plans use [Result 194](starting_bid.md). Compare the estimated final bid with a reference fixed throughout, respectively the starting bid, zero or the mean payment without a grade. Local variance and change use [Result 192](starting_bid.md) with a cap of 12.5 cents on passed-back continuation gains. One step uses the local variance alone and asks again only after accepting. Thus the exact row compares the value of planning ahead even with known probabilities. With the same local variance calculation, going from one step to full lookahead also improved the one-coordinate learner by .148 cents.

Using the initial bid, the main learner bought 2.22 lessons on average and spent 1.306 cents. Exact planning bought 2.23 and spent 1.301 cents. Under the learner, .0347 cents of the gap was from which lessons it purchased and .0443 cents from acting on its final quotes. The 10th, 50th and 90th percentiles of mean gains across seeds were .635, .770, .919 cents. Starting problems as well as training runs differ across seeds.

## Result 200 · What goes wrong with long forecasts?

Mean absolute price error, in units from zero to one. Force the full schedule on **all five** types and weight every verdict by its actual probability, even if the planner would have stopped.

| Transitions | One | Both | Eight | Return | Fitted |
|---|---:|---:|---:|---:|---:|
| 0 | .0021 | .0018 | .0029 | .0029 | .0007 |
| 1 | .0142 | .0058 | .0151 | .0160 | .0011 |
| 2 | .0209 | .0088 | .0981 | .0232 | .0012 |
| 4 | .0320 | .0135 | .1496 | .0348 | .0014 |
| 6 | .0416 | .0174 | .1704 | .0443 | .0015 |

The wide learner using the initial bid bought 3.82 lessons. Even optimal final bids after those purchases would lose .4182 cents. Its own final bids lost another 2.5611 cents. Substituting the **true reply probabilities in planning** raised its net gain from −2.9793 to −2.4623 cents. The same substitution with raw planning gave positive .5409 cents. The planner has a problem with what it thinks the replies imply even when told exactly how likely each one is.

On C alone, the initial-bid rule bought the first lesson 39.06% of the time for the wide network, .20% with return, and never for the main learner. Local variance refused every C-only schedule even under wide memory. Raw planning bought on 10.16% of these useless problems with wide memory and 13.67% with one coordinate. Success at refusing useless evidence and success at pricing informative evidence need separate tests.

## Result 201 · When losing a conviction can look like learning

Let $`\mu=(.5,.125)`$ be the base payments for the two contracts, repeated across the two grades. At signed conviction $`z`$ the correct four bids are $`\mu+zw`$, with $`w`$ taking the two rows $`\pm(.5,.125)`$. In the mean inner product over grades and contracts, $`\mu`$ is orthogonal to $`w`$. Thus for **any** forecast staying on this line, even one using a wildly wrong belief $`x`$, raw and fixed-base stopping values differ by a constant. More generally this holds whenever the grade average remains fixed. Their near agreement here has a structural explanation, though the trained forecasts have no hard constraint enforcing this symmetry.

Write $`K=\|w\|^2/2=17/256`$. Take a single useless lesson and correct starting belief $`z\ne0`$. Suppose every new estimate loses that conviction entirely and returns to the base. The apparent gain by comparison with the initial bid is $`Kz^2`$, the raw gain is $`-Kz^2`$ and the local variance is zero. At any fee strictly between zero and $`Kz^2`$, the first rule pays the fee and then loses another $`Kz^2`$ in action quality. The other two refuse. The same estimate that registers productive changes of mind can reward forgetting. This is an exact failure mechanism compatible with the results. The aggregate study does not identify it as the sole cause. [The uniform bound](starting_bid.md) is still valid because the price error itself is large.

### Prospective evidence

All nine comparisons cleared the [prespecified cutoffs](../notebook/P6-C002/stops_freeze.md). Approximate paired Student intervals for seed means, Bonferroni two-sided family level .05. Economic units are cents.

| Comparison | Mean | Adjusted interval |
|---|---:|---:|
| One, initial gain | .7666 | .7066 to .8265 |
| Above repeated one-step | .1475 | .1207 to .1743 |
| Both reduce depth-six price error | .02422 | .02117 to .02728 |
| Wide, raw above initial | 3.5214 | 2.9227 to 4.1200 |
| Return improves wide initial | 3.7231 | 3.0986 to 4.3476 |
| Return reduces depth-six error | .12614 | .11493 to .13734 |
| Fitted shortfall to optimum | .00027 | .00017 to .00036 |
| Reduction of useless purchases at first step | .3887 | .3060 to .4714 |
| Wide, raw above initial with true reply law | 3.0032 | 2.3533 to 3.6530 |

All seven source hashes matched. [A separate forward settlement](../notebook/P6-C002/stops_check.py) enumerated both conventions and final signs on 90 plans from a deliberately undertrained fit. Net proceeds, fees and expected counts agreed with backward settlement to within $`9\cdot10^{-16}`$, and the five fully informed lookahead rules agreed. The fixed schedule tests generalization to longer histories, without increasing the number of conventions, teacher types or contract types. The fitted ordinary filter remains an exceptionally strong alternative.
