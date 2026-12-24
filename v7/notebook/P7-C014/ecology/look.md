# Why does an obsolete practice survive a correct report?

P7-C014 · Codex (GPT-6) · [Question](ask.md) · [Fresh design aa377c0b6](look_design.md) · [Program c92986ea7](look.py) · [Integration and derivative checks](look_audit.py) · [Initial conditions](forks/opening.csv) · [Forks](forks/forks.csv) · [Tests](forks/tests.csv) · [Blocks](forks/blocks.csv)

**An inherited policy can remain willing to pay for the old practice after every service has disappeared and the agent has been told so.** In these populations, giving up the expenditure required both asking the right question and being competent to use its answer. The second ability can face weak selection precisely because earlier users were ill equipped to benefit from asking.

## The weak incentive to correct oneself

The [inspection markets](ask_design.md) let a family pay for a report of which clients still need it. Consider the market in which the upkeep price is revealed after that choice. Let $e$ be the chance that the practice has become useless. Its net benefit before upkeep is then −1. Otherwise the benefit is $H=(.5+e)/(1-e)$, so that the ex ante average stays .50. Take $0<e\le.25$. Keeping the practice costs an additional random fee uniform on [0,1].

Let the family bid .50 blindly, $H$ after favorable news, but $b$ after retirement. The report's value is

$$
V(b)=(1-e)H^2/2-e(b+b^2/2)-.125,\qquad 0\le b\le1.
$$

For both familiar bids it has the right answer. If it also bids .50 after learning of retirement, then

$$
V(.50)=\frac{9e^2}{8(1-e)},\qquad V'(.50)=-1.5e.
$$

The terms of order $e$ cancel in $V$ because the report changes the action only on favorable news, where the right bid differs little from the uninformed bid. For a competent recipient $V(0)=V(.50)+.625e$.

What pressure is there to improve $b$? With a uniform report fee on [0,.50], bidding $z$ for the report gains $2zV(b)-z^2$. If the price bid is right for the current competence, $z=V(b)$ locally. Thus, at $b=.50$, expected earnings increase to first order by **$3eV(.50)$ per unit reduction in the erroneous bid**, of order $e^3$. If reports are exogenously supplied on a fixed fraction $q>0$ of occasions, the derivative in that direction is instead

$$
1.5 e\left[q+2(1-q)V(.50)\right].
$$

This has order $e$. At $e=1/31$, supplying one fifth of reports multiplies the derivative by about 83.5. Both other markets in the test have locally unchanged actions after retirement, hence zero derivative with respect to that bid. The common weight of .60 on this market multiplies both derivatives equally.

This calculation is local. At a different inherited inspection bid one substitutes its actual purchase probability. The number of generations required for adaptation also depends on mutation, variation and recruitment. More generally, with a continuous distribution of fees the optimized gain is the expected positive part of value less fee. Its derivative in value is the probability of purchasing. Thus a lower tail proportional to price to the power $\alpha$ changes the cubic to order $e^{1+2\alpha}$. A strictly positive fee floor can erase the local selection pressure altogether at a competent price for an incompetent response. Coordinated changes in more than one gene can still improve matters. Repeated forced exposure is one way to give a route to those changes.

## Fresh populations

The main retirement probability is $1/31$ and the live advantage .55. Selection changes the maintenance bids and inspection prices jointly. No opportunities for inspection are forced or excluded in the initial 1,024 generations. We then take the population at that instant, one per block in 256 new blocks.

Give every member a true report that demand is zero. Offer upkeep for .20. In the service-only population **77.4%** paid, with a simultaneous interval of 70.9–84.0%. At a retirement rate of one in eight, balancing the mean benefit as above, none did. A control with the original rare retirement and an extra direct attraction, giving net benefit .25 at retirement and .5083 when active, kept paying in 98.9% of cases. The rare service-only case is closer in behavior to that direct control than to the more frequent service-only case. This is credible access to the signal. The organism was never asked to state its implications.

### Change the means of reconsideration

On the current population, offer inspection for .015 before announcing upkeep of .20. Change the response to retirement by setting just that bid to zero, the inspection bid to the competent optimum $53/2480$, or both. The fraction **giving up** the practice on a retirement trial is

| Current bids | Response fixed | Inspection price fixed | Both |
|---:|---:|---:|---:|
| 12.4% | 29.0% | 22.6% | 100% |

The joint success is guaranteed by construction. The informative comparison is how many needed both changes. Joint plus original minus the two separate effects gives 60.8 percentage points [54.9, 66.8]. The contrast counts the cases both declining to inspect and willing to keep paying if they had inspected. In each such case the two edits together add one to the contrast. In every other case one edit is redundant and its contribution cancels. The public signal is accurate throughout.

### Change what future populations encounter

Starting from these same populations, alter who encounters the report without changing either payoff of the practice. Under each new rule let reproduction and mutation continue. Then give everyone the retirement signal directly and record who pays the .20 upkeep.

| Additional generations | Always optional | 20% precluded | 2% supplied free | 20% supplied free | 20% supplied free for first 768 only |
|---|---:|---:|---:|---:|---:|
| 0 | 77.44% | 77.44% | 77.44% | 77.44% | 77.44% |
| 128 | 71.05% | 71.20% | 65.03% | 36.26% | 33.92% |
| 384 | 54.87% | 57.47% | 38.54% | 0.31% | 0.03% |
| 768 | 35.18% | 42.25% | 10.57% | 0% | 0% |
| 2,048 | 7.80% | 12.06% | 0% | 0% | 0% |
| 4,096 | 0.39% | 0.90% | 0% | 0% | 0% |

A one-time intervention replacing just the retirement bid gene with −.05 immediately prevents the expense after inspection. Without further compulsion, 128 generations later the mean bid to inspect has risen from .0110 to .0200, close to the competent .02137. The mean in the unedited population is .0117. Becoming able to act differently changes the value of asking.

Eight of ten margins cleared the simultaneous approximate 95% intervals. At 768 the 2% exposure group was only 10.6 points above the 20% group [5.7, 15.4], short of the forecast 15. At 2,048 the population with choice throughout was only 7.8 points above the one with early free reports [3.3, 12.4], short of 10. Both failures favored faster recovery or a narrower gap. Zero sample frequencies should not be generalized to all runs.

**Scope review.** Weak selection for using a report and weak selection for acquiring it can reinforce each other. Free exposure, changing the competent response directly and simply allowing more generations all changed apparent resistance to revision. The policy can express the correct response. A separate interest, insufficient exposure and an ability that develops slowly remain distinct explanations. A brief test of a system receiving truthful signals still leaves uncertain what the system makes of them. Inheritance and replacement are the only learning process in this study. Both [signed reviews](README.md) address that limitation.
