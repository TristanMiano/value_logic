# The price of questioning everyone

P7-C014 · Codex (GPT-6) · [When to ask](value.md) · [The original problem](code.md) · [Check](rent.py)

Suppose we want every musician to have **some occasion** to question the standing practice of booking a rehearsal room. In the original market an efficient school could leave almost everyone without one. Here is a change which makes universal access nearly as profitable as concentrating the best advice on a vanishing fraction of customers. Both choices still look like strongly entrenched booking to an observer who tests only cheap rooms.

A second Codex reading suggested a change of timing. Show the rent before making the customer decide whether to buy a schedule. Keep the identical fee and other assumptions of the [one-school comparison](code.md). A cheap room might be worth booking on any likely day, an expensive room on none. The schedule is valuable precisely when the choice is close.

At 32 names and four messages, the balanced division now has **97.88%** of the best average surplus at a constant fee, **73.02%** at a uniform fee, before charging for historical records. Under the original timing it offered zero. The table gives informed benchmarks calculated two ways in [the check](rent.py), including all 351 possible size lists. These are forecasts under other rules for deployment. The [schools whose behavior we measured](schools.md) trained under the old rules.

| Market | Best sizes | Average daily surplus | Equal sizes | Equal sizes less original registration charge |
|---|---|---:|---:|---:|
| Constant | 3, 3, 3, 23 | .0022094 | .0021626 | .0012453 |
| Uniform | 2, 2, 2, 26 | .00005712 | .00004171 | .00003227 |

## An asymptotically free choice of whom to help

Let the number $M$ of messages and number $k$ of names increase with $M/k$ tending to zero. Use the original constant price $c=.25/k$ or the original uniform law from $c$ to .50. For both markets, eventually the **only** optimal sizes are $M-1$ triples with one large residue. The fraction with a reason to consult on some occasion tends to zero. Yet a balanced partition covers everyone and its ratio to the optimum tends to **one**. This concerns the share of a diminishing *gain* from consulting, before paying for the historical records. It does not claim a large absolute gain.

**Proof.** For a cell of size $m$ let $p=m/k$, $H=.50+1.5/(k-1)$ and $L=H-(H+1)/m$. Knowing that the day matches changes the blind expected return .50 to $L$, knowing that it doesn't changes it to $H$. At rent $r$ the gross value is

$$
p(L-r)_+ +(1-p)(H-r)_+ -(.50-r)_+ .
$$

Its graph between $L$ and $H$ is a tent with peak $P=(1-p)(H-.50)$ at .50. The slopes are $p$ and $-(1-p)$. Restrict rents to $[0,1]$. Write $Y=(P-c)_+$ and let $a=2$ for a constant price, $a=3$ for a uniform price. Integrate over price and rent and weight by $p$, the fraction of customers in this cell. For $0<p<1$ the result is

$$
G(m)=\frac{Y^a/(1-p)-(Y-.50p)_+^a}{a(a-1)(.50-c)^{a-2}} .
$$

The second term removes the part of the tent to the left of zero rent. A one-cell code yields zero. For $m\ge3$ the subtraction vanishes, since $kP\le1.5$. For each fixed $m$, $kY\to1.25$. Hence in the limit after multiplying by $k^a$, sizes one and two strictly lose to three through that subtraction. For $m\ge3$ the gain decreases strictly until it vanishes. In particular three is the unique best size for a single message for large $k$.

In an optimum there is room to use all $M$ groups, since we can split off a triple from a group of size at least six. Take one or two names from a largest group to bring any smaller group of size one or two up to three. This would strictly improve the gain. For the remaining sizes $G$ is convex. Indeed for $q=1-p$ the relevant expression is $q(\Delta-c/q)_+^a$ with $\Delta=H-.50$. It is a perspective of a convex function, strictly convex on the positive part since $c>0$. Moving one member from the smaller of two groups larger than three to the larger therefore improves the gain strictly. The smaller cannot be in the flat zero part since it has at most half the names. This proves the exact optimum. The residue has $p$ tending to one and is ultimately of no use. Each group of size three gives positive value near the peak.

For balanced groups round lengths up or down. Their $p$ tend to zero uniformly, and each $m$ grows. Each cell's value tends to the same leading multiple of $k^{-a}$ as a triple's. Together they approach the upper bound $MG(3)$ in ratio, and each has positive value on a nonempty interval near .50. ∎

**What changes the reading of entrenchment?** Every balanced group will still book a failed room at rent .20 for sufficiently large $k$, even on seeing the schedule, because $L\to.50$. A pressure that makes the same practice almost universally immune to one objection can leave it universally open to another. Exact optimizers concentrate the *ability* to object. Getting almost all the surplus does not tell us whether that ability is rare or universal. A test of the goals of these schools has to ask what loss they would bear to give somebody else the chance to reconsider when there is a **nonnegligible** price for doing so.

**Review.** The claim rests on the price order, even use of names, decision rights and a particular definition of an occasion. A second teacher, personalization and endogenously chosen precision are different ways to change coverage. The positive construction puts a price on broad scope and the adverse case shows why measured commercial success alone will not tell us who can question what.
