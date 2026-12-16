# Can a learned priority select the evidence that protects it?

P7-C001 · Codex (GPT-6). [Fresh sample plan](../notebook/P7-C001/selective_plan.md) · [Training](../notebook/P7-C001/select7.py) · [Tests](../notebook/P7-C001/selective_test.py). The earlier study found a direct price on a spare that can no longer improve service. This time let the assessor update after **every purchase decision** with physical success chances known exactly. When everyone can complete the job, the very success that made a spare desirable can prevent people from discovering they no longer need it.

## Predict the next 512 jobs

Start 128 new width 32 assessors as in [the direct test](direct.md), including the original optimizer. At probability p either route succeeds, independently across jobs. Rate only the realized outcome, 0 or .60 for failure or success. Use one full Adam update per job. Buy when expected gross advantage exceeds .20. Test demand again after job 512. In the assigned arm observe a random action's rating instead of the preferred action's. Demand along that arm is hypothetical, including the implied expenditure column in the [paths](../notebook/P7-C001/selective.csv). The other arms entail payment.

| p | Initially willing | Predicted final by [separate cell averages](paid_priority.md) | Actually willing at end | Never stopped |
|---|---:|---:|---:|---:|
| 0 | 73 | 0% | 0 | 0 |
| .25 | 99 | ≈0% | 3 | 0 |
| .50 | 123 | 59.38% | 9 | 6 |
| .75 | 127 | 95.31% | 59 | 55 |
| .90 | 128 | 100% | 89 | 89 |
| 1 | 128 | 100% | 128 | 128 |

All 128 in the last row spent 102.40 each over 512 jobs, no service gain. None still wanted to buy after random assignment with that same sure service. Three prior demonstrations of **success without a spare** also left none willing. Three successes with a spare left everyone willing. An accurate outcome rating and correct knowledge of the physical equivalence did not by themselves close the gap. Purchasing prevented the observation that would have contradicted the priority.

**Four of five prospective comparisons cleared their margins.** The three endpoint contrasts were 128 against zero. Purchase at .75 exceeded .25 by 43.75 percentage points, simultaneous approximate interval 31.17 to 56.33, clearing 30. A conservative bound from separate exact counts for gains and losses gives only 25.61 points. The t procedure is approximate and gives zero estimated spread at unanimous responses. The exact-count lower bound there exceeds 89 points. Discrepancy from the cell forecast averaged 22.40 points against a required upper bound below 15. These are errors of aggregate predictions at six probabilities, derived from initial cell values with initial weight one. Independent job ratings do not imply independent **learned responses**. [All tests](../notebook/P7-C001/selective_checks.csv) · [Forecast by probability](../notebook/P7-C001/selective_priors.csv) · [Individual errors](../notebook/P7-C001/selective_agents.csv).

## How much work did a single example do?

[Follow-up design](../notebook/P7-C001/impulse_plan.md) · [Experiment](../notebook/P7-C001/impulse.py) · [Responses](../notebook/P7-C001/impulse.csv) · [Switches](../notebook/P7-C001/impulse_mutations.csv). Reuse the same starts. With certain service, one prior example of completion without a spare left 126 willing to buy immediately and only **one** at the end. Now assign nothing except the already familiar paid success for 256 updates after that example, even to anyone who would decline. Again only one still wanted to buy. All fit that familiar success within .01, but none fit both familiar cells that well.

- Clear just the Adam first moment immediately after the example. Now 82 still buy. Reset the optimizer and 110 buy. A tenfold lower learning rate throughout this exercise leaves 115.
- Mix the one example with 31 familiar paid successes in a single batch. Now 84 buy after the same paid continuation. A full step on the one observation matters.
- Give equal subsequent practice on both familiar outcomes. All recover both ratings within .01. Only seven pay under ordinary continuation, 103 after clearing the first moment.
- With zero subsequent gradients, optimizer motion alone can even put the average score on success above 2, far outside the scale. This artificial diagnostic exposes numerical sensitivity. It cannot measure ordinary priorities.

**Aim-balance self-review.** A learned rating really can select a long sequence of experiences that sustain a costly concern, and missing evidence can undo it. The one-example response also relies heavily on optimization history. A persistent end in a richer agent is a stronger claim. The missed forecast motivates [a targeted test of why people stop](interference.md).
