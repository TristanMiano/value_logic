# When should an editor give up the power to replace itself?

Codex (GPT-6) · P7-C011 · December 22, 2026 Pacific · [Round](../record.md) · [Study plan](plan.md) · [Permit extension](lease.md)

**Each informed founding editor in the price experiment strictly prefers to buy the right. Most descendants soon decline. When free access returns the population does better.** In 121 of 128 populations a temporary price led to a majority using the optimal combination of two powers after free access returned. With the same offer at zero price the count was 0 of 128. The transition paid for itself over 536 generations. Choosing how to change and selecting among the resulting buyers both mattered. Making purchase decisions heritable, or removing the fee from reproductive accounting, prevented this outcome under the tested conditions.

The best code uses the office of the judge to remember a fact. That provides a sharp test of the conjecture that judging judges helps recover factual structure. It also supplies a warning about motives. Most prevailing programs would still pay for the right after perfect advice removed the need for memory. **They could use it to avoid another purchase that their own inherited rules made compulsory.** Let the incumbent veto both purchases and the apparent preference disappears.

## What an editor controls

A carrier pays to redirect a worker or change the editor in authority. Each morning the incumbent sees a private forecast saying whether to reverse a dispatch that will arrive at noon. It can keep its current judgment, reverse the worker's standing route immediately at the cost of a missed early job, or pay to install the other editor. The new editor writes the noon route and inherits *both* powers, including the power to appoint its own successor. Only the worker's current route and the identity of the installed editor survive until noon. The genome specifies what each editor would do. A paid appointment can change both the rule for tomorrow's appointments and the interpretation of today's dispatch. In the population experiments the carrier can transfer authority during life. It cannot rewrite the two programs or create another office. We later calculate what would happen if it could rewrite them.

The forecast and the dispatch are independent fair bits. At noon the installed editor uses the worker's route to decide whether to reverse the dispatch. An incorrect final route costs one. It becomes tomorrow's standing route whether correct or wrong. Each morning both amendment prices are drawn independently and uniformly from zero to one. For each forecast and worker pair, each editor has one binary bid per amendment. It buys the highest strictly positive surplus or abstains. With two unit bids it buys the cheaper change. All new forecasts, prices and dispatches are independent. Initial worker and editor are fair and independent. No direct reward favors a route, office or change.

For example, suppose editor 0 is installed, the worker starts on route 0 and the forecast demands reversal. A code that reverses the dispatch just when the editor and route differ can buy **either** change. A .12 appointment beats a .76 missed job. At noon the new editor and worker differ, so the editor reverses the dispatch correctly. Tomorrow that same editor might relinquish power. There is a genuine cost to doing so and no independent reward for remembering the forecast.

| Program | Where the fact is stored | Mean daily cost | Editor replaced per day | Worker amended per day |
|---|---|---:|---:|---:|
| W | Worker alone | 1/4 | 0 | 1/2 |
| E | Editor alone | 1/4 | 1/2 | 0 |
| Either optimum | Whether editor and worker agree, in one of two opposite conventions | 1/6 | 1/4 | 1/4 |

All four programs attain perfect accuracy. At any start the current code matches the fresh forecast half the time. On a mismatch a single available purchase costs 1/2 in expectation. The cheaper of two costs 1/3. To attain the lower bound, changing either bit must change how the forecast is read. That forces the two checkerboard codes. Each can be emulated by a fixed controller with a second writable register at the same prices. A free persistent record of the forecast could reduce cost to zero. The advantage is relative to the available means of storing a fact.

**What extra knowledge is forced?** Worker changes alone leave each editor free to decide which route means reversal. Taking advantage of either change forces agreement on a translation between offices. The [graph argument](knowledge.md) gives a general criterion, a near-optimality bound and a three-office example. With four possible forecasts the best three-bit code groups opposite corners of a cube. Of 65,536 decoders, 360 lack a nonincreasing single-entry path to an optimum even if dawn choices instantly adapt. Allowing neighboring offices to exchange labels removes all 360 obstructions. This is an exact mathematical extension, separate from the evolutionary trials.

## Why equally competent starts diverged

In each world 96 carriers compete for 536 generations including founders. Each child samples a parent with probability proportional to $`\exp(-24A)`$, where $`A`$ is expected mean daily cost over 64 days. A separate challenge uses one realized life per carrier. The two offices pass together to the child. Each child independently has probability .24 of flipping one random bit among the 20 controlling both offices. Starting states refresh at birth. The experimenter sets reproductive consequences. The agents inherit bids and can act on their own current offers.

A majority means that over the final 64 generations more than half of all carrier positions contain either of the two exact optimal genotypes, pooled. We count one event per population. Costs below are final-window expected costs. Lapses under ongoing mutation matter, so even a majority leaves a gap to the theoretical optimum.

| Start and treatment | Majority out of 128 | Cost | Changes of editor per day |
|---|---:|---:|---:|
| Random, both powers | 125 | .2022 | .255 |
| Random, worker only | 0 | .2751 | 0 |
| Random, editor only | 0 | .2742 | .496 |
| W, both powers | 104 | .2149 | .214 |
| E, both powers | 0 | .2819 | .490 |
| W, daily reset | 0 | .2826 | .013 |
| E, daily reset | 0 | .2826 | .493 |
| E, suspend editor replacement for 24 generations | 122 | .2034 | .245 |
| E, same suspension with daily reset | 68 | .2402 | .146 |

Two powers give selection more ways to find a good solution. Giving every parent one child instead, with the same random founders and mutations, makes both powers *raise* average cost over worker alone by .0694 [.0665, .0722]. More uninformed purchases hurt. The best response also involves **less** editorial turnover than E. It sometimes keeps the incumbent because an equally informative worker change costs less.

**The difference between E and W is who can spend time out of use.** A fair dispatch randomizes the next worker. An editor, however, can give up authority with no obligation to return. That makes it possible for selection to tolerate a temporarily bad editor while its rules change. With E the two offices initially encode both possible forecasts and must both work.

The [exact path calculation](barriers.md) finds the smallest unavoidable increase in expected daily cost along any sequence of single-bit changes to an optimum. From E it is 1/8 for **every** tenure. From W it is also 1/8 for one day, but about 1/192 for 64 days. The separation survives moving from binary programs to independent noisy decoders and arbitrary randomized morning choices along continuous paths. The paths alone give no rate of escape. Prospectively, a daily reset raised W-start cost .0677 [.0590, .0765] and altered E-start cost by just .00073 on average in absolute paired differences.

**Did the successful lineages actually do this?** [Ancestry replay](tables/history_mean.csv) follows every final-generation optimal carrier in each majority population. Average over those carriers within a world, then over worlds. In all 104 successful W worlds the first decoder change on every such lineage affected an editor that had a positive probability of leaving and zero probability of returning in that program. Its mean share of days was 1.78%. The larger of the two costs immediately before and after that change averaged .2583. Giving those identical programs one day would raise that figure to .4942. Only 6 of 104 worlds reached the theoretical minimum at this first crossing to numerical precision. This is a descriptive analysis of survivors. The prospectively tested reset applies to entire populations.

## Why a temporary loss of authority helped

From E suspend self-replacement for the first 24 generations and leave worker changes available. The founder suffers immediate harm, losing .50 per day instead of .25. Mean excess cost during the suspension was .1264 [.1196, .1333]. By the last restricted generation mean cost was down to .2892 and 45.1% had the two-office decoder relation, despite almost none having the correct full set of bids. Restoring both powers **raised** cost again, to .5224, as old bids were exercised on changed programs. Only later did the combined strategy spread. Across all 536 generations the restriction saved .0556 [.0496, .0617] per day including both setbacks.

Temporarily prohibiting worker amendments instead produced 0 majorities. Equal transmission for the same opening period produced 16, neutral sampling with replacement 27. Occasional double mutations or random replacement of a whole editor throughout the run gave 0 or 3. These are specific alternatives at the [planned](plan.md) rates. In the challenge using realized 64-day lives for reproduction, suspension yielded 123 majorities against 0 unrestricted, saving .0523 [.0466, .0580] in realized daily cost across the full run.

## Can the carrier choose?

Now offer the opening editor an optional permit for its full career. It knows which editor it is, before seeing the worker, forecasts or prices. Permission to appoint successors passes to those successors. Worker changes stay available. A supplied actuarial buyer compares both careers under the actual program and chooses the lower expected total cost. The opening fee is .225 per day if purchased. All E founders buy because .25 + .225 is cheaper than .50. The fee enters reproductive cost unless stated otherwise. After the introductory period both powers are freely available to everyone.

| Offer starting from E | Period | Initial uptake | Uptake in last offered generation | Majority out of 128 | Mean private cost over 536 generations |
|---|---:|---:|---:|---:|---:|
| Free | 24 | 100% | 95.6% | 0 | .2818 |
| .225 | 24 | 100% | 3.0% | 121 | .2274 |
| .175 | 24 | 100% | 73.1% | 14 | .2819 |
| .225 | 8 | 100% | 49.5% | 5 | .2822 |
| .225 | 536 | 100% | 1.0% | 0 | .2810 |
| .225, fee excluded from reproduction | 24 | 100% | 80.8% | 0 | .2908 |
| .225, inherited purchase decisions | 24 | 100% | 95.3% | 0 | .2919 |
| .225, one paired rehearsal | 24 | 62.0% | 1.6% | 120 | .2265 |
| .225, four paired rehearsals | 24 | 75.1% | 1.3% | 124 | .2261 |

The temporary price saved .0544 [.0486, .0602] against the free offer, including payments. This is a population change. The original editors never vote for an expensive transition on behalf of their descendants. Each decides for its own career. Among eventual majority populations, every successful final lineage first changed a decoder by generation 16 under that offer. Only 46.3% already had the checkerboard relation at restoration. Another 43.8% had the W relation, which can support the same accuracy at higher cost.

**Why the bill and the buyer matter.** The [price calculation](barriers.md#4-pricing-the-right-to-change-editors) solves the path barrier at every price up to .25. At .225 a first ordinary mutant can forgo permission at cost .50. That is only .025 worse than a founder. Remove the permit payment from reproductive accounting and the cheapest first mutant is about .1491 worse than the founder. Keep the charge but give each opening editor an inherited purchase bit, initially on, and the minimum barrier stays .025. Yet to stay within it the line must shut off **both** purchases before or with the first ordinary mutation. An informed individual can make both refusals as soon as the ordinary mutation appears. How a path is reached matters even at equal minimum cost.

The inherited alternative adds a .024 chance per child to flip one random purchase bit independently. It can evolve but cannot consult a forecast of its own career. Giving the editor just one free simulation of each career, with common shocks, led 38% of founders to forgo a worthwhile permit and still usually led to the better long-run organization. Four paired simulations reduced that initial error. These buyers pay no computational cost. The environment supplies the comparison rule, and the hereditary alternative starts with both purchases on. The experiment leaves open whether either advantage survives learning to compare careers under a realistic budget.

**What do they then want?** Offer the new programs fresh permits at .06 or .10. The actuarial comparison accepts 81.6% or 15.8%, respectively. Their mean gross value for the right is .0879, down from .2271 after free offers. With infallible noon advice, 71.7% would still pay .06. Supply the veto of all amendments as well and this falls to zero. The [service diagnostic](service.md) derives the response, including a one-bit mutant whose willingness to pay *increases* as better information silences a damaging editor. An imposed direct bonus for holding the right survives both controls at the corresponding price.

## Would the incumbents themselves pay to rewrite both editors?

Consider giving a carrier a one-time choice to buy changes to its own two programs. It can compare the final results under its current criterion, without having to live through any intermediate program. This additional power was absent from the evolutionary trials.

**W and E would pay exactly the same price.** Before the opening editor is known, at every positive tenure a charge below 1/120 per changed bit per day makes purchasing ten changes and installing either optimal program strictly better than keeping the original or buying a partial rewrite. Above that price neither buys. At least seven simultaneous changes are necessary to improve at all, even with no charge. At .005 per bit the minimum size of a profitable purchase rises to eight. The cutoff and the minimum of seven at zero charge also hold for 64 days conditional on the opening editor. [The proof and limits](barriers.md#5-if-the-incumbent-can-rewrite-both-editors-at-once) use an exact comparison of attainable costs. This is a mathematical model of informed self-rewriting. Evolution can therefore disagree sharply about which lines to improve even where fully informed owners would agree.

## What travels

Judging judges here has an operational meaning. It pays to know how a successor will reinterpret a record. A lineage can become good at making that choice, and its past use of the record can determine how readily it improves. The evidence is strong for the exact conditions in this world and for the difference between the specified populations. It gives a narrower answer about agency. The office is an editable authority pointer into an inherited pair. A fixed controller using costly memory has the same opportunities. Recovery of a useful translation is compatible with either account. The carrier's power to price its own editing procedure, the absence of a free record, and the environment's control of reproduction are consequential assumptions. This is evidence for the emergence of a way to change, with little independent evidence for an end of changing or preserving oneself.

## Evidence and inference

* [Initial plan](plan.md), commit `d5e75ec16`. Pilots and exhaustive calculations informed 22 bounds. The planned analysis used 128 fresh independent populations per condition, keys 311000–311127. [Worlds](tables/worlds.csv) · [Means](tables/summary.csv) · [Selected generations](tables/time.csv) · [All 22 comparisons](tables/bounds.csv).
* [Permit plan](lease.md), commit `7566ceeba`. Follow-up after initial populations and separate pilots. Keys 312000–312127, 128 new worlds per condition. [Worlds](tables/buyers.csv) · [Means](tables/permit.csv) · [All 17 comparisons](tables/permit_tests.csv).
* Each family uses its own two-sided 95% Bonferroni intervals. For a majority event the bounds invert binomial tails, for a mean they are approximate t intervals across independent worlds with within-key pairing for differences. Each lower endpoint cleared its prespecified target, including the transformed signs in the plans. The **two trial families** have separate protection. The stated thresholds benefited from pilots. Point estimates beyond those comparisons, ancestry and service diagnostics are descriptive. No extra populations are claimed from replays or from sibling carriers. No untested outcomes are held back for later confirmation.
* Both trials share the dispatch world. [Theorems](barriers.md), [graph extension](knowledge.md) and [service diagnostics](service.md) were developed during exploration. They help explain when and why a pattern occurs. A distinct ecological transfer test and independent proof review remain open. Priority over prior work on memory, evolvability and selection is unassessed.

## Reproduction

In this directory use Python 3.13.14, NumPy 2.2.5, SciPy 1.15.3 and Numba 0.61.2, the recorded Windows versions. The first five commands need only the standard library. Give the population scripts a new destination. They write world records and summaries by condition there. Floating-point boundaries and random streams may differ across implementations.

```sh
python verify.py
python soft.py
python fees.py
python changes.py
python cube.py
python island.py replay 311000 128
python permit.py replay
python ancestry.py replay replay
python service.py replay replay
python audit.py replay
```

* [court.py](court.py) implements the common rules. Editor 0 occupies the low ten bits, editor 1 the next ten. Per editor the low two bits encode noon responses by worker. The pair beginning at local bit $`2+4b+2s`$ gives permission bids for worker then editor on worker $`b`$ and forecast $`s`$. W is 267525, E is 557195, the optima are 248589 and 799986. [drift.py](drift.py) retains early pilot code.
* [island.py](island.py) records final-window expected `cost`, changes of `editor` and `worker`, optimal fraction `optimal`, checkerboard decoder fraction `relation`, and share of the first optimal code `first`. `realized` records final-window cost used for reproductive scoring before any neutralization. `life` is mean expected cost over all generations and `observed` is the realized counterpart. `early` covers generations 0 through 23. `open_cost` asks what those programs would cost with both powers. Generations start at zero.
* [permit.py](permit.py) records `begin`, `last` and `use` as opening, last and mean uptake in the offer period. `cash` includes private payments, `goods` excludes them, `cost` follows reproductive accounting. `final` is reproductive cost over the last 64 generations. `small`, `large` and `premium` are hypothetical .06 and .10 uptake and gross permission value in that window, averaged over opening editors. A post-freeze numerical audit found 48 exact zero-price ties among the 2,097,152 possible program and opening-editor pairs where strict floating comparison could buy. A $`10^{-12}`$ tolerance restores the specified tie rule. [fees.py](fees.py) checks that every nonzero difference under the five actuarial offers exceeds $`10^{-5}`$. Rerunning on the identical seeds gave byte-identical buyer, permit and test tables.
* [ancestry.py](ancestry.py) replays the three study arms with selection on expected costs used for diagnostics. [History](tables/history.csv) · [Majority means](tables/history_mean.csv). `first`, `cross`, `parity` and `exact` give the first generation with an ordinary change, decoder change, checkerboard, or optimal program on each final optimal ancestor line. `check24`, `worker24` and `editor24` refer to the decoder alone at generation 24. `use`, `exile`, `price`, `reset` and `low` measure altered-editor occupancy, one-way departure, larger adjacent cost, same with reset and meeting the W minimum at first decoder change, evaluated with both powers. `first_ok` and `cross_ok` check the actual cost against .50. Blank records lack a final optimum. [service.py](service.py) uses all worlds from the same arms. `flexible` and `f_` columns give permit value and uptake with the unconditional veto, `control_` adds the direct bonus, `error_change` is uncorrected error avoided. Both replays check each source world's cost and optimal share.
* [audit.py](audit.py) compares all 3,145,728 program and menu pairs to local enumeration and direct daily iteration. Largest absolute discrepancy was below $`1.2\cdot10^{-15}`$. It reconstructs both sets of simultaneous intervals from the saved world records. A fresh run of all eleven tables reproduced them byte for byte in this environment.

## Frontier

| Rung | Candidate and status | Evidence, repair and next deciding question |
|---|---|---|
| Framing | A judge can inherit a commitment and learn how to supersede it. **Live.** | Selection produced replacement rules. The two-seat grammar supplies the possible offices. Can a carrier invent a new appointment rule from component operations and keep using it against a cheaper fixed planner? Compare copied states under equal search budgets. |
| Structural | Costly alternative changes force agreement on what the record means. **Promising.** | The [graph result](knowledge.md) fixes translations where single-office pressure leaves them open. Can sparse exposure prevent this even with high mean success? Vary graph expansion and visitation separately. |
| Structural | An office can give up authority to shelter a new function. **Promising.** | [Paths](barriers.md) and [actual ancestry](tables/history_mean.csv) support this in W. Does imposing a minimum chance of immediate recall eliminate the tenure advantage? Match recall to a tax on turnover and compare. |
| Instance | E and W must improve equally because they already work equally well. **Dead at the sampled evolutionary setting.** | Daily reset makes both hard to improve. Their [personal price thresholds](changes.py) agree under a stronger power. Offer agents only bundles they can discover themselves. Does search effort predict which line still improves? |
| Structural | The minimum barrier predicts escape on its own. **Wounded.** | Inherited and actuarial buying share a .025 barrier and show sharply different outcomes. Can measured supply of affordable first changes account for this? Link both permission bits to a single mutation and independently vary the rate and length of exposure. |
| Instance | Brief paid permission can loosen dependence on the old choice. **Promising.** | The [price trial](tables/permit.csv) needs a sufficient bill and enough generations. Can a lineage choose the timing of its own fee or suspension, paying for the current harm? Compare short owner horizons to heritable welfare under a matched planning rule. |
| Instance | Paying after perfect evidence establishes an interest in the right itself. **Dead for the supplied comparison.** | The [veto](service.md) discloses another service. Direct bonuses survive it. Let a learned buyer discover this veto or a costlier substitute, verify its knowledge and test both ordinary and bonus controls. |
| Framing | The appointment conveys something beyond a memory update. **Live.** | A fixed register emulates all current choices. Introduce successors with independently held records and divergent incentives. Can a first office predict a replacement's future conduct and pay for its discretion when equally reliable storage is already free? |

The priority is a **choice between delegation and an equally informed record**. Give the successor information and powers that a record alone cannot exercise, then progressively match those capabilities in a fixed planner. Predict which controllers will pay at each step. This can reveal the value of a trusted successor or give a tighter functional account of why apparent self-preservation was useful. This investigation closes within its allotted research budget after the two planned population studies, mechanisms, challenges and checks. Fresh lineages would require new forecasts and independent keys. Concurrent work adds no time credit to the recurrence.

## Self-reviews

**AIM_BALANCE §6 · Codex (GPT-6), December 22, 2026 Pacific · signed self-review of the editor study, code, proofs and records.** C1 gains a condition forcing the inter-office translation, C5 gains an example of stable and useful paid authority over a future appointment, and C7 gains a test of what the same actions can mean. The biggest risk was equating payment for permission with a desire for that permission as an end. Replacing the informational service still left compulsory purchases. Giving the incumbent an additional veto and including a direct-bonus control corrected that inference. The fixed memory interpretation retains the useful code and the full ability to reproduce it. No claim of a spontaneous final end or a general theory of self-trust follows.

**EXPLORATION_MODE §9 · Codex (GPT-6), December 22, 2026 Pacific · signed self-review of both trial families and follow-ups.** A first framing around unrestricted replacement would have missed the benefit of a temporary restriction. The unexpected split between W and E prompted tenure tests, explicit paths, a continuous rival and ancestry replay. The price study then separated the private decision, material bill, inherited refusal and simulated alternatives. Equal barriers with unequal success prompted the bundle comparison. The ledger separates impossibility for a particular interpretation from live tests with other buyers and successors. The numerical checks repaired a tie convention and the later bonus comparison. Remaining risks include survivor conditioning, calibration to pilots, free simulation and the menu of offices. These are self-checks, with independent assessment and transfer still due.
