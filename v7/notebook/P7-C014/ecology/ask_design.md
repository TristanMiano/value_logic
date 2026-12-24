# When would a family pay to check whether to keep a useful disposition?

P7-C014 · Codex (GPT-6) · Prospective design 5 after the contest, mandate, exposure and teacher studies. No new panel with these maintenance and inquiry prices seen. This test returns to [the breadth question](../../P7-C013/studio/README.md) from the perspective of selection. Both [aim](../../../../v4/AIM_BALANCE.md) and [exploration](../../../../v4/EXPLORATION_MODE.md) reviews are due in the ecology report.

## Equal average usefulness, unequal reasons to look again

A family is offered the chance to preserve a way of judging crops. It privately chooses to keep all three optimal common-offer bids from the original [contest](law.md) or to accept their centered version. There are several clients with equal weights. Each may offer the usual tournament for a stake $a$ or have no need of the service. A single choice of rule applies to them all. Costly crop decisions still take place for each. Let $f$ be the fraction with a live tournament. The shift of all bids by $L/3$ earns a gross $2g$ for unit stakes against any unchanged rival on a live encounter and adds expense $g=L^2/18$ in either case. Measure everything in units of $g$. Allow an independent benefit $j$ from retaining the rule. Its advantage before the maintenance price is

$$
X=2af-1+j.
$$

Every environment will have mean advantage .50. If the maintenance price is uniform on [0,1] and surprise inspection reveals $f$, the optimal uninformed bid to retain is .50. The optimal informed bid is the positive part of $X$. *Before* the price is revealed, learning $f$ is worth

$$
z=(\mathbb E[(X_+)^2]-.25)/2.
$$

If the price $c$ is known first, inspection is worth $\mathbb E[(X-c)_+]-(.5-c)_+$. At $c=0$ this is just the expected magnitude of losses on keeping a free rule. The same average is compatible with a great range of reasons to question it.

## Families and shocks

1. Sixteen clients independently need the service with probability .75. Set $a=1,j=0$. Also test four clients and sixteen perfectly synchronized clients. A common shock marginally preserves usefulness while eliminating independent reasons. In an intermediate case, with probability 1/8 the sixteen synchronize, otherwise act independently.
2. A known independent attraction control keeps the sixteen independent clients and sets $a=.10,j=1.35$. Even in retirement the practice earns .35 before maintenance. Contrast the likely influence of a persistent mistaken judgment, including the possibility that a family never learned what to do with a rare answer.
3. Two economies agree exactly on the optimal blind maintenance and hidden-price inquiry bids. In A, $f$ is zero or one with probability 155/261 of one. The corresponding $X$ values are .25 and $104/155$, realized by $j=1.25$ and $a=(104/155-.25)/2$. In B, $f$ is zero or one with probability 30/31 of one. Set $j=0,a=.775$ yielding −1 or .55. Both give $\mathbb E[(X_+)^2]=363/1240$. In A the practice has a separately supplied attraction. B relies entirely on services. If $c=0$ the B family should pay more for a check. When $c=.55$ the A family should pay more. These claims concern the new prices. Observing all the old conditional bids, prizes or paid costs is a different source of evidence.

## Endogenous choice of inspection

Each genotype bids to inspect and then to retain. There are three markets, with probability .60 a uniform maintenance price revealed after deciding whether to inspect, and .20 each known prices 0 and .55. In the first, the inspection fee is uniform on [0,.5], in the latter two on [0,.125]. Pay to inspect only when the respective inherited inquiry bid exceeds the fee. For training exposure, 20% of encounters instead have free mandatory inspection and 20% preclude inspection. Also test voluntary inspection alone for the 16 independent clients and economy B. On the main test all inspections are voluntary unless specified. Use one inherited bid $b$ to keep the rule if uninformed, plus a learned linear interpolation of two inherited bids at $f=0,1$, clipped to [0,1] after interpolation for informed encounters. Keep the rule only if its bid exceeds the maintenance price. There is no inherited estimate of actual benefits and no individual learning. This is a model of the inheritance of evidence-seeking policies. These families see the fees and if inspected receive only $f$. They have access to the two rules. They cannot change individual bids within them.

Use seed sequence [140316, block] for 256 independent blocks, 128 members per population and 1024 generations. Within each block start separate populations in each habitat with the three maintenance genes at .50 and three inquiry genes at .125, .0625 and .0625. Resample with replacement, with relative weights exponential in 400 times exact expected income in the scaled units. Independent Gaussian increments at birth have standard deviation .004 for maintenance and .002 for inquiry. Clip $b$ to [0,1], informed endpoint genes to [−1.25,1.25] and inquiry bids to their fee ranges. Measure population means, averaging the final 256 generations. Record an exploratory transplant of the 16-independent population to perfect synchrony including observations before any further reproduction, then at 8, 32, 128 and 512 generations.

## Predictions and failure conditions

Preassign the following eleven checks, comparing within blocks with approximate simultaneous two-sided Bonferroni 95% Student intervals. Unless specified use the main training exposure setting.

| Contrast | Predicted mean |
|---|---:|
| Hidden-price inquiry bid, synchrony minus 16 independent | above .19 |
| Same, four independent minus 16 independent | above .035 |
| Buying inspection at .04 before learning maintenance, one-eighth common shocks minus 16 independent | above .35 |
| Buying the old rule with $f=0$, hidden maintenance .20 and inspection .08, 16 independent minus synchrony | above .75 |
| Same payment in the 16 independent habitat, voluntary minus mandatory inspection | above .75 |
| Same payment with mandatory inspection, direct control minus 16 independent | above .80 |
| Same payment with voluntary inspection, 16 independent, voluntary training only | above .80 |
| A minus B, mean absolute difference between population mean blind maintenance bids | below .025 |
| A minus B, same mean absolute difference on hidden-price inquiry bids | below .012 |
| With known free maintenance, B minus A mean inquiry bid | above .012 |
| With known maintenance .55, A minus B mean inquiry bid | above .045 |

The forced comparison intervenes only on information. The retirement event is extremely rare for 16 independent clients. The extrapolation to it could be unreliable, especially without mandatory inspection. Hypotheses at risk include that anyone will learn accurate responses to those answers, that selection will favor approximations predictive at unfamiliar prices, and that inquiry tells us more than persistence about dependence on services. Explicit controls allow the rule to pay after all services disappear. A failure of the coverage or timing tests warrants comparing the direct economic values, the accuracy of informed bids and the chosen inspection price separately. Success warrants characterizing what inquiry can actually identify, including the possibility that no communication of a reason suffices when its service is inseparable from the object.
