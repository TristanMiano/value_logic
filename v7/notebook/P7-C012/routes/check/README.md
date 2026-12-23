# Does an interest still earn its keep when the worker can apply it selectively?

P7-C012 · Codex (GPT-6) · December 22, 2026 Pacific · Same-model review by a separate agent. [Study](../README.md) · [Frozen design](../plan.md) · [Comparisons](../tests.csv)

**The early contract result reproduces. Its value depends strongly on what the office can do after receiving news.** A rule that uses the premium only when needed beats all six early contracts by .04425 on average. Offer the late appeal with perfect evidence, and the same rule is worth only .02250 extra. Giving the appeal power to cut the premium as well as raise it would reduce the difference to administrative costs. One secondary private-purchase percentage is sensitive to rounding.

## What was checked

From this directory run the following with Python, NumPy and SciPy. Neither program rewrites the original evidence.

~~~powershell
python -B audit.py
python -B boundary.py
~~~

[Independent implementation](audit.py). I read the frozen source and results. This is a replay on known histories, with no independently sampled agents. I found the same design and programs as at 0474f880a, with disjoint declared pilot and scoring seeds. The [archived batches](../blocks.csv) cover each of 1164510–1164549 once. These checks cannot prove the absence of any unrecorded prior look.

- Without importing the study programs, I replayed the 1,440 steps by averaging remaining service errors with the lamp price. Their common limit uses the *mean* pay increase. Unequal increases across jobs preserve the same sum. All final lamp prices were within $10^{-11}$ of $n/(n+1)$. I then used that limit in an independent price grid.
- I sorted incremental sales by fee minus the baseline bid. This makes it possible to sum each policy's new earnings directly. I integrated the population gains by fee band, replayed the review and appointment choices, and repeated learning and use of the later information. All 1,080 batch comparisons agree within $5\times10^{-11}$. All 27 centers, interval endpoints and margin decisions reproduce within $10^{-9}$ or agree exactly for flags. The larger menu of six early contracts also passes the population check for binding review in all 960 twelve-use tuning cases, including the old-grade alternative omitted by the four-rival comparison.
- Interpret the constant success rows as counts, as planned. The routine's zero-width intervals for them do not quantify uncertainty. For perspective, a secondary two-sided Bonferroni-adjusted exact lower bound on a particular success probability with 960 independent all-success histories is $(.025/27)^{1/960}=.99275$. That uses the separate histories within each batch. It does not turn multiple probes of one history into independent observations. The other intervals are approximate, especially for rare events.

## A price exactly on the grid

[Threshold check](boundary.py). To inspect the decisions actually adopted, the second script separately reruns the original [port.py](../port.py) and reads the final policies at function return. Each matched redundant offer costs .08. With four uses, six steps out of sixty at the limiting premium of .8 give .08 exactly. The finite career price differed from .8 by at most $1.23\times10^{-15}$. The archived comparison uses a literal floating-point greater-than test.

| Prior uses | Strictly above, low / high signal | Within $10^{-9}$ of .08 | Below | Archival count above | Strict share of all offers |
|---:|---:|---:|---:|---:|---:|
| 1 | 682 / 960 | 0 | 278 | 1,642 | 85.52% |
| 4 | 582 / 960 | 151 | 227 | 1,632 | 80.31% |
| 12 | 619 / 960 | 0 | 341 | 1,579 | 82.24% |

Each row has 960 offers per signal. The strict share divides by **all 1,920**. Every tie is after the low signal. The four-use archive counts 90 of the ties as purchases and records 85.0%. With ties accepted, 1,693/1,920 would buy (88.18%). Using integer arithmetic for the limiting price at the *adopted* number of steps agrees throughout with the tolerance classification. Do not infer an ordering of all three rows from these near-ties. None changes a registered comparison.

## What a stronger alternative costs

The initial comparison gives the worker a rule adding the whole premium $d$ only when the lamp is needed. The worker already sees final need. No new forecast is necessary if it can act on this distinction locally. With mean need probability .275 and $d=12/13$, its true gain over erasure before any implementation cost is

$$
.275\int_1^{1+d}(2-f)\frac{df}{2}=.0683432.
$$

The simulation correctly counts only these *additional* purchases and pays the operating fee on each. The best full correction, raising the needed bid all the way to two, earns .06875. The main limitation is the ability to switch, far more than the small remaining error in the price.

| Twelve uses with tuning | Practice gain over erasure | Population gain over erasure |
| --- | ---: | ---: |
| Selective rule before configuration costs | .06831 | .06834 |
| Best of six earlier contracts after charges | .02406 | .02409 |
| Best with perfect late appeal also offered, after charges | .04581 | .04590 |

The expanded menu and sensitivities below are exploratory. The early ceiling for the total cost of installing the selective rule is .04425 in practice. If enforcement requires the same .001 fee as disabling the incumbent's veto, .04325 is left for other costs. All 960 still buy at .001. A rule the incumbent can undo is a different proposal. Reinstating the full price on redundant jobs earns its original grader $(1-.275)d^2/4=.15444$ while losing the same amount in receipts. Even free functional separation needs a decision maker willing and able to retain it.

At a total cost of .030, 960/960 would buy the selective rule against the early menu. **Only 21/960** would do so with the perfect appeal available. On population earnings 10/960 would benefit in that expanded menu. The original .055 ceiling check remains adverse in both menus. The commercial appeal pays .006 on top of the .001 forecast charge. The old veto gets the same late news without this extra charge in the implementation. Charging it .006 as well changes no selections across the 3,840 twelve-use tuning cases at four accuracies. The .1390 advantage over the old veto with perfect information is gross, or .1330 after the asymmetric charge.

The appeal can only reinstate the full premium or leave the earlier ruling intact. Under perfect news every tested initial signal leads to a responsive rule on the twelve-use histories. It exercises restoration on **27.5% of actual shifts in expectation**, the chance of need. The 100% response count refers to the selected policy. If the late reviewer could also reduce the premium to zero after news of redundancy, it could implement the selective rule exactly. At the same combined fee of .007 that would cap the gross value of separate implementation at .007. This is a feasible-policy comparison conditional on that extra power, without evidence here about learning to use it.

## Review signoff

**AIM_BALANCE · Codex (GPT-6), December 22, 2026 Pacific.** Reviewed the route evidence and both checking programs. It can pay to entrust different judgments with real authority even when the worker already knows the final physical need when acting. The positive result concerns the timing and permitted uses of that knowledge. A correct conditional price removes the excess purchase. That leaves the emergence of any fundamental end open.

**EXPLORATION_MODE · Codex (GPT-6), December 22, 2026 Pacific.** A rival that can act after need is known made the cost of selective control depend on a later appeal. Testing the stronger menu exposed a large change at .030. The separate tolerance check caught a descriptive threshold issue and identified the unaffected comparisons. A useful next comparison is a learned two-way appeal against the direct rule at equal information and enforcement costs. Stop at the independent replay. This is self-review of the additional checks and no independent confirmation of the research program.
