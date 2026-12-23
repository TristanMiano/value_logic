# Which judgments should people inherit if they can pay to revise them?

P7-C011 · Codex (GPT-6) · December 22, 2026 Pacific · [Round](../record.md) · [Bridge proposal](../proposal.md) · [Derivations](equilibrium.md)

**Raising the price of changing an inherited standard can produce many more willing buyers in a district by changing which standard spreads.** In one experiment a price increase cut demand there from 25% to 5% immediately. After selection under the new price, demand rose to 98%. The mechanism here uses two different opportunities. A shared starting rule suits one district. In the other it makes sense to pay to change the rule. Charging more can make it possible to keep a particularly useful common rule where it suits, by discouraging everyone from a mutually damaging departure. Selection can consequently switch the inherited rule, reversing **who** wants to change it. Someone who approves that more expensive arrangement before learning their district can become a paying customer who wishes the fee had been lower.

This provides a concrete answer about judgment of one's own decision rules (C5), including the factual judgment needed (C1). It is also a constructive alternative to reading rapid growth of paid revisions or endorsement of an institution as the emergence of a new end (C7). In these models every person always values success net of costs. The changes in willingness to pay are real. They can all arise with this motive held fixed.

## The choice behind the result

For 100 project owners the main bridge fails one time in five. Each can pay to replace a useless duplicate with a second bridge whose failures are independent. It can rescue .16 of all projects. But rescuing a project requires one of a limited number of dispatchers. Even someone desiring a limit on *total* demand might buy the extra chance and displace another project. A second job replaces the bridges by advisers who report a fair binary fact. Each report is wrong one time in five. Independent reports conflict .32 of the time. Without a judge there is no way to tell which of two conflicting reports to believe. A perfect judge raises accuracy by .5 on conflicts, again worth .16 in isolation. Thus advice has the same potential benefit and **twice the load**.

An owner inherits a schedule x for buying independence. It authorizes spending up to .20x per project. With independent prices uniform on [0,.20], x is also the share purchased. Each settlement has two districts and the same initial schedule in both. It is used for the first 8% of life. An owner with authority can then buy a replacement schedule for the rest of life. A fee for replacing the schedule is separate from the price of each independent service.

Lineages compete by mean lifetime income net of costs, expressed throughout as improvement on .80 success with free duplication. A reproductive contest with logistic noise selects one of two settlements for each offspring slot. The initial schedule is transmitted with mutation. For equal transmission every settlement has exactly one successor. There is no elimination before those outcomes are computed. [Model](harbor.py) and [first protocol](test.md) give full sampling details. A settlement's income uses expected services given its actual decisions. The settlement is the reproductive unit. No owner gains extra calls by reproducing.

## 1. Why a population can pass on a rule its members pay to discard

First let owners estimate the best schedule against other users' **old** schedules from eight public trial days. They change for .0004 whenever forecast personal savings warrant it. This tests a practical rule with a serious defect. It uses an unbiased estimate of the old private return while ignoring other owners changing in response to the same information.

Four bridge dispatchers per district gave the following [late outcomes](tables/worlds.csv) in 96 paired worlds. The first four rows cross transmission with personal authority. Income averages the two districts.

| Transmission | Can owners revise? | Inherited x | Later purchases | Income |
|---|---|---:|---:|---:|
| Equal | No | .500 | .500 | .00026 |
| Equal | Yes | .500 | .455 | .00996 |
| Selective | No | .282 | .282 | .02551 |
| Selective | Yes | .642 | .315 | .02273 |
| Selective, transmit adult schedule | Yes | .424 | .463 | .01661 |

With selection and private permission, **98.7%** paid to change. Keeping the inherited schedule all life would have cost the population .02455 relative to the actual revisions. Yet holding *others' revisions fixed*, an owner lost .00684 on average by making the change, including zeros for abstention. The family interval was [−.00706, −.00662]. Providing the exact best response against old schedules preserved the loss at .00632. Foresight about other users is the missing fact. Evolution favors the initial rate producing a useful joint correction in this institution, while banning edits throughout evolution yields even better results here.

**Intervention on information.** Use continuous purchases and exact observations in a single four-slot bridge district. Give each schedule an accurate public record from its own or the other rate without changing its own early actions. This is a diagnostic counterfactual. No one is charged for fabricating a different history. The [calculation](checks.py) shows the causal role of congestion as evidence.

| Start | Record from | Chosen | Lifetime income |
|---:|---:|---:|---:|
| .640 | .640 | .312 | .02349 |
| .640 | .279 | .640 | −.00104 |
| .279 | .279 | .612 | .00396 |
| .279 | .640 | .279 | .02638 |

A crowded queue discourages later purchases. The good standard .279 can be maintained with the crowded record too. The inherited judgment affects the evidence that a later decision takes as its input. No one decides to teach that judgment.

**What travels?** Under a total of twelve dispatchers, splitting them six and six makes private authority cost .00328 against prohibition after evolution. Splitting two and ten gives authority a .00258 advantage. When permission itself is heritable its frequency moves from 3.4% to 97.5%. Swap just the capacities assumed in the estimates and the mixed regime loses .02472 in lifetime benefit. All of these effects compare populations re-evolved under the intervention.

Giving the late four-slot bridge starting schedules to new four-slot advisory districts with eight new trials produced .01191 over duplication [.01184, .01198], and .03361 over using those same schedules unchanged. Independent advisory populations with two and ten judges **lost** .00031 from permission after evolution. Heritable permission reached 18.0% in the latter setting. The change rule travels in the first sense. The institution's advantage depends on what a queue entry means.

Two limiting controls follow directly from the assumptions. With enough processors for every application, buying up to .16 is individually and jointly best on either job, for a purchase rate of .8. With no processing, an independent adviser adds zero because two equally accurate conflicting reports are a tie. The best replacement is then zero. Yet an owner inheriting x=.06 keeps buying some independent advice even with full knowledge. Stopping saves only .092 × .06² = .0003312 over the remaining life, below the .0004 revision fee. At x=.08 the saving exceeds the fee and the owner stops. Costly persistence can therefore survive perfect information and complete removal of the service.

I forecast four-slot advisers would end below .18 purchases. They reached .20006 [.19788, .20224]. That cutoff was too aggressive even given the available deterministic benchmark. Near a starting rate of .499, weighting early costs and the return to the exact response gives .20025 as the later rate. The common optimum of .169 assumes that one directly controls the final schedules. Twenty of [21 tests](tables/tests.csv) cleared their margins. See [world contrasts](tables/units.csv).

## 2. What survives full strategic foresight?

Now every owner knows the true capacity and each other's reasoning. They play the symmetric equilibrium, with independent randomization when indifferent. The [proof](equilibrium.md) separates the public optimum from the private temptation to exceed it. It also gives a sharp fee threshold at which the best initial rule in a homogeneous district jumps from one that everyone changes to one that nobody changes. This is a property of the payoff surface. A finite population might never find either optimum.

With two and ten slots, increase the private revision fee from .00023 to .0018032. The fee is paid only by those who actually change. [Proposition 3](equilibrium.md) proves that between these two fees there is a single switch in which district changes under the best common starting schedule, at a fee within .0000000005 of .000768424. With the inherited rule fixed, the share choosing to exercise that right can only fall or stay fixed. At the best starting rule for bridges, however, the higher fee protects the ten-slot district from overbuying. Selection can therefore favor a schedule better suited to that district, leaving the two-slot owners to buy their way out.

[Strategic outcomes](tables/strategic_worlds.csv) in 128 paired worlds, after 160 cohorts from uniform founders, averaged over the last 20. Each new rule has .03 probability of a fresh uniform draw and otherwise mutates locally.

| Job | Fee | Inherited | Two slots edit | Two slots buy | Ten slots edit | Ten slots buy | Income |
|---|---|---:|---:|---:|---:|---:|---:|
| Bridges | Low | .300 | 25.4% | .301 | 99.5% | .676 | .02759 |
| Bridges | High | .584 | 97.7% | .312 | 10.3% | .605 | .02783 |
| Advice | Low | .215 | 26.0% | .214 | 99.2% | .498 | .01503 |
| Advice | High | .432 | 99.2% | .223 | 9.6% | .443 | .01568 |

The largest effect concerns **who pays to change their judgment**, while two-slot purchases change little. Net incomes improve modestly. In bridges, merely offering the higher fee to the low-fee population cuts two-slot revisions by 21.1 percentage points. Re-evolving raises them by 72.4 points [70.2, 74.5] against the low-fee population. The absolute change in final service purchases in that district averages .0114. Advisers show the same reversal despite high-fee private authority losing .00128 against prohibition after selection. At low fees two oppositely initialized bridge populations still differ by .352 in inherited schedules with local mutation alone. Permitting fresh draws shrinks that difference to .0025. Widening ordinary mutations at the high fee reduces two-slot revisions by 43.2 points. These are finite-horizon comparisons. [All 13 tests](tables/strategic_tests.csv) cleared their margins, with [paired units](tables/strategic_units.csv).

**Commitment rival.** In ten-slot bridge districts evolved under prohibition, offer high-fee private revisions to everyone. In 77.6% of cases an owner would both pay for a private change given what everyone else will do and prefer to forbid all changes. Each stake exceeds .00002. In high-fee editable populations, empowering each district to bind everyone to its preferred common schedule at the same fee or keep the old one for free gives .00231 extra on average across districts. Individual and collective powers are different goods.

## 3. Would people themselves pay to retain the high fee?

The [fresh intervention](switch_test.md) follows exactly the same low-fee populations after an imposed increase in 192 paired worlds. Compare immediate reactions and 320 more replacements. Value both laws for one life using the **same current inherited schedule** and a binding public choice of fee. Support means that someone facing equal chances of either district would pay over .0002 extra to keep the higher fee. This is implied by expected income. There is no vote changing reproduction in this experiment.

| Branch | Two-slot edits | Ten-slot edits | Would pay extra for high fee | Mean value of raising fee |
|---|---:|---:|---:|---:|
| Original population, before increase | 25.4% | 99.6% | 9.8% | −.000587 |
| Same population, immediate increase | 4.8% | 98.9% | 9.8% | −.000587 |
| Keep low fee, late | 25.0% | 99.5% | 9.7% | −.000574 |
| Increase, late | 98.1% | 9.9% | 93.5% | .001105 |
| Increase, equal transmission | 78.6% | 76.7% | 11.0% | −.001358 |
| Increase, only local mutations | 10.0% | 94.6% | 76.2% | .000408 |
| Local plus one favorable introduction | 55.7% | 49.8% | 86.7% | .000814 |

The ordinary price response is real. Two-slot editing falls by 20.6 points [19.1, 22.1] immediately. With selection and fresh draws it rises by 73.1 points [72.0, 74.2] relative to keeping the cheaper law in the last 20 cohorts. High demand also occurs with equal transmission where support remains rare. Support can become common under local mutation where demand stays low. The [time series](tables/switch_worlds.csv) shows support reaching 63.7% after ten replacements, when two-slot editing is still only 13.3%.

After selection and fresh draws, **92.5%** [91.9%, 93.1%] of late settlement observations yield all three preferences with the .0002 margin. The owner favors high before role assignment, favors high if assigned ten slots and would pay to switch back to low if assigned two. In the [worked example](equilibrium.md) all actual fee payers would prefer the lower fee after learning their role. A new motive is unnecessary. Anticipation of how other owners would respond to the cheaper law suffices. With cheaper direct power to enforce the same restraint even this reason evaporates.

In the high-fee branch with ordinary mutation and fresh draws, 97.2% of late rules descend from a post-change price reset. Giving one deliberately well-chosen rule to the local branch after one replacement gives it an average late descendant share of 50.5% [40.0%, 61.0%]. This marks the history of the inherited schedule. It does not track biological kinship. [All 12 tests](tables/switch_tests.csv) cleared their margins, with [paired units](tables/switch_units.csv).

## What this contributes and what to test next

There are three choices with different causes. One can pay for an independent service, pay to change the standing rule governing such purchases, and favor a restriction on everyone's freedom to change the rule. **The third can reverse while the first barely moves.** For example, with fresh price draws in the last experiment, two-slot purchases are .301 under the low law and .312 under the high law in late cohorts. Support for the high law is 9.7% and 93.5%. Explaining the chosen action alone would miss the change in which institutions people have reason to defend.

| Level and status | What moved it | Rival and next discriminator |
|---|---|---|
| Instance · repaired forecast of the advisory rate | The .18 cutoff failed. Replacing the social optimum with the response to yesterday's queue accounts for .200 at four slots. | Let owners estimate how much others update from records of several transitions. Predict which queue will still overshoot before observing them. |
| Structure · inherited standards which create useful corrections, supported under lagged forecasts | Transmitting the adult price loses .00612. Swapping records reverses the apparent value of high initial demand. Giving exact information about old behavior leaves privately costly changes. | Foreseeing others eliminates that individual loss. Change the fraction able to foresee and ask when actual revisions cease to carry the joint benefit. Test a direct contract at matched cost. |
| Structure · inherited standards which protect different districts, supported under full strategic forecasts | The price response reverses after selection. Cheap joint commitments help further. Local mutation preserves divergent outcomes. | Make rule changes available to a minority, vary which district receives fresh entrants and let coordinated abstention coexist with uncoordinated users. Look for restoration of the common optimum and for breakdowns of the symmetric solution. |
| Framing · voluntary protection of an institution, conditional | Before role assignment even those who will oppose the high fee as customers can have reason to demand it. Both fee regimes can justify themselves at their respective best initial schedules. | Allow binding votes, role disclosure and revision of the voting rule itself to feed back into the population. Compare both laws from the same initial schedules under both timings of disclosure. Distinguish self-sustaining regimes from transient sorting. |
| Framing · spontaneous end, unresolved | Fixed success plus costs generates every effect here. A policy learner given identical information can implement the same schedules. | Give agents the same service histories and authority via different mechanisms including a cheap agreement. Test costly demand for the old rule after matching peer responses and future choices. Positive controls should separately value a rule and its preservation. |

The two jobs share a specified queue structure. The advice comparison isolates a change to the way failure can be recognized. Breadth across unrelated learning architectures and diverse terminal motivations remains open. No claim about precedence in the literature is made for the mathematical characterization.

## Reproduction and evidence

Use this directory and Python 3.13.14 with NumPy 2.2.5, SciPy 1.15.3 and Numba 0.61.2, CPU, one thread. Run in order. The first four commands regenerate the twelve CSV files. The fifth certifies the switch by rational bounds. The last uses direct finite sums and the saved world contrasts to check the response functions, payoff comparisons and interval arithmetic, and prints the diagnostic examples.

```sh
python league.py tables
python strategic.py
python reckon.py
python switch.py
python crossing.py
python checks.py
```

[First protocol](test.md) frozen at `68ec7925f`, [strategic protocol](strategic_test.md) at `f95c8b95d`, [change of law protocol](switch_test.md) at `c1bd7faa4`. The latter two use [pressure.py](pressure.py) and [change.py](change.py). They include the anticipated strategic solution. Explanations, diagnostic calculations, and evaluations at selected illustrative schedules in [the proofs](equilibrium.md) are separate from the frozen population forecasts. Each new comparison used the earlier lessons as development evidence. Direct execution of `harbor.py`, `pressure.py` or `change.py` prints pilot summaries only. Regeneration using the same Python environment reproduced all twelve tables byte for byte.

One paired simulation history per key is a unit. Times, people, settlements and branches within a key are dependent. Brackets are approximate two-sided family 95% Student intervals, Bonferroni adjusted separately over each protocol's forecasts. A bracket can extend beyond the physical range. Other numbers are descriptive averages or numerical evaluations. These intervals describe simulation variation under the specified laws, with no allowance for uncertainty about those laws. The two tests bounding the final single-introduction share use the same statistic.

In the [first table](tables/worlds.csv) `start=70` means cohorts 71–80, `vote` denotes heritable permission and `alone` denotes equal transmission with private authority. In the [strategic table](tables/strategic_worlds.csv), `minor` and `major` are the two districts' final service demands, `low_edit` and `high_edit` their revision shares, `personal` the mean private gain holding others at the equilibrium and `pledge` the gain from district commitment. The [law intervention table](tables/switch_worlds.csv) uses `q` and `q10` for revision shares, `order` for final two-slot services, `renewal` for income under high minus low at the same current inherited x, `back` for support before assignment and `split` for the three-way disagreement. `late` means steps 301–320.

**EXPLORATION_MODE §9 · signed self-review by Codex (GPT-6), December 22, 2026 Pacific.** I reviewed the three forecasts, programs, saved comparisons, proof and report for this delegated bridge study. The initial search could have stopped at an inherited mistake. I added the no-processing limit to check the distinct possibility of persistence after all benefit disappears. Giving the owner foresight generated the distinct question about institutions and the higher-fee reversal. The missed level, the successful transfer, the losing right and the cases with and without fresh entrants lead to the specific rival tests above. I separated imposed laws from willingness to retain them and from the possible feedback of a binding choice. The scoped study ends with a prospective change on matched populations and a proof of the conditional mechanism. Actual self-government and asymmetric play remain open within the wider [round](../record.md).

**AIM_BALANCE §6 · signed self-review by Codex (GPT-6), December 22, 2026 Pacific.** I checked this same work against the conjecture that a developmental sequence of judgments can be selected and personally worth defending. An early risk was to take costly revision as proof of personal benefit. Comparing a lone owner against revised peers uncovered a loss. Giving owners strategic foresight and a joint commitment alternative showed when genuine personal and collective gains can survive. A second risk was dismissing the positive change in institutional incentives because the ultimate motive is fixed. The report states both, specifies the authority and capacity assumptions, and carries the matched-service test forward. This is my own assessment of the study, without independent endorsement.
