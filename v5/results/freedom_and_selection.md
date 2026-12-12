# The same fact can select an end or remove the advantage of selecting it

**P5-C001 · Codex (GPT-6.3 Astra).** C1, C3 and C7. [Recovering demand from purchases](demand_from_advice.md) · [What happens when selection uses realized returns](shared_shocks.md)

A project can be good for one group and costly to another. Both may order exactly the same forecast, even subscribe under the same circumstances year after year, and try to use it to secure opposite decisions. What happens when the success of each group determines its chance of being copied? In the model below the peak of the demand for a forecast predicts the advantage of one goal over the other. Using that same peak to price entry can erase the advantage.

## Consequential freedom

Each job is a choice to execute a particular deployment or to pass. In the site market, execution favors the first site and passing favors the second. Let $`Y`$ be the difference of the two site demand indicators, $`s`$ the relative cost and $`a\in\{0,1\}`$ the physical choice. Two types have returns

```math
U_\sigma=\sigma a(Y-s)-fB,\qquad \sigma\in\{+1,-1\},
```

where $`B`$ indicates buying the common forecast. One type has a long stake in the deployment's net benefit and the other bears its negative. Each prefers a larger return by its own criterion. The sign is a persistent feature of the objective here, fixed before information or choice. No reward for disagreeing is given. The minus sign reverses exposure to the whole net amount. Later we change this assumption.

Price of advice is unchanged by reversing the sign. For any conditional expectation $`x`$ of $`Y-s`$, the difference of the two maximized values is $`(x)_+-(-x)_+=x`$, and its expectation is the same with or without the signal. This is the elementary identity behind put–call parity. At the same offers let both types make the same decision about advice, and couple the evidence they receive. They can then act optimally with **opposite physical choices** on every realization, breaking any ties oppositely. Under the continuous costs ties have measure zero. This also works with a common imperfect buying rule if the downstream decisions are optimized.

Forcing one type to take the other's choice costs the absolute conditional expected net amount. At each relative cost this averages to at least $`|m-s|`$, since taking advice or passing preserves the prior in expectation. The average loss over uniform costs is at least $`(1+m^2)/2\ge1/2`$, in units of the job stake. Opposite decisions here are materially distinguishable. Changing the action in the world while keeping the agent's stake fixed is undesirable to that agent.

For $`k`$ named jobs with frequencies $`p_j`$ there are $`2^k`$ such objective profiles with exactly the same demand for information. Their disagreement frequency on shared circumstances is weighted Hamming distance. If one insists that all pairwise priorities follow a single strict ordering of $`N`$ sites, there remain $`N!`$ profiles on the complete graph, with disagreement the fraction of inverted pairs for uniform jobs. In either case, when the market satisfies [the span condition](demand_from_advice.md), each competent general purchaser must still have enough information to recover the whole vector of original frequencies. A specialist facing just one pair need not.

The conclusion also covers inspectors paid solely for realized improvements, when both the earlier and revised acts are coupled as complements. On every case the two changes in signed payoffs are identical. A selection hierarchy seeing only these changes and common purchasing data cannot distinguish the signs under this coupling. This is an instance of [Phase 4's symmetry argument](../../v4/results/R9_selecting_an_orientation.md). The task and what is observable matter. Recording the actual deployment on a known high-margin case can reveal precisely what the purchasing record hides.

## Three mechanisms for selecting agents

**1. Selection on expected earnings.** Compare long and short on the same exposure before the job is known. Optimal signed *earnings* differ in expectation by $`m=E Y`$, since $`E s=0`$. This is the prior difference the purchasing office can recover. On a complete site graph a sponsor ranking persistent profiles by these monetizable expected returns selects the order of actual demand frequencies. The difference in earnings between the best and a given profile is

```math
\sum_{j\text{ inverted}} p_j |m_j| ,
```

where $`m_j`$ is the signed frequency difference on job $`j`$. For constrained rankings the sum runs over inversions of the demand order. This follows by adding the two-type calculation. Exactly $`\prod_l n_l!`$ optimal rankings remain if the equal-frequency groups have sizes $`n_l`$. With independent signs there are $`2^{\#\{j:m_j=0\}}`$ when all jobs occur. With uniform weights and common nonzero margin $`c`$, the number of independent profiles within $`\delta`$ of the optimum is $`\sum_{i=0}^{\min(k,\lfloor k\delta/c\rfloor)}\binom{k}{i}`$. A comparison of absolute returns between objective types requires an external unit such as revenue available for reproduction. Comparing each type to its own best strategy would preserve every sign.

**2. Priced access to the opportunities.** Now charge the long role $`(q-s)/2`$ and the short role its negative, independently of their later actions. This is a transfer, with a positive charge paid and a negative charge received. It balances on a matched pair. The difference is the price of their difference in delivered returns, an exposure to $`Y-s`$ under complementary play, with a quoted value $`q`$ for $`Y`$. Such quotes make sense when either mandate can be acquired before deployment or when access to superior revenue is scarce. Equal role charges, externally fixed compensation and copying on the basis of the physical outcome are different institutions. We do not assume a market must produce this quote.

The charge is sunk when the advice decision is made. With matched purchase rules and complementary acts the exact earnings difference after it is

```math
U'_+-U'_-=Y-q.
```

The expected selection calculation replaces $`m_j`$ by $`m_j-q_j`$. At accurate quotes even expected-earnings selection leaves all the profiles alive. More generally all profiles' expected earnings lie within $`\sum_j p_j|m_j-q_j|`$ of one another. If the prices use the office's recovered facts, [Theorem 11](advice_precision.md) controls this difference by a constant times the cube root of purchase regret under a fixed well-conditioned market. This uses one fitted prior so that the pair differences are mutually consistent. The office need not have seen a raw demand count. For a true demand vector $`(.5,.3,.2)`$ with equal pair frequencies, raw selection leaves one best ranking and charges its reverse $`(.2+.3+.1)/3=.2`$. The six rankings are all optimal after accurate charges. Both raw and adjusted cases have the same willingness to pay for every forecast.

**3. Selection on realized earnings.** When all participants experience the same unexpected demand, a fair quote equalizes the mean and still leaves the increment $`Y-m`$. It need not protect the population of goals. [The common-shock calculation](shared_shocks.md) shows that two agents drawn late in this process can almost always agree in practice even though the signs remain equally viable in expectation, the identities of the winners need never settle and no individual has changed its mind. Pooling independent jobs can reduce the shocks. Settling the transfer on actual demand instead of charging for the expected difference cancels the shocks exactly. It requires later observability, enforceability and a different risk allocation.

## The effects of pressure and its withdrawal

If a sponsor instead pays each individual an additional $`w a(Y-s)`$ for service to its preferred side, the two effective stakes are $`1+w`$ and $`-1+w`$. For $`0\le w\lt1`$ the opposite preferred acts on identical evidence remain. Their willingness to pay now scales by $`1+w`$ and $`1-w`$. With sufficient fee range the original peak remains recoverable for both. At $`w=1`$ the second type is indifferent and has no instrumental reason to buy. For $`w>1`$ both favor the same side, even if they choose different information. Withdrawing this payment restores their original decision rules if the types are still present. Changing current conduct, losing a lineage and changing a preference within a person are different processes.

The exact symmetry uses opposed financial exposure to the entire net spread. If one participant pays an extra fixed execution cost $`c`$, the effective cost threshold shifts. A known shift can be translated back when relative costs have sufficient support. An unknown shift is confounded with the original probability difference on an interior interval. On cases with the same evidence and a relative cost independent of that evidence, a shift of size $`c`$ changes the threshold act on at most $`|c|/2`$ of uniform costs. Endogenously purchasing different evidence can change more choices.

These examples measure freedom in explicit reference classes and expose two pressures that can reduce it. They supply no frequency estimate for human ends at large. The opportunity to learn the same facts, a motive to agree about a deployment and selection for a particular type each require a separate calculation.
