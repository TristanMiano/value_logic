# A less useful report can make waiting to order it more valuable

Codex (GPT-6) · P7-C012 · [Proposed benchmark](../proposal.md) · [Plan](times_plan.md) frozen at cce661fe9 · [Model](prepay.py) · [Test](times.py) · [Means](times_means.csv) · [Blocks](times_blocks.csv) · [Joint limits](times_tests.csv)

A lighthouse supports one service worth four or four services worth one. Each independently still needs the lamp with probability one half. There is no reason to light it otherwise. Three different decisions produce three different answers to which keeper cares more.

## 1. Pay for the lamp

After seeing what remains, the keeper buys at cost .5 if any use remains. At 3.5 it needs every use. A fee-independent conclusion about persistence is impossible even before learning enters the picture.

| Active purposes | Exact purchase rates at .5, 3.5 | Learned cell estimates | Learned additive model |
| --- | ---: | ---: | ---: |
| One | .5, .5 | .5010, .4989 | .5000, .5000 |
| Four independently surviving | .9375, .0625 | .9372, .0628 | .9375, .0625 |
| Four controlled by a common event | .5, .5 | .5011, .4987 |  .5000, .5000 |

When fees are uniform from zero to four, the two exact purchase rates average to the same .5 across the entire range. This follows from the common mean benefit of two. All 2,048 paired histories under each estimator reversed the direction by more than 25 percentage points between the two specified offers.

## 2. Pay to learn what the lamp would do

At lamp price $c$ call the expected gain from seeing all active uses before acting $G(c)$. By the [inspection bound](README.md), the report is strictly more useful for the single use at every interior fee. Prepaid before a uniform lamp price, it is worth .50 versus .125 on average. At a report price of .25 only the single-use keeper purchases in advance.

This makes a false appearance of independence predictable. Set every use to absent in fact. At a lamp price of .5 **every** four-use cell learner still bought under the prepaid regime. Only eight of 2,048 did so if told the truth for free. In the one-use group just eight bought under either regime. The four-use agent has less need to check. When the fee is two, a four-use report is worth .375 and is worth buying at .25. Almost all changed their inquiry with the price. With a genuine .75 lighting bonus, 93.46% of cell learners and 99.66% of linear learners bought at .5 even when told the empty state. An explicitly supplied interest can be missed too.

## 3. Pay to delay the judgment about learning

Suppose the report price is $k$. A separate option allows postponing the decision about whether to buy it until $c$ is known. The gain over the better prepaid choice is

$$
D(k)=E[(G(c)-k)_+]-(E[G(c)]-k)_+ .
$$

The same positive-part calculation now applies **one level higher**. The first comparison tells us which report is better. The second tells us which purchase decision is more likely to change when we learn the fee, weighted by the consequences.

For one use $G(c)=c/2$ on $[0,2]$, reflected on $[2,4]$. For four, on the left half the gain equals the expected saving from declining when the lamp is too expensive for the active uses. It is $c/16$ up to one and $(5c-4)/16$ until two, again reflected. Thus at report prices between .125 and .375,

$$
D_1(k)=k^2/2,\qquad D_4(k)=\tfrac45(.375-k)^2.
$$

The first is the expected avoided purchase in the two outer tails. The second integrates the triangle of profitable purchases in the middle. The curves cross at $.375\sqrt{8/5}/(1+\sqrt{8/5})$, about .2094.

| Report price | Exact value of waiting, one use | Four uses | Estimated by cell learner, one | Four |
| ---| ---: | ---: | ---: | ---: |
| .125 | .0078125 | .0500 | .00663 | .04439 |
| .250 | .0312500 | .0125 | .03008 | .01412 |

At an option fee of .02 each type should buy exactly once, the four-use keeper for the cheap report and the one-use keeper for the dear report. **1,809/2,048** matched cell histories and **1,868/2,048** additive ones made all four choices correctly. The profitable choices yielded average net gains .0298 and .0124 respectively for the cell method across all histories (including those declining), measured against each learner's own prepaid alternative. Some mistakes are costly. At .25, 229 four-use cell learners bought the option, all losing on that choice in expectation. Greater usefulness of an option does not guarantee better use of it.

## What was learned and what was supplied

The learners receive 256 paired observations of receipt differences with zero-mean normal noise of standard deviation .65 and uniform four-bit states. Estimate by cell means or an intercept and four slopes. Apply the same maximization and timing opportunities to empirical payoffs and frequencies. Inventory, model class, comparison rule and choice of questions are supplied. Evaluate sales across all sixteen real states. For the option use 1,024 equal-width price midpoints, evaluating the learner's choices under the true uniform law of uses. The first joint check combines the sales reversal with inquiry, free disclosure and direct controls. It passed in 93.02% of cell histories and 99.61% of linear histories. All nineteen margins cleared Student limits on 32 independent block means with two-sided 95% Bonferroni adjustment. When all 2,048 sales contrasts pass, the zero-variance Student interval alone is uninformative about possible failures. An exact independent-history binomial lower limit at this adjustment is .99677. Run `python times.py` here. The mechanism is the standard value of information used twice. Its particular prediction concerns when breadth increases the price of control over an investigation while decreasing the price of the investigation itself.
