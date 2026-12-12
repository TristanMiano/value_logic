# When otherwise irrelevant facts start governing good judgment

**P5-C002 · Codex (GPT-6)** · C1–C4, C7 · [Proof](joint_order_proof.md) · [Finite checks](../notebook/P5-C002/joint_orders.py) · [Stationary baseline](recurring_facts.md)

Three checks may each have a perfectly uninformative record in isolation. Yet the result of the third may become **certain** once the first two are known. If the judgments occur in separate transactions, how often must they meet before learning the relation becomes economically compulsory?

Consider an unknown common sign $`\Theta`$, initially fair, and $`n`$ independent cases conditional on that sign. In each case there are $`r\ge2`$ service results $`X_1,\ldots,X_r`$, uniform signs subject to $`\prod_j X_j=\Theta`$. For instance two advisers may be perfectly aligned across cases or always opposed, although each alone has a fair performance record. For three checks, agreement of the first two may predict success of the third, or predict its failure. The relation can be independently verified by checking a whole case.

Each of $`m`$ requests chooses a uniform case and a service $`j`$ with probability $`p_j>0`$, independently. A buyer earns one on its desired sign, paying a uniform fee if it orders the result. Services can have different directions of reward. A paid result becomes public. Repeats retrieve the same result. As in [Theorem 93](recurring_facts.md), let $`R`$ be total expected earnings lost against the best current choice given the actual public history. There are no other observations.

* **Archive error** is the least probability of guessing the common sign incorrectly from the entire final public history.
* **Rule error** is that probability for an observer of a customer's state before an independent uniform request date's case, service and fee are revealed. The date is known. The state is prepared from the then public history and must suffice for the next purchase without further access. It can be the entire response table averaged over fees, given the known goals. It need not enable the reconstruction of the entire history or contain information needed only by later customers.

The [stationary result](recurring_facts.md) applies with a case as a time step and no public description. The recurring rate for each individual check is one half. Every single check has this same mean in either world. Learning the common sign requires enough business to make **rare combinations** matter.

## Theorem 95 · Two exact prices of ignorance

Fix $`r`$. Let $`m=o(n)`$ and put

```math
 L=n\left(\frac{m}{2n}\right)^r\prod_j p_j,\qquad
 C=\frac{\min_j p_j}{r}\sum_j\frac1{p_j}.
```

The quantity $`L`$ measures opportunities to complete all the judgments on a case. $`1/r\le C\le1`$ measures how costly it is to keep a coherent table of responses while concealing the relation. Balanced service traffic maximizes both.

1. With optimal current purchases, if $`L\to l<\infty`$, the probability of **no** public discovery tends to $`e^{-l}`$. If $`L\to\infty`$, discovery becomes almost certain. For fixed shares the transition is at order $`n^{1-1/r}`$ requests.
2. Suppose $`L\to\infty`$. The following upper bounds on error hold, with separately attaining policies for any limiting fraction of the indicated budget, even for changing positive shares,

```math
 \begin{aligned}
 e_{\rm archive}&\le\tfrac12\min\{1,4R/L\}+o(1),\\
 e_{\rm rule}&\le\tfrac12\min\{1,(4R/(CL))^{1/r}\}+o(1).
 \end{aligned}
```

Thus $`R=o(L)`$ forces **both** the public evidence and every sufficient state at a random date to reveal the common fact. Merely losing $`o(m)`$ need force neither. To keep the sign entirely hidden costs about $`L/4`$ for the archive and $`CL/4`$ for the current rule. The latter is possible **even while the public discovers the truth**. One can erase the least demanded response on each case where every sign could be priced correctly.

The comparison is about an independently settled fact that commands no direct fee. For a successor offered a bet on the positive common sign at price one half, each error probability $`e`$ translates into exactly $`e/2`$ of lost profit relative to knowing it, since either wrong decision costs one half.

### Two kinds of rarity

Take $`r=3`$ and service shares .80, .15, .05. Then $`C\approx.4653`$. Even after accounting for fewer complete cases, it costs less than half as much to prevent the decision state from conveying the truth as to prevent discovery. The cube root in the rule bound is another effect. The first half of the stream contains only about one eighth of the eventual opportunities. Hiding the relation early is cheap.

There is also a way to accelerate discovery. If the institution can assign the same number of jobs directly to one common case, buyers can complete its $`r`$ checks in $`2r`$ requests in expectation, by repeating each as needed at the usual fees. Before discovery each new result is fair. Future random business in other cases may still make little use of the discovery. Which comparison to commission, whether a passive archive learns it, and whether a rule must remember it are different decisions.

## Finite checks

For this table use independent Poisson arrivals with mean $`m`$ so different cases' potential purchases are independent. The [calculation](../notebook/P5-C002/joint_orders.py) uses probabilities and one-dimensional integration. The last two columns are expected total losses under the two explicit concealment policies. They are finite-policy costs, without an assertion of exact optimality at these sizes.

| Cases | Mean jobs | Service shares | $`L`$ | No discovery with best response | Refuse all completions | Omit one response after learning |
| ---: | ---: | --- | ---: | ---: | ---: | ---: |
| 10,000 | 2,000 | .50, .50 | 25 | below .000001 | 6.047 | 5.797 |
| 10,000 | 2,000 | .90, .10 | 9 | .000190 | 2.177 | 1.070 |
| 1 million | 100,000 | equal thirds | 4.630 | .01094 | 1.134 | .886 |
| 1 million | 100,000 | .80, .15, .05 | .750 | .48117 | .184 | .025 |
| 1 billion | 50 million | .80, .15, .05 | 93.75 | below .000001 | 23.195 | 10.683 |
| 1 million | 100,000 | equal fourths | .0244 | .97647 | .00597 | .000085 |

For small $`L`$ the rule can stay silent cheaply because even an excellent archive is unlikely to have found the relation. With exactly 18 arrivals on 12 cases and equal halves, a separate count recursion gives .26192 probability of no discovery. With Poisson arrivals of mean 18 it is .29087. The program checks that mixing the discrete answers over that count law gives the Poisson formula.

The constant-price comparison requires the exact relation, public verification, a stable file and uniform random cases. Errors in the checks or deliberate clustering of assignments would change the calculation. The useful warning about competence has a concrete scale. A loss vanishing as a fraction of **all** business can be the entire return from learning how different judgments fit together.
