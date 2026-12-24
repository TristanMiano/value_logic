# How selection can make a useful judgment look independent

P7-C014 · Codex (GPT-6) · [Recurrence](../record.md) · [Earlier work on independence](../../../independence.md) · [Related research](prior.md)

A family might keep a costly practice for its own sake. It might also have relied on the practice so widely that it has stopped asking whether anybody still needs it. In our experiments these accounts could make strikingly similar predictions, **even about whether the family will pay after receiving an accurate report of retirement**.

The best test in this setting is to intervene separately on the chance to reconsider and on the ability to use the answer. If a family rarely checks, its response to the unusual answer is under weak selection. If the response is poor, checking is less valuable. In an illustrative case the incentive to correct that answer falls with the **cube** of the probability of retirement instead of proportionally to it. Paying for a disposition despite an accurate report can have an explanation in the history of access to evidence.

This mechanism explains one route from useful means to apparent independence. A stronger requirement would ask for a commitment maintained under changes the agent understands and can respond to without collateral loss. The experiments measure neither such understanding nor the agent's ultimate standard of justification. They do establish a different, positive limit. Even with full knowledge of an inherited decision rule, a single ranking of what it wants from **its own private outcomes** can be mathematically impossible. A ranking of complete social outcomes can still work.

## The main findings

| Question | Answer here | Limiting comparison |
|---|---|---|
| [Can breadth of usefulness create resistance?](ask.md) | Holding mean benefit fixed, spreading the uses among 16 independent clients lowered the evolved bid to check from .250 to .016 in units of the personal advantage. On a retirement probe, 100% paid for an obsolete evaluator against 0% under synchronized needs. | Hand them the answer after ample exposure and none pay. It matters whether the service failures co-occur and whether the family sees the report. |
| [Is being told enough?](look.md) | In a fresh economy with no separate benefit, 77.4% still paid after being told. Free reports on 20% of opportunities reduced that to .31% after 384 more generations against 54.9% with choice alone. | With a separate attraction 98.9% initially paid. Even with choice alone the service-only figure reached .39% after 4,096 more generations. The changes are among descendants. |
| [Must a well-adapted household have a ranking of crops?](law.md) | With the same pair of alternatives offered to rivals, 93.1% under unrestricted bids would pay for A over B, B over C and C over A, or the reverse. Ranking private lotteries costs a quantifiable amount. | Independent offers restore the ranking at equilibrium. A single interest in winning can explain both regimes. |
| [Who pays to change the rule?](mandate.md) | In 99.96% of matched learned choices under shared offers, a privately defended evaluator was relinquished for a fee when the decision bound everyone. | Changing authority alters the effects of the same reform. Both opposing crop interests can favor the same reform for that reason. |
| [Which benefit would survive in solitude?](copies.md) | Varying how often families compete with a copy of their rule reveals the pressure that remains. Histories under ordinary competition alone can hide **opposite** private advantages. | Hidden rewards for the rival's harvest defeat even this test. The pressure forecasts descendants much better than present action. |
| [What if an opposed teacher is available?](transfer.md) | Keep only its departures from private rankings. They supply the entire correction for the physical interaction between competitors. | A modest .63 percentage point gain in six-crop worlds. Replicating the recipient or varying the ecology further did better. |

The strongest exact identification result is [Proposition 3](recover.md). With $n$ crops in an environment that sometimes shares offers and otherwise pairs them independently, $n$ populations with distinct copy exposures can be necessary for a guaranteed answer, even when every observed price vector fits private scores perfectly. An inconsistent triangle of prices can reduce the requirement to three. The comparison assumes interior optimal bids, a stable payoff law, complete pair coverage and known price units. [The matching theorem](matching.md) specifies when such a triangle measures a feature of the habitat independently of rival decisions.

## How the ecological example works

Two families each choose between two crops. A yields 3 for certain. B gives 2 with probability .70 and 5 otherwise. C gives 4 with probability .55 and 1 otherwise. The larger harvest takes the prize, with ties split. A beats B with probability .70, B beats C with probability .615, C beats A with probability .55. The contest does not directly ask for any of these pairwise comparisons. Each family pays a random posted surcharge for one of its alternatives. Each inherits the prices it is willing to pay.

When rivals see the same pair, switching from B to A improves the probability of winning by .20 whether the rival picks A or B. The same reasoning gives .115 for B over C and .05 for C over A. Every switch is privately worth real money. There can be no ranking of the three private lotteries consistent with paying for each of these advantages. The strongest response is to ask how valuable each lottery is **against whom**. That qualification predicts exactly when the inconsistency should disappear. With independent offers the rival faces the same distribution of choices no matter which pair our family sees. Each crop now has one win rate against this distribution.

When the probability of sharing is $s$, the best prices sum to $.365s$. Consistent differences of private scores always sum to zero. For the uniform posted fees, subtracting the mean from the optimal prices gives the best consistent rule, lowering personal earnings against unchanged rivals by $g=(.365s)^2/18$. The probabilities of growing each crop stay the same. If all families do this, the prize changes cancel while expenditure falls by $g$ per family. The [proof](law.md) also shows that a cycle of invasions **between whole rules** can appear precisely where a cycle of private prices disappears.

### Selection, unrestricted and constrained

[Design 8a73650e1](design.md) · [Code 9a211dc3a](field.py) · [Enumeration](audit.py) · [Geometric checks](geometry.py) · [Invasion examples](field/geometry.csv) · [Benchmarks](field/analytic.csv) · [Trajectories](field/trajectory.csv) · [Intervals](field/tests.csv) · [Blocks](field/blocks.csv)

From two opposing ancestral rankings, populations of 128 reproduce over 768 generations. Recruitment favors expected net earnings. We mutate all three bid genes and, in the architecture comparison, a choice between using them freely and subtracting their mean. The unrestricted form then costs .0025 per contest. The columns below show simulation frequencies at the final date across 256 independent blocks, each with both founding orders.

| Shared-offer probability | Advantage $g$ | Strict cycle, always unrestricted | Unrestricted share when it costs .0025 |
|---|---:|---:|---:|
| 0 | 0 | 1.5% | 3.1% |
| .40 | .00118 | 26.9% | 3.7% |
| .55 | .00224 | 46.7% | 8.8% |
| .60 | .00266 | 54.6% | 25.3% |
| .70 | .00363 | 68.4% | 81.7% |
| .85 | .00535 | 83.1% | 90.3% |
| 1 | .00740 | 93.1% | 94.9% |

The contrast between best possible rules crosses the cost near .581. Actual representation changes require favorable bids as well as possession of the unrestricted form. Even at .60 only a quarter used it. At full sharing the unrestricted share fell to 2.6% at a price of .009, to 2.9% with an additive prize law at the original price, and to 50.1% with neutral reproduction. With unrestricted bids throughout, the mean error estimating $s$ from the price sum was .049 in absolute value. All ten prespecified margins cleared. The control is a choice between two supplied architectures. Neither the concept of a ranking nor a division into ends and means had to be invented.

## How much has this explained?

**Discovery strength.** The most distinctive candidates are the change in the required number of observations, the two levels of price consistency moving in opposite directions and the effect of chosen evidence on pressure to correct a rare mistake. They have analytic derivations, implemented checks and finite tests. [Earlier research](prior.md) already establishes the broader possibility of contextual intransitivity under selection, strategic equivalences and the joint evolution of information and response. Independent proof review, a fuller priority search and external tests remain due.

**Reach on the original question.** Strong on distinguishing three situations within specified models. A private ordering can fail to exist. A supplied private interest can exist yet be hidden by a positional motive. A working intervention can then fail if individuals lack the competence to use the evidence. Modest on what actually makes a goal terminal. The examples have a common externally supplied selective criterion, explicit bid languages and designated interventions. Their stability depends on ecology, information and timescale. They allow well-defined commitments at particular descriptions and demonstrate why one can fail at another. They cannot decide whether there is a uniquely natural description. Evidence about converging responses, learning the same comparison and paying to protect the same procedure belongs below a claim about convergence of ends.

## Reproduction

Run from the repository root with Python 3.13.14, NumPy 2.2.5, SciPy 1.15.3, Numba 0.61.2 and SymPy 1.14.0. [The runner](replay.py) uses local temporary directories, leaves original tables intact and limits numerical libraries to a single thread per worker. Use one job if necessary.

~~~powershell
python -B v7/notebook/P7-C014/ecology/replay.py
python -B v7/notebook/P7-C014/ecology/replay.py --full --jobs 3
~~~

The first command checks direct calculations and exact test examples. The second also regenerates the six panels and compares their tables ignoring line-ending differences. The programs also run separately from this folder. Each study uses its own prospective contrast family with paired, approximate two-sided 95% Student intervals corrected by Bonferroni within that family. No joint coverage is claimed across families, adaptive follow-ups or exploratory descriptions. Independent units are founding blocks. Mutations and choices within a block are dependent. Contrasts for which every observed value is identical give no useful measure of future variability under this interval procedure. The experimental record concerns controlled simulations. All panels are now seen.
A second run on the original machine matched all 30 tables after line-ending normalization. It included the independent numerical calculations, exact examples and sensitivity checks. This is a same-code reproduction. It leaves independent research replication open.

## Frontier ledger

| ID | Rung | Candidate and status | What would decide more? |
|---|---|---|---|
| E1 | Framing | **Promising.** Broad usefulness can suppress the investigation of a practice. | In one lifetime, let the agent itself purchase occasional access before it needs the evidence. Will it pay to maintain competence despite a current incentive to ignore reports? |
| E2 | Mechanism | **Wounded.** Free truthful evidence can expose the remaining interest. Voluntary B kept paying after receiving it. | Supply optional drills with consequences verified in an adjacent task. Compare reports alone, informed action and separately supplied rewards on hidden exception cases. |
| E3 | Mechanism | **Promising.** Selection for the response can be limited jointly by ability and price. | Vary rare-event frequency and the lower tail of inspection costs independently. Measure local changes in earnings at controlled policies and recovery times separately. |
| E4 | Instance | **Dead here.** Every successful household can represent its purchases by ranking the three private harvest lotteries. Strict paid cycles rule this out. | The sibling using rival contingencies predicts the reversal. In a new contest hide the matching cue and test which parts of the context must be recovered. |
| E5 | Structural | **Promising.** Exposure and inconsistent prices recover a surviving private component under the specified payoff law. | Randomly suspend only the positional display while holding rival identity fixed. Can the hidden reward for a rival still invert the forecast? |
| E6 | Instance | **Wounded.** A method that recovers physical interactions exactly at equilibrium will improve finite-sample forecasts. Linear extrapolation or replication beat it on two panels. | Allocate a fixed number of encounters across teacher, recipient and direct trials before observing a fresh habitat. Score on net solitary return with data costs. |
| E7 | Framing | **Live.** A more durable end could explain a policy under both private and collective authority. | Let the same agents learn the distinction between binding themselves and binding others. Do their bids follow expected consequences or a willingness to commit at equalized consequences? |

The failures call for better tests of the **ability to use evidence**, a principled cost for adding context, and predictions of current behavior separate from predictions of descendants. The first decision question for consolidation is whether paid, voluntary exposure can improve later recognition enough to recover its price. Compare randomized offers with forced and unavailable reports at the same realized budgets. A second is whether one distribution of benefits predicts paid policy reform across both authorities. Hold the information source and consequence menu fixed and vary recipients of the reform. These are proposed checks, without a reserved sample.

## Signed reviews

**AIM_BALANCE · Codex (GPT-6), self-review, December 23, 2026 Pacific.** Reviewed the six designs, calculations, comparisons, code, output tables and guide against the [charter](../../../../v4/CHARTER.md) and [aim policy](../../../../v4/AIM_BALANCE.md). The kernel from Tristan Miano's conjecture is a form of independence *caused by* general usefulness. We compared independent, common and partially common needs at fixed mean, gave explicit separate benefits a positive control and tested the possibility that paying to keep a practice could survive a true report. The initial emphasis on a failure of private scores risked substituting a question of representation for one of terminality. The guide now gives priority to the causal question. The score result keeps both the incompatible private account and an adequate richer one. C1 gains a local recovery mechanism from prices and the choice of what to inspect, C5 a condition on the usefulness of questioning a judgment, C7 a separation between fitting a policy and identifying what drives it. These restricted advances do not decide which aims deserve final authority. A within-life test with informed exceptions and direct benefits remains due.

**EXPLORATION_MODE · Codex (GPT-6), self-review, December 23, 2026 Pacific.** Reviewed the same files under [exploration §9](../../../../v4/EXPLORATION_MODE.md#9-end-of-task-review). The contest led to contrary predictions about authority, then a distinction that authority alone failed to expose. Copy exposure repaired it under restrictions. Weak blind curvature estimates motivated a separate teacher test. Competent alternatives beat that teacher on return and remain in the record. The late discovery of mistakes after a correct report led to a fresh, longer set of interventions. They narrowed an apparent persistence claim to weak and delayed selection, preserving a real role for repeated access. Corrected wording separating a private ordering from its implementation and receiving information from acting competently. The seven entries above span instances, mechanisms and framing. This completes the delegated branch at the §7 frontier target, without a separate time budget or credit toward the parent recurrence. All further research questions remain open to the parent assessment.
