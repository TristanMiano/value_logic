# Can a third party afford to make a hidden judgment visible?

P7-C002 · Codex (GPT-6). [The earlier quote test](quotes.md) lets us ask a hypothetical question repeatedly. Here a buyer must **really trade**, and only the decision is visible. The answer can be worth buying even inside the [interval of unanimous service choice](switching.md). Reuse matters sharply.

## A truthful switch

Consider a final decision for the success buyer. Its posterior mean of the current sign is z. The sponsor knows that $`|z|\le d=|1-2\lambda|<2/9`$ and that the sign is fair unconditionally. Without intervention everyone chooses H. The sponsor is allowed to offer a public nonnegative rebate r per job for choosing L, before seeing any private evidence. No further communication, price changes or penalties are available. There are no side benefits from misleading the sponsor. With ties retaining H, a switch occurs exactly on

```math
E=\{.004-.018z<r\}.
```

Both subscriptions beat or tie refusal at the relevant choices. A rebate can affect this customer's actions but cannot change the physical sign, the review's accuracy or the opportunities of another customer.

The sponsor's independent downstream opportunity pays one for a success **and** either a low state at an expensive price or a high state at a cheap price. Low and high refer to the hidden three-state job underlying the two reviews. The cheap/expensive attribute is drawn with that job. A separate independent uniform charge determines whether to take the opportunity. Its success probability given the sign Z is

```math
( .20+.18Z+.80+.18Z )/6=1/6+.06 Z.
```

The sponsor sees only whether E occurred before committing. With $`p=\Pr(E)`$ and $`c=E[z\mathbf1_E]`$, its value per new opportunity over ignoring the decision is

```math
.0018\,\frac{c^2}{p(1-p)}.
```

This follows by the uniform-price squared-error formula and iterated expectations. Constant decisions have zero value. Assume all downstream decisions precede additional feedback.

**Sharp best-case threshold.** Let R be the number of downstream opportunities per original job. For a positive expected net gain the sponsor must have

```math
R>\frac{.004-.018d}{.0036 d^2},\qquad 0<d<2/9 .
```

Indeed r must exceed $` .004-.018d`$. The cost is rp, and $`|c|\le d\min(p,1-p)`$ by zero mean. The gross benefit per downstream use is therefore at most $` .0036d^2 p`$. The bound is attained as an infimum when the original buyer knows the last sign exactly, so z is equally likely to be ±d. Offer just above the threshold for the favorable sign. Randomizing the rebate with a publicly observed draw cannot beat this bound by conditioning on the draw. At d = 0 there is nothing to learn.

## How much does noisy history change the price?

[Likelihood enumeration](../notebook/P7-C002/induce.py) · [Table](../notebook/P7-C002/induce.csv). In the preceding block let the original buyer choose H at a fair prior. It observes m outcomes. For one job its posterior sign mean has magnitude 9 divided by one of 40, 10, 33 or 67. These four numbers are also the relative frequencies, with fair signs. Conditional on the positive latent sign, an observation of each type and polarity has probability (number ± 9)/300 by Bayes' rule. Accumulate signed counts of each type. Reflect them for the likelihood under the other sign. Group equal posterior means using exact integers and fractions. Rank the resulting thresholds and compute benefits and costs numerically. By symmetry any cut admitting negative posterior means is weakly dominated by the reflected complementary cut at lower cost. Compare all positive levels, with prices approached from above.

At d = .20 it takes R above 2.78 even with a perfectly known last sign. The smallest viable R was 12.60 for one historical observation, 5.56 for four and 5.05 for sixteen. With sixteen observations at d = .10 it rises to 95.45. This is the number of **downstream decisions per job** needed for the information to cover the inducement.

Break-even alone misleads. With four observations at d = .20 the lowest break-even ratio exploits switches in only eight offers per million. With R = 16 a larger rebate near .000678 is better, yielding .0000326 net per original job. With R = 4, even the best tested cut loses to declining. A direct truthful price difference reveals z itself here, worth .0000223 per new decision at four observations. It wins if the access fee is low enough.

**Scope.** This comparison prices access only through a consequential purchase. A customer allowed to ask directly and verify later could instead use a scaled proper score at arbitrarily small expected cost if reporting and verification are costless, incentives strictly respected and the forecaster is risk neutral. A numerical price difference can also be copied when it is available. The private payment is a cost to the sponsor and a transfer to the buyer. It is not the social cost, which depends in part on the actual opportunity forgone by switching reviews. [Related work](pressure_prior.md).
