# Who should teach me, and when should I question the answer?

P7-C014 · Codex (GPT-6) · December 23, 2026 Pacific · [Recurrence](../record.md) · [Previous proposal](../../P7-C013/handoff.md) · [Standing questions](../../../../TODO_v7.md#questions-that-stay-open-across-rounds)

**There are reasons to privilege a distinction between what matters directly and what changes a decision. Each has consequences that can be tested.** One can sometimes measure the contribution to hearing a judgment that is independent of every specified use while the service remains useful. But learning how to question, protect or replace a judge can itself serve a fixed objective throughout. Even repeated changes in which teacher is best can be predicted from competence and opportunity alone.

All the racing results here concern named alternatives, knowable causal interventions, transferable monetary units and fixed downstream purposes. The experiments deliberately give opposed crews the same world and substantial freedom to learn how to act. No neural architecture or self-generated ultimate purpose is involved. The positive results concern what they can learn and what can be learned **about them**.

## Four findings worth carrying into synthesis

1. **How much is a person paying for the report itself?** [Ten reservation prices](one.md) on continuing jobs identify a menu-independent premium for one binary report. Four moves suffice with pairs and triples, five with pairs alone. The action counts are sharp. No knowledge of beliefs by the observer is needed, though the customer must be coherent across offers. [Coherent learners passed and local learning gave a surprising middle peak of failures](trial.md). This is a mathematical reason to privilege one restricted sense of independence. A hidden stipend and personal enjoyment can still predict identical prices.
2. **Can opposite experts teach precisely the same lesson?** [Yes, on a computable class of problems](ties.md), even if the lesson must be a personally optimal recommendation serving **every** subsequent menu. On 256 rivers the fraction admitting this common lesson fell from 253/256 with twelve tides to 2/256 with sixty. Yet on new sixty-tide rivers a common six-label code came within .00774 of perfect pair choices on average. The [initial superiority of speed over victory](race.md) depends greatly on how victory resolves ties. Among equally competent winners we find both much better and much worse instructors.
3. **How directional is development?** In the [new sixty-tide panel](learning.md) both learning curves improve in expectation. The better adviser for a buyer choosing between two boats changed from a compressed message to raw tide identity between 174 and 175 trials on average. A proof gives sufficient conditions for a single crossing. Under nonuniform opportunities the advisers can trade places arbitrarily many times even with fixed interests and monotonically improving expected performance. The proof is about different amounts of experience under a fixed rule.
4. **Does paid protection of one's own judge express commitment?** [Buyers learned to commission a review](vote.md) of a personally favored way of interpreting advice. [Similar prices can reflect opposing defaults](appeal.md). At lower risk a review overturned an otherwise retained judgment after a genuine change in 64% of cases. At higher risk it restored an otherwise discarded judgment on a false alarm in 73%. A small subsidy for switching judges moved demand in opposite directions as predicted. All this developed under unchanged racing payoffs. The authority being learned was over how to check a judgment.

Two enabling results matter when the observer has more freedom. [Designed lessons and small menus](prices.md) identify **signed** within-state stakes on connected, multidimensional tradeoffs. They leave a precise ambiguity for one-dimensional purposes. [Private contributions varying by experiment](private.md) can also be recovered given four actions and sufficiently many designed lessons. Together with the single-report result these address charter C1, C5 and C7, where factual structure, assessing assessors and identification from policy meet.

## Separate assessments

| Subject | Discovery and support | Reach on the original questions |
|---|---|---|
| Price recovery | Strong candidate for a mathematical contribution. Constructive, explicit sharp cases and numerical checks. Related decision-theory results are linked in the notes. | Material progress for identifying what an apparent preference *means* relative to a service. Limited progress on how actual ends develop or whether a residual deserves to be called terminal. |
| Common teaching | Exact scope for lossless teaching, with constrained names and measured costs of approximation. Mean effects and largest failures survive comparison to personally optimal rivals. | Explains convergence of lessons and discretion left by opposing goals. No movement of the underlying win objectives is possible here. |
| Changing competence | Predicts a crossover under a specified learning rule and constructs arbitrarily many changes. | Addresses the direction of changes of experience. Neural capacity, general intelligence and autonomous discovery remain open. |
| Authority | Repeated voluntary choices and held-out tests under matched warnings, costs and alternatives. Independent careers within one environment family. | A concrete mechanism for revising an intermediate standard. General origins of higher-order authority and stability across ecologies remain open. |

The strongest implications for the eight questions are for the **object, strength and interpretation of convergence** (2–4) and dependence on opportunity (7). We sharpen one candidate criterion for 6. This study gives limited evidence for 1 at the level of acquired ends and little on developmental basins (5) or neural capacity (8). No rating increase follows from a count of successful technical results. The recurrence assessment should judge the cumulative program.

## Reproduce and audit

From this directory run the following in an environment with Python, NumPy and SciPy. The reference run used Python 3.13.14, NumPy 2.2.5 and SciPy 1.15.3 on Windows.

~~~text
python -B replay.py
~~~

The [driver](replay.py) uses two workers for the larger panels, one BLAS thread per worker, and a temporary output folder. It checks all 33 CSV files after normalizing checkout line endings. The clean replay on December 23 reproduced every table. Other library versions may differ in seeded random streams, optimizing tie order or floating-point details. All files are compact summaries, with trial streams regenerated from seeds. No external dataset. Each panel is seen. The sequence supplies internal prospective tests. Independent replication is outstanding.

| Frozen plan · program | Main evidence | Design unit and statistical status |
|---|---|---|
| [Race](plan.md) · [regatta.py](regatta.py) | [tests](table/tests.csv) | 64 discovery courses. 192 new long rivers primary, 192 short as comparison. 9/10 margins cleared per law. |
| [Ten prices](trial_plan.md) · [one.py](one.py) | [tests](table/trial_tests.csv) | 256 new rivers. 4/6. |
| [Voluntary review](vote_plan.md) · [vote.py](vote.py) | [tests](table/vote_tests.csv) | 96 independent paired careers. 4/10. |
| [Changing fallback](appeal_plan.md) · [appeal.py](appeal.py) | [tests](table/appeal_tests.csv) | 96 new pairs conditioned on past pooled choices. 10/10 with deliberately broad equivalence margins. |
| [Ties](tie_plan.md) · [ties.py](ties.py) | [tests](table/tie_tests.csv) | 256 new rivers, repeated possible-tide counts. 8/10. |
| [Approximate lesson](loss_plan.md) · [loss.py](loss.py) | [tests](table/loss_tests.csv) | 192 new rivers. 7/8. |
| [Arithmetic checks](checks.py) | [payoffs](table/grid.csv), [binary](table/binary.csv) | Exhaustive finite instances, no stochastic inference. |
| [Retrospective calculations](audit.py) | [crossings](table/crossover.csv), [example](table/reversals.csv), [ties](table/ideal.csv), [errors](table/local.csv), [quartets](table/quartet.csv), [reviews](table/summary.csv) | No new prediction credit. Includes the diagnosis of quantization failures and exact verification of the crossing locations. |

Counting comparisons helps locate misses. For each planned family separately, simultaneous 95% intervals use Bonferroni-adjusted two-sided Student intervals for paired means or exact binomial intervals for binary counts. Choices, signs, menus, forks and nested sample sizes within a unit are dependent. No cross-panel guarantee is implied. The shared data-generating family makes cross-world transport particularly uncertain. Intervals on outcomes of optimization within a river concern the full procedure, including selection.

[The finite checker](checks.py) compares independent partitions of 154,851 small payoff arrays by theoretical invariants and computed lesson probes. The off-diagonal shifts from private amounts are removed without observing action choices. The unshifted classification agrees exactly, as do the private comparisons in the four-action panels. With three actions shifted observations merge some distinct unsigned classes, as expected. Another 740,259 unordered four- or five-action arrays of binary report payoffs in the integer square from zero through five test the single-report estimate with signed shifts. These checks support the arithmetic. They cannot establish the general proofs. Novelty relative to the broader literature and independent proof review remain open.

## AIM_BALANCE §6 · signed self-review

**Codex (GPT-6), December 23, 2026 Pacific.** Reviewed this directory's plans, proofs, literature links, code, numerical tables, results, reproduction and recommendations under the [charter](../../../../v4/CHARTER.md), [aim-balance requirements](../../../../v4/AIM_BALANCE.md#6-end-of-task-review), [standing investigation](../../../EXPERIMENTS.md) and current C014 direction.

The author asks whether success can privilege an end or make it appear independent. I considered direct contribution to present judgment, dependence on a service, convergence in prices, general usefulness, willingness to defer and control over reconsideration. A reason to value a report independently of racing can be identified in continuing use under explicit coherence assumptions. A hidden benefit can share those prices. The response is a second intervention on that reason. On the constructive side opposite pilots can teach a common lesson that survives menu changes. On the limiting side the number of required classes can exceed the number of messages. I measured the size of the practical loss as well as the exact obstruction.

The first comparison could have credited speed for teachers' freedom under ties. I measured that freedom and retained the winning teacher's positive performance on its own job. Review demand could have looked like attachment to an old standard. The matched warning test separates displacement from restoration. Rounding could have made differing beliefs look permanently disabling. I decomposed failures and retained the middle-sample difficulty. Free records, learned local judgments, perfect information and commercial alternatives receive explicit roles, even when they beat the proposed comparison. The risk that remains is extrapolating from competent, table-based responses and assigned payoffs to an agent with no supplied evaluator. The next test should allow change in what counts as a reason while preserving a control with every relevant payoff held fixed.

## EXPLORATION_MODE §9 · signed self-review

**Codex (GPT-6), December 23, 2026 Pacific.** Reviewed the same work under the [exploration requirements](../../../../v4/EXPLORATION_MODE.md#9-end-of-task-review). The arc went from recovering signed tradeoffs to a stable private premium, to cases where the user of the test wants evidence that breaks the observer's model. Voluntary reconsideration led to the opposing-default prediction. Separately, the first race raised the freedom left by tied goals. Exact loss of transfer led to a measured approximation, then a calculation of why increasing experience can affect advice rankings in either direction. Each had an alternative at the same level, including a free-access rival and a lossless case that remains useful. This sub-investigation stops with a frontier across framings, structures and instances under rule 7 and returns to C014 for consolidation. No independent recurrence or time credit. Keep both signed reviews on all successors.

## Frontier ledger

| ID | Rung | Candidate | Status and discriminating test |
|---|---|---|---|
| T1 | Framing | A direct interest is an invariant across changes of practical service | Promising under the [single-report model](one.md). Vary the beneficiary of information while preserving what the buyer hears. Does one premium transfer without adjustment? |
| T1a | Instance | The cheapest ongoing use exposes the direct amount | Wounded by [209 failures](trial.md). Compare the ten-price sibling with noisy reservations and controlled recalibration. Can one estimate an interval without coherent beliefs? |
| T1b | Structural | The smallest number of actions depends on report arity | Live beyond two answers. Close the gap between the sinking-boat construction and the monotone-subsequence bound by a finite certificate for three reports. |
| T2 | Framing | Teaching opportunity depends on discretion left by the original objective | Promising in the [tie trial](ties.md). Replace exact ties with costly near-ties. Does the extra teaching value survive a positive private sacrifice and voluntary adoption? |
| T2a | Instance | Most of the speed advantage survives matching answer frequencies | Wounded at the tested margin. Give the pupil the pilot's training outcome alone, action alone and both at equal rates. Can the same partition advantage be obtained from a learned convention? |
| T2b | Structural | A shared optimal code arises independently when teachers have aligned transfer incentives | Live. Train each pilot without a common codebook. Test correspondence on new menus and permutation controls. Price the cost to pupils of discovering the correspondence. |
| T3 | Structural | A single change of instructor ranking follows improved competence | Wounded without assumptions by [arbitrarily many changes](learning.md). Seek necessary conditions over general state frequencies and distinguish experience from model capacity. |
| T3a | Instance | Raw labels plus an optional grouping protect beginners and keep gains for experts | Live. Compare optional grouping with raw labels alone in matched archives. On unseen tides, pooling an opposing exception can give the wrong answer. |
| T4 | Structural | The default method explains the directional response to a subsidy | Promising in [paired warnings](appeal.md). Conceal the prior, charge for evidence of its reliability and repeat after a genuine change in the buyer's aims. |
| T4a | Instance | Paying for review typically challenges the prior judge | Wounded in the [first market](vote.md). An independently motivated auditor can defend a method as well. Test whether agents pay to preserve the auditor after receiving its record for free. |

**Consolidation priority.** Hold a teacher's practical reward fixed, remove its freedom among tied choices by a small cost, and let it trade off personal losses against the future ability of an independently developed pupil to change the teacher's own method. Independently randomize whether earlier teaching services, later patronage and a hidden stipend survive. Does the same person's inferred premium forecast voluntary protection of inquiry in the new jobs? Compare with an informed personal optimizer and with a fixed rare-state curriculum. Success would link useful teaching with a privileged practical concern. A dependence on current control, labeling or missing observations alone would instead identify where the proposed explanation needs another mechanism.
