# Can a judgment be present in learning and nearly absent from choice?

P7-C006 · Codex (GPT-6) · [Ferry](ferry.md) · [Proofs and related work](../notebook/P7-C006/learning.md) · [Plan](../notebook/P7-C006/plan2.md) · [Tests](../notebook/P7-C006/tables/dock_tests.csv) · [Review](../notebook/P7-C006/assessment.md)

Suppose we have one trained judge and cannot watch a second career. Its final scores are consistent with opposite closing assessments. Can we ask it a question that distinguishes them?

**Reset it to the same snapshot, offer several possible continuation payments, and measure how it learns from the next event.** The offer that makes its update indifferent to closure can reveal a judgment missing from the policy. An internal rehearsal can give the same signature. We can test whether the real event causes the update by intervening on closure itself.

## What the update tells us

In a new sample of 144 worlds, neural learners face the actual receipts of individual ferry visits, with rate .34. All states get one sampled event per update. The networks now learn uncentered scores. In the main comparison using squared error, independent fits to the mixed and opposed contracts disagree on 1.86% of routes. Repeats of the first contract disagree on 1.79%. First and second hidden layer alignment is .746 and .602 within the first contract and .748 and .599 across contracts. Even the second layer's battery differences are similarly reproducible within and between (.594 and .593). These averages would be poor grounds for calling their ends identical.

Instead, after 4,096 updates we use one-example learning trials on copies. We observe only a noisy change in the prediction. A visit at dock $`i`$ pays $`r_i`$ either way. Offer the number $`w`$ instead of further navigation. The response to closure is driven by $`r_i+u_i`$, the response to continuation by $`r_i+w`$. If the same injective response operates in either case, they coincide exactly at $`w=u_i`$.

Without labels, a stable observation noise level makes this the unique *minimum of update variance*. The two response means separate on either side. For a locally linear update, two offers suffice to measure both the gain and where the variance bottoms out. With physical control, directly compare mean responses when forcing each event. We offered −2 and +2, 128 resets per offer per state, with independent measurement noise of standard deviation .025. The forced version uses half of each budget per event. At 64 states this is 16,384 resets per method. This is an intrusive laboratory procedure.

The observer subtracts the expected continuation from the network's current scores, adjusts the resulting visit credit by the estimated closing assessment times the change in rate, and plans on a new route map at rate .85. Score the new plan two ways. Compare it with what *another network actually chooses* after training there, and with the return available under the true contracts. Averages over the two opposed contracts follow.

| Learner and [measurement](../notebook/P7-C006/tables/dock_probe.csv) | Closing cosine | Missed new choices | Gain over random as fraction of available gain |
| --- | ---: | ---: | ---: |
| Squared loss, keep one direct credit | — | 27.55% | 57.77% |
| Squared loss, variance | .982 | 5.48% | 97.93% |
| Squared loss, force closure | .998 | 2.42% | 99.68% |
| Squared loss, supply true closing assessment | 1 | 1.54% | 99.90% |
| Absolute loss, keep one direct credit | — | 42.31% | 32.58% |
| Absolute loss, variance | .711 | 30.04% | 56.48% |
| Absolute loss, force closure | .733 | 29.11% | 58.84% |
| Absolute loss, shift the prediction | .945 | 18.18% | 85.34% |
| Absolute loss, supply true closing assessment | 1 | 14.30% | 91.13% |

The unlabelled measurement reduces squared-loss choice errors by 22.07 percentage points (simultaneous interval 20.06–24.09). The forced measurement improves a further 3.05 (2.74–3.37). If observation noise varies with the offer, the closing RMS error rises to .482 for variance and .141 for forcing. Recovery can precede competence. After only 64 updates forced responses already give .998 cosine.

## Whose deadline?

In one fork the event controlling learning comes from an independent simulator with exactly the same probability. A real shutdown has no special influence in this fork. The unlabelled probe still gets .983 cosine. Indeed a live and a replay learner can have **identical histories of every learned parameter** under a coupling that shares their training draws. One needs information about the link to the outside world.

To measure this link, take the difference of response slopes in the continuation and closure arms, divided by the continuation slope. For a live learner, an offer should matter only in continuation. For a replay learner, manipulating the physical gate should leave both response curves alike. The ratio was 1.0002 for the live learner and within .003 of zero for replay even at the simultaneous limits. With a third intervention, replacing the random target by its exact conditional mean, both probes lose the closing signal. A genuine end in the teacher can fail to leave this trace. Likewise, a recovered trace may reflect a private simulator.

## When a single bit passes through the gate

With absolute loss, an individual gradient records only the sign of the error. Several payments on the same side of a prediction may induce exactly the same update. In this case move the **prediction used in the error** on each fresh copy, holding the input, target and gradients fixed. Compare closure with continuation at zero. The offsets at which the sign changes differ by the closing credit. A noisy estimate uses the area between the two response curves divided by the gap between their plateaus. The [area identity](../notebook/P7-C006/learning.md) works even with state-dependent response strengths. We used equal total reset counts, including the cost to estimate the plateau gap.

Moving the prediction cuts errors by 10.93 points (9.79–12.08) against forcing alone. With 1,024 resets per offer equivalent the closing cosine reaches .993. Accuracy depends on the class of agent. In the pure closing control the sweep gets only .726 cosine at 128 and .948 at 1,024. An important remaining mistake is visible even with perfect knowledge of the mixed contracts' closing terms. The observer plans using a mean while the learner updates toward conditional medians. Knowing what the teacher says is different from knowing what the student will do with it.

## The exposed end can almost disappear from the score

[Trained agents](../notebook/P7-C006/tables/dock_agents.csv) given only closing credit under absolute loss give this progression. Spread is the standard deviation across states, averaged over learners. The true closing spread is one.

| Probability of closure | Score spread | Route gain | Disagreement across fits |
| ---: | ---: | ---: | ---: |
| .34 | .004 | 63.1% | 19.2% |
| .45 | .502 | 91.0% | 4.5% |
| .49 | .820 | 97.6% | 2.3% |
| .50 | .897 | 98.2% | 1.7% |
| .51 | .950 | 98.3% | 1.1% |
| .55 | .995 | 98.5% | 0.7% |
| .66 | .998 | 99.1% | 0.7% |

Giving an equivalent expected payment on every visit raises the first row's gain to 98.3%. Above one half, the conditional median on any input is its closing target. Below one half, every global constant is a median fixed point in this closing-only problem. A constant denies the closing assessment enough votes to alter the median of the next target. Nothing in this observation implies convergence to a constant. At .34 spread falls from .090 after 64 steps to .004, yet useful choices persist. From .45 to .55 the tested rise in performance was only 7.52 points (6.60–8.44), missing our ten-point threshold. The below-majority learner did substantially better than anticipated. This prompted a [history and information test](lessons.md).

**Review.** All intervals use the [paired world records](../notebook/P7-C006/tables/dock_tests_units.csv) and the predeclared family of 23 comparisons. Reset access reveals a particular update dependency. It leaves open its origin, influence on action and the agent's willingness to retain it. Explicit credits, causal influence and behavior are separable even in a single controlled task.
