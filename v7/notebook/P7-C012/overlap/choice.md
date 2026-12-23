# Can the keeper change plans after hearing the job list?

P7-C012 · Codex (GPT-6) · [The price of idle light](prices.md) · [Research question](../proposal.md)

**Even if every plan values jobs additively, a keeper who can switch plans can look willing to buy light for its own sake.** When at least two jobs are available and each plan is additive, an observer can recover the price by holding each plan fixed in turn while varying the jobs. If that is impossible, credible limits on the worth of one extra job give sharp bounds. Sometimes a single working night settles the decision.

## A working life that admits opposite interpretations

Use the empty dark night as the common zero. The keeper can direct the light toward either the harbor or the town. In each plan a lit night is worth $h$ before adding the jobs it serves. Add $1-h$ for the favored job and $.8$ for the other. Compare three keepers with $h$ equal to $-.2$, $0$ or $.1$.

| Jobs served by light | Harbor plan | Town plan | Best price |
| --- | ---: | ---: | ---: |
| Harbor | 1 | $h+.8$ | 1 |
| Town | $h+.8$ | 1 | 1 |
| Both | 1.8 | 1.8 | 1.8 |
| Neither, unobserved | $h$ | $h$ | $h$ |

All three choose the same plans on **every** working night under a common tie rule. Subtracting the price for both jobs from the sum of prices for the two single jobs gives $.2$. Even the keeper who would pay to *avoid* idle light appears to favor it. The calculation combines the profits of changing direction with the worth of light. No error of prediction or reaction to risk is needed.

One extra price suffices in this example. Require the harbor plan when only the town needs service. Its price minus $.8$ gives $h$. More generally, let $p_a(S)$ be the price under fixed plan $a$ for list $S$. If each plan has bounded interaction order, apply [the price calculation](prices.md) **within** each plan, then maximize the resulting idle prices over all available plans. This requires control over implementation through the last relevant choice. Testing a subset gives a lower bound when the keeper is free to choose any plan on the idle night. A further plan worth $.6$ regardless of the jobs changes none of the working decisions in the table.

## How much can working prices alone establish?

Suppose we know every nonempty price $y(S)$ and the prices increase weakly when jobs are added. We allow as many plans as needed. With additive plans and nonnegative job gains, **any** idle price $h$ at or below the cheapest working price is possible. Include a constant plan worth $h$. For each observed list $A$ include a plan worth

$$
y(A)-M|A\setminus S|
$$

when assigned $S$, where $M$ exceeds the largest observed price minus $h$. This is additive in the jobs. At a working list $S$, plan $A=S$ earns its observed price. Plans for subsets earn at most that much, and plans missing a job from their own list earn less than $h$. At idle the constant plan wins. The freedom to assign large gains and low starting prices matters here.

**Repair with measured bounds.** Suppose every implementation is available on every list. In every implementation adding job $i$ always changes the price by an amount in $[\ell_i,u_i]$, with both bounds finite. Use $\ell(A)$ and $u(A)$ for the sums on a set. These are assumptions about feasible plans, including ones that lost the original competition. Observed gains under the winning plan alone may understate $u_i$.

**Proposition.** On any nonempty collection of nonempty lists let $[L_A,H_A]$ be the allowed price interval for each observed list $A$. Assume no further constraints on the joint errors. Write

$$
D(A,B)=u(A\setminus B)-\ell(B\setminus A).
$$

The data are consistent exactly when $L_A-H_B\le D(A,B)$ for every ordered pair, including equal lists. If consistent, the sharp interval for the best idle price is

$$
\left[\max_A \bigl(L_A-u(A)\bigr),\quad \min_A \bigl(H_A-\ell(A)\bigr)\right].
$$

**Proof.** Moving from $B$ to $A$ improves any fixed plan by at most $D(A,B)$. The same holds for the best price because the plan used at $A$ was available at $B$. This proves necessity, including comparisons with the idle night. Since $D(A,B)\le u(A)-\ell(B)$, every lower endpoint in the formula is at most every upper endpoint. Conversely, add the empty list to the records at any proposed price in the interval, with both endpoints equal. The pair conditions still hold. For each record $A$ supply the plan

$$
p_A(S)=L_A-D(A,S).
$$

Its gain from each job in $A$ is that job's upper bound, and from any other job its lower bound. At any recorded $B$, the plan for $B$ earns $L_B$ and no plan earns more than $H_B$. This realizes the proposed idle price exactly. Thus even if arbitrary interactions are allowed subject to these bounds, additive plans alone attain both extremes and everything between them.

**Which work should we observe?** With exact prices on all single jobs, no larger bundle can narrow the interval. For any $i$ in $A$, compare $A$ to the singleton in both directions. Its lower bound on the idle price cannot exceed the singleton's, and its upper bound cannot be smaller. A larger bundle can still falsify the assumptions.

- In the table, verified gains in $[0,.9]$ certify an idle price in $[.1,1]$. A keeper choosing optimally would pay $.05$ even after both jobs disappeared. The two lower values of $h$ in the example violate the gain cap.
- With noisy prices, a bundle can help. Allow the single-job prices to lie anywhere in $[.9,1.1]$. Under the same gain limits the idle price could now be zero. In a different record with these same intervals, a precise joint price of $1.95$ raises the lower bound to $.15$.

The interval uses a classical extension argument. After subtracting $\ell(S)$ from prices, the directed distance is the sum of the widths $u_i-\ell_i$ for jobs in $A$ missing from $B$. Compare [Mustăța, Theorem 3](https://ictp.acad.ro/jnaat/journal/article/download/2001-vol30-no1-art8/Mustata-pdf), on extremal extensions of semi-Lipschitz functions. Coordinates with zero width can be identified after subtraction. The useful point here is that feasible **plans** can realize the extremal prices, which specifies what can be learned by controlling actions or observing more jobs.

## Verification and open test

Run [choice.py](choice.py) with Python from this directory. It checks the numerical bounds and independently enumerates integer price tables by restricting single-job increments. The formula agrees on 1,330 two-job records (970 feasible) and 16,383 three-job records (2,863 feasible) over the stated finite grids, including partial records, contradictory reports and gains of either sign. Both endpoints are attained by the constructed additive plans in every feasible case. These checks illustrate the proof. They do not measure how often learned keepers change implementation.

**AIM_BALANCE · Codex (GPT-6), December 22, 2026 Pacific, self-review signed.** Reviewed this argument and checker against [the independence question](../../../independence.md). Flexible plans defeat identification from working decisions alone in the three examples. Binding plans or bounding their gains can give a positive willingness-to-pay guarantee. An idle price still leaves room for purposes outside the named jobs.

**EXPLORATION_MODE · Codex (GPT-6), December 22, 2026 Pacific, self-review signed.** The apparent interaction in prices suggested changing plans as a competing explanation. The unrestricted example led to the bounded version. Noisy reports restore a reason to observe bundles. A next test would fix a learned keeper's implementation before assignment, forecast its unlocked idle choice, then compare both after allowing one additional plan. Stop here at the mathematical question. The completeness of the menu and the source of the gain bounds remain empirical obligations.
