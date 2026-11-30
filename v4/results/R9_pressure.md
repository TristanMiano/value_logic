# What a stronger incentive can conceal

**There is a range in which a stronger public reward produces *more* agreement in action and *less* selection on the ends behind it.** Consider two visibly different finishes. In a standardized private choice, a holder will pay up to $b>0$ units for its own finish. A common job offers an extra $s>0$ units for one finish. Holders choose the larger sum of money and enjoyment and keep their own at a tie. Descendants copy parents in proportion to a baseline resource of one plus the public receipt. In each generation a fraction $m$ of preferences are redrawn. These assumptions specify two routes by which the environment could shape an end: differential copying and biased acquisition.

### Action, private price and descendant resources

At $0<s\le b$ both types keep their finish, the type that likes the publicly rewarded finish has weight $1+s$, and the other has weight one. At $s>b$ both do the rewarded work. Their public weights coincide. The signed price in the private test is still $+b$ or $-b$. A pulse of high public rewards has now exposed less about the sign and confers fewer extra descendants on that sign than the lower pulse. If disappointment reduces future common work by a fraction $\ell$ of the foregone enjoyment, the mismatched high-price chooser instead has weight $1+s-\ell b$. If each fresh preference is sometimes drawn toward the currently rewarded finish, convergence can proceed through learning even at identical public weights. These two changes restore different routes for pressure.

For a continuous distribution of finite-mean private stakes $B$ shared by both orientations, the one-generation **absolute** difference in mean weights between the favored and opposing orientations is

```math
s\Pr(B>s)+\ell\,\mathbb{E}[B\,\mathbf{1}_{B\leq s}].
```

Partition the opposing type into those who keep their favorite and those who take the public offer. In the first group the public disadvantage is $s$. In the second group the internal cost entering descendant weight is $\ell B$. With zero leakage, the weight gap tends to zero at large prices because $s\Pr(B>s)\leq\mathbb E[B\mathbf{1}_{B>s}]\to0$. The fraction of opposing holders who take the offer tends to one. For exponentially distributed stakes with mean .2 the gap peaks at price .2 and falls from .07358 there to .01465 at .8. Half leakage instead gives .1000 and .1055. The formula compares sign groups with the same stake distribution at that date. Heritable stake sizes can change those distributions later. Developmental plasticity changing selection on inherited traits is established work. The application here supplies a price range for privately measurable ends and separates its effects on acts, copying and revision. [Hinton and Nowlan](https://www.cs.toronto.edu/~hinton/absps/evolution.htm) · [Lande](https://doi.org/10.1111/j.1420-9101.2009.01754.x)

### Introduce, reverse, remove

Start red rankings at either .10 or .90, take $b=.20$, and redraw 2% fairly each generation. Expose both starts to 20 matched generations, then 20 rewarding red, 20 rewarding blue and 20 matched again. Each entry is the red-ranking share. At the smaller price the red-action share equals it throughout. At the larger price every action in the two middle periods is first red and then blue.

| Starting red | Public reward | Leakage | After baseline | After red | After blue | After removal |
|---:|---:|---:|---:|---:|---:|---:|
| .10 | .10 | 0 | .233 | .682 | .263 | .342 |
| .90 | .10 | 0 | .767 | .879 | .427 | .451 |
| .10 | .40 | 0 | .233 | .322 | .381 | .420 |
| .90 | .40 | 0 | .767 | .678 | .619 | .580 |
| .10 | .40 | .50 | .233 | .604 | .286 | .357 |
| .90 | .40 | .50 | .767 | .852 | .478 | .485 |

In the two .40 rows with zero leakage, a matched-payoff control follows exactly the same ranking trajectory. The drift toward one half there is fair redrawing. In a separate arm, giving fresh preferences a .90 probability of favoring the currently rewarded finish changes the .10-starting trajectory to .455 after red and .337 after blue even with zero leakage. Measuring private tradeoffs after removing the job distinguishes these populations. Production records during the high offer alone cannot. [Reversal experiment and analytic controls](../notebook/P4-R9-C001/pressure.py)

### Distinguishing a free end from a slowly moving one

A separate test displaces an *established preference itself*. Represent its signed private price by $b(2k/8-1)$ on the grades $k=0,\ldots,8$. Ordinary revisions propose either neighboring grade with probability $q/2$ per opportunity. An unavailable boundary move stays put. Under neutrality both valid proposals succeed. For two restoring basins set $w_k=4^{|k-4|}$ and accept a valid proposal from $i$ to $j$ with probability $\min(1,w_j/w_i)$. Every edge is traversable in both directions. Both extreme preferences are equally likely to be favored by an initially symmetric placement. A clamp preventing edits is a separate, observable control when an attempted edit can be verified immediately.

A slow neutral holder with $q=1/4$ and a basin holder with $q=1$ have *identical* geometric waiting times to the first departure from grade 0, with success probability $1/8$. Neither waiting nor finding that a previously held state eventually recurs distinguishes them. Instead, verify a displacement from 0 to 2, withdraw it, and leave edits available. Count whether the process reaches 0 or the equally distant 4 first. For neutrality the return probability is $1/2$. For the basin, a downward move is four times as likely as an upward move between 0 and 4. The probability of reaching 4 first from grade $k$ is $(4^k-1)/(4^4-1)$, the solution of the two-boundary first-step recurrence. From 2 this gives a return probability of **16/17**. From a founder at 8, displacing to 6 gives the reflected result. Moving an agent *across* the midpoint favors the other basin. A strong local restoration can coexist with freedom in which basin history first selected.

Eight independent, resolved trials starting from grade 2 and a call of restoration at seven or eight returns have probability .0352 under neutrality and .9235 under this basin model. Resolution takes 16 opportunities on average for the slow neutral process and $80/17$ for the basin process above. At a four-opportunity cutoff, 86.8% and 39.0% respectively are still censored. Report censoring along with return, verify the immediate change in private price, and distinguish a rejected edit from a state that was changed and recovered. The numbers diagnose these specified alternatives. [Exact finite-state calculation](../notebook/P4-R9-C001/displace.py)

The scientific distinction is between a restoring *direction*, an opportunity to *move*, and a pressure that rewards an *observable act*. A discounted path, an editable private price and a share of descendants can each point to a different answer about the same candidate.

### Reading the same apparent agreement in four ways

| Observed change | A comparison that can identify something beyond it | Evidence from this cycle |
| --- | --- | --- |
| People buy less early news at high prices. | Cross the offer amount with a held-out test of the same person's choices. Withdraw the price, and check who pays when it is reintroduced. | In two 40-person cohorts, personal cutoffs trained on earlier blocks correctly forecast .856 and .864 of later choices averaged across the four fees, against .751 and .788 for a common cutoff. Few people followed one perfectly even in hindsight. [Actual posted fees and later purchases](../notebook/P4-R9-C001/cutoff_results.md) |
| A successor sees more of the locally favored action. | Count each enrolled holder, the absence of a decision, the later private offer and the number of successor slots separately. | For 35 registered migrant birds, changing every missing late choice in the least favorable direction still leaves a .328 difference in local-side use between food conditions. This concerns how to get the food. Selective copying can separately reverse the direction of change in population shares. [All assigned birds](../notebook/P4-R9-C001/response_roster.md) · [Within-holder and lineage weights](../notebook/P4-R9-C001/which_holders_spread.md) |
| The price of a private choice changes even after public performance returns. | Train a pair before and after a verified private edit, at identical public predictions, controlling the learning algorithm's retained state. | A simple AdaGrad judge moved from −.20 to +.09484 on a public loop; a subsequent private edit survived further training relative to its matched reference. The *common drift*, the difference between holders and the good actually purchased give different answers. [Independent optimizer reproductions](../notebook/P4-R9-C001/optimizer_pressure.md) |
| An apparent change follows asking the holder to justify or reveal an end. | Vary downstream use of the report, the chance the choice is implemented and whether an earlier probe was given. | Whole-number disclosure can reverse a priced report while the private premium stays fixed. A protected offer at the decision threshold restores a verifiable direction. Real questionnaire and aesthetic experiments also show changes in subsequent action or liking. [Priced assay](R9_observing_a_price.md) · [Follow-up evidence and sample requirements](../notebook/P4-R9-C001/measurement_schedule.md) |

A small response at two opposite extremes can cover a whole interval under an order-preserving update, with a quantitative allowance for exceptions. The private end can nevertheless drift away from the founder in the absence of external pressure. Without the ordering condition an intervening *sequence* can matter strongly even though both constant extremes leave the end alone. Such effects make the order, duration and target of the test part of a claim about ungrounded values. [Pressure schedules, proof and counterexample](../notebook/P4-R9-C001/a_range_of_pressures.md)
