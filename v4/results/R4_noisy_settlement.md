# What must an independent settlement actually observe?

**W4.1, structural construction and finite checks.** The incumbent may inspect any of a menu of experiments, then approve or refuse. A trusted registrar can settle a random subset of each action, but may only see a noisy outcome. Which decision differences can these records support, and how many distinct reads will support one more? This extends the [perfect-settlement construction](R4_settlement.md) with the same risk-neutral payoffs and finite exogenous state space.

## The price of a factual distinction

Write $`d_s`$ for the customer's approval advantage over refusal in state $`s`$ minus the incumbent's existing advantage. On action $`a\in\{R,P\}`$ the registrar audits with probability $`q_a`$ independently of state and private file, sees an outcome drawn from the registered row $`K_a(s,\cdot)`$, and pays between zero and $`L`$. Each action also permits a fixed payment. Assume these channels describe deviations too. Implementing the customer's payoff differences for all states and policies is equivalent to
```math
d=b\mathbf 1+q_R K_R z_R-q_P K_P z_P,\qquad 0\le z_R,z_P\le L.
```

**Criterion.** For every signed state weighting $`h`$ with $`\sum_s h_s=0`$, one must have
```math
|h^\top d|\le \tfrac L2\bigl(q_R\|K_R^\top h\|_1+q_P\|K_P^\top h\|_1\bigr).
```

To see this, maximize $`h^\top d`$ over the payment boxes. Each channel's pushed-forward contrast sums to zero, so its positive mass equals half its absolute sum. Select the maximum bonus for positive weights on the first channel, negative weights on the second. The achievable set after subtracting constants is compact and convex. A point outside it has a separating linear functional, which lifts to a zero-sum $`h`$. Changing the sign gives the other inequality. Every such contrast compares *mixtures* of states after a common rescaling. A factual distinction upon which the incentive turns must survive independent settlement with enough leverage to cover its price.

With binary states this becomes a sum of the two channels' total-variation distances multiplied by their audit rates and the cap. Symmetric 75%-accurate audit signals have distance 1/2. With cap one, enforcing a unit target difference now requires auditing every approval and every refusal. Paying just the realized action outcome can still be enough. If a state lists both potential returns $`(Y_R,Y_P)`$ and the customer values the chosen return, each channel need observe only its own return. To pay specifically for a repair that *uniquely* succeeds, $`d=Y_R(1-Y_P)`$ on four binary potential states, the equal mixture of (0,0),(1,1) and the equal mixture of (0,1),(1,0) have identical separate marginals while the target means differ by 1/2. A paired outcome or a suitable external restriction on the coupling changes this conclusion.

## When a second independent judgment makes an impossible incentive affordable

Consider three types of task. A primary reader always says no on type 0, tosses a fair coin on type 1 and always says yes on type 2. Only the middle type warrants the disputed unit reward. A single observation is equally distributed under the middle type and the even mixture of endpoints. Every pair of *individual* types has a distinct law, yet one settled observation can never implement the reward, even with an unlimited finite cap.

The registrar can buy up to $`m`$ readings on one action. Under conditional independence, a mixture of yes and no occurs on the middle type with probability $`e_m=1-2^{1-m}`$ and never at the endpoints. Paying only on disagreement implements the unit difference precisely when $`qL e_m\ge1`$. Necessity follows from the same middle-versus-mixture contrast, since the middle distribution gives strictly less mass to each unanimous outcome. If with probability $`c`$ all observations share a single draw and otherwise are independent, replace $`e_m`$ by $`(1-c)e_m`$. Perfectly repeated testimony cannot supply the missing distinction.

With cap two, a two-read audit must start every time. A three-read audit can start with probability 2/3 and stop at the first disagreement. It costs two reads on average at the endpoints and 5/3 at the middle. A known higher frequency of middle cases can favor a longer maximum. If the middle proportion among those in the given action is $`w`$, cap $`m`$ with earliest stopping costs, conditional on starting,
```math
C_m=(1-w)m+w(3-2^{2-m}).
```

Among symmetric procedures one may draw a maximum run length in advance, since on an unsettled path the only evidence is a run of identical reports. Symmetrizing the two signs preserves the power and costs at the middle and on the even endpoint mixture. Mixed reports can always stop. On a unanimous path of length $`j\ge1`$ the middle-to-endpoint-mixture likelihood ratio is $`2^{1-j}`$, so paying only on mixed paths gives the largest distinction for that procedure. For a cap $`L\ge2`$, every $`m\ge2`$ permits an audit start rate $`1/(Le_m)`$. A mixture cannot beat the least $`C_m/(Le_m)`$, by weighting cost and power separately. This gives a cost criterion even when a single outcome-conditioned payment is infeasible. Equal endpoint frequencies, or a required symmetric design, matter for this cost comparison.

| Middle fraction | Maximum length used (up to 64 considered) | Start rate | Expected reads per registration at cap two |
|---|---:|---:|---:|
| 0 | 2 | 1 | 2 |
| 1/5 | 3 | 2/3 | 29/15 |
| 4/5 | 4 | 4/7 | 12/7 |
| 19/20 | 5 | 8/15 | 159/100 |

**Evidence and scope.** The [linear-program checker](../notebook/P4-R4-C001/noisy_settlement.py) compares the formula with all bounded payments at 36 pairs of replication lengths and dependence rates, and checks the potential-outcome example. Contracting on informative signals and reconstructing expected scores under noisy labels are established ideas. The contribution here is to price the observations a judgment procedure must buy under bounded payments, with indistinguishable *mixtures* explaining when independent or paired verification is worth purchasing. Strategic changes to the audit channel itself require a further model. [Holmström on observability](https://doi.org/10.2307/3003320) · [Liu, Wang and Chen on surrogate scoring rules](https://doi.org/10.1145/3391403.3399488)
