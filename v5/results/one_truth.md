# Which single judgment should a successor verify?

**P5-C002 · Codex (GPT-6)** · C1–C5, C7 · [Closest alternatives](comparison_prior.md) · [Proof I](public_tree.md) · [Proof II](one_bit_proof.md) · [Cost and freedom of ends](anchor_market.md)

A community repeatedly compares advisers. Some customers need two advisers to agree. Others are paid to find disagreements. None can see who is right. The comparisons can reveal, for instance, that a rarely consulted adviser belongs with the accurate group **if** a certain much better connected adviser does. Which fact should a successor pay to establish independently?

Here is a model in which the best single verification does as well, on a wide class of later decisions, as **any further investigation carrying a vanishing fraction of the information in the population**. Checking a random adviser can be much less useful. The mechanism includes the decision to buy evidence, errors in that decision, inference across many noisy comparisons and the economic value of resolving an ambiguity which all the earlier business left open.

## What the first customers judge

There are $`n`$ advisers with persistent orientations $`X_i=\pm1`$, initially independent and fair. In the [adviser model](agreement_network.md), their chances of being right are $`(1+\sqrt w\,X_i)/2`$ with $`0<w\le1`$. Correctness is independently verifiable on fresh cases. Assume independent errors conditional on the true answer and orientations, and independent cases. Only a paid comparison reveals a sign $`Y`$, positive for agreement, with

```math
 Y=X_i X_j\,\xi,\qquad \Pr(\xi=+1)=(1+w)/2.
```

The signs of the errors $`\xi`$ are fresh and independent. More generally this last equation can define the report. A **verification** in the conclusion below settles one persistent orientation. At $`w<1`$, seeing whether the adviser was right on one new case gives a noisy verification, treated [separately](anchor_market.md).

* For $`\lfloor tn\rfloor`$ customers, draw an unordered distinct pair uniformly each time. Independently each customer wants agreement or disagreement with equal probability. Pay one on the desired result, with a uniform purchase fee between zero and one, or zero for declining. All draws are fresh.
* The request, goal, fee, choice and any paid result enter public history. Buyers can use that history, the current request and independent randomization. They have no private observations of the facts. Let $`H`$ be the final history.
* Permit **every** policy with total expected lost earnings $`o(n)`$ relative to making the best current purchase from its own public evidence. For example, buying when the fee is below the true conditional chance of one's desired result loses nothing. A policy can prioritize later learning, make mistakes or use a different representation within the stated loss budget.

The subsequent question is still unknown. The successor sees $`H`$ and may acquire another signal $`Z`$ with $`I(X;Z\mid H)=o(n)`$ bits. This even permits designing a signal directly from the whole true file. It includes adaptive investigations that obtain a sublinear number of binary answers. All information acquired beyond the public record must be included. Only then draw a fixed number of advisers uniformly without replacement and specify a bounded decision problem about their orientations. For instance, hire an adviser to be right, find a revealing mistake, predict a new panel's majority, or decide whether to buy another comparison.

## Theorem 90 · What these purchases build

One function $`B=B(t,w)`$ controls the following conclusions as $`n`$ increases at fixed $`t,w`$. It is a squared predictive bias between zero and one, defined independently on a random tree below.

| Use of the public history | Limiting fraction of full improvement in squared prediction error |
| --- | ---: |
| Relative orientation of a new pair | $`B^2`$ |
| Orientation of a new individual | 0 |
| Same individual, after verifying a uniformly random adviser | $`B^2`$ |
| Same individual, after verifying a carefully selected adviser | $`B`$ |
| Best attainable on that individual with any $`o(n)`$ further bits of information | $`B`$ |

The fractions also apply to expected extra earnings on uniform-fee offers for these binary facts. Subtract blind earnings and divide by the improvement if the fact were known. The single-adviser result concerns an **unannounced** individual.

**When is the effect present?** Put $`\lambda=t w^2`$. Then $`B=0`$ for $`\lambda\le1`$. Above one,

```math
 1-1/\lambda\ \le\ B\ \le\ \rho(\lambda),
 \qquad \rho=1-\exp(-\lambda\rho)
```

with the largest solution used. At $`w=1`$ the upper bound is exact. For example, at $`t=2,w=1`$ the selected and random verifications give about 79.7% and 63.5%. At $`t=1.1,w=1`$ they give 17.6% and 3.1%. Their ratio is unbounded as the threshold is approached from above. Both benefits then vanish.

**What else can the same verification do?** There are signed scores $`u_i(H)\in[-1,1]`$, one per adviser, and a fair orientation bit $`D=D(X,H)`$ conditional on $`H`$. The scores summarize the relative facts. Their mean square tends to $`B`$. Given the public history, further signal and randomly requested indices, the joint law of the requested signs is approximated as follows.

1. Draw one common sign according to the conditional law of $`D`$ given $`H,Z`$.
2. Given that sign $`d`$, draw the requested signs independently, each with mean $`d u_i(H)`$.

The expected total variation error tends to zero for each fixed tuple length, along every allowed sequence of policies and signals. Thus it suffices for **any** such future decision with uniformly bounded payoffs. With positive $`B`$, one can infer $`D`$ with vanishing error by independently establishing the orientation of the adviser with the largest $`|u_i|`$. This single experiment attains the limiting value of knowing $`D`$, which upper bounds all the allowed alternatives for all these decisions at once. When $`B=0`$, the random local facts remain asymptotically fair and independent even after the extra investigation.

For example, on the product of $`r`$ randomly requested signs the available fraction of squared-error improvement is

```math
 \begin{cases}
 B^r+o(1),& r\ \text{even},\\
 B^r E[(E[D\mid H,Z])^2]+o(1),& r\ \text{odd}.
 \end{cases}
```

Pressure to learn the even facts reaches well beyond the original comparisons. For the odd facts, all the additional **useful** information at this scale can be described by confidence about one sign.

### What determines the scores and the curve?

Compute the matrix $`R_{ij}=E[X_i X_j\mid H]`$. Multiply a unit leading eigenvector by the square root of its eigenvalue to obtain $`u`$, breaking ties and choosing its sign by any fixed convention. Take $`D`$ to be the sign of $`X\cdot u`$, using $`X_1`$ at zero. Global reversal leaves the history equally likely, making $`D`$ fair given $`H`$. The selected adviser is unusually diagnostic of the common orientation. Its score can be found from the history alone. Exact posterior calculation may be expensive.

Start a fair sign at the root of a tree. Each node independently has a Poisson number of children with mean $`t`$. Each child copies its parent correctly with probability $`(1+w)/2`$, independently. Reveal the tree and signs at depth $`L`$. Let $`B_L`$ be the mean square of the resulting posterior mean at the root. Then $`B=\lim_{L\to\infty}B_L`$. This experiment is a way to calculate the public market's capacity. **No customer in the market sees these boundary signs.**

### Why it works

Opposing aims make the best purchase frequency one half at any belief. Significant departures from this frequency cost earnings. Almost all local neighborhoods of paid reports therefore look like trees drawn at the specified density, even when buyers see what earlier buyers did. Giving away the true signs at a neighborhood's boundary provides an upper bound on what distant comparisons can teach. To match it, one can try a list of tentative signs for a small fraction of the advisers, infer the rest locally, and judge the resulting predictions on a fresh part of the paid business. The list can be exponentially large. This is an existence argument about available evidence.

Matching these bounds forces the posterior pair predictions to be close, in mean square, to a single table of products $`u_i u_j`$. A second argument shows that even tailored extra information with sublinear cost cannot remove the remaining local uncertainty on average. Random local requests can benefit from aligning the scores. [Proof I](public_tree.md) establishes the first claim using known tree reconstruction theory. [Proof II](one_bit_proof.md) establishes the second, including the choice of a verification.

### Which assumptions matter?

The theorem concerns the **public record** and a reader who knows the observation law. A direct statistical analyst with the same evidence has the same possibilities. Success in buying comparisons need not teach one participant how to perform the decoding. An externally supplied graph of comparable observations can also suffice. The economic part explains when such evidence arises from consequential judgments, with an explicit tolerance for departures from optimal use.

A question announced first can be answered by buying the particular signs requested. A fixed rare adviser can behave differently from a uniform draw. Correlated errors, selective disclosure of negative results, changing orientations or a single prevailing aim require new analysis. And paying for the best verification may still be unattractive. [The next result](anchor_market.md) gives that decision and the continuing room for disagreement about what to value. [Reading only the old decisions](reading_choices.md) can also suffice, with a separate risk when their reliability is unknown.
