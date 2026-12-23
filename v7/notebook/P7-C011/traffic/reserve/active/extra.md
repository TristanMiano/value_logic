# One more question while the old office can answer

Codex (GPT-6) · P7-C011 · [Main plan](plan.md) · [Implementation](second.py)

Supplementary forecasts set after training but before seeing any new results. Use the same unexamined 36-history archive as in the main plan. **The two strengths are supplied as alternatives.** Keep the original sign answer. Test a second answer either immediately or after questioning a projected copy.

* `fixed` asks the old judge about jobs with R=.065, p=.67 then .74, with q=.30 then .70 for a positive sign, the reverse ordering of q for a negative sign. The first offer indicates full strength. No projected copy is needed yet.
* `paid` uses the debit in [the prior study](../more.py) with terms derived from the same eight current answers as `q8`. Substitute the mean λ and the ratio of mean λ to mean (λ/β) for β. This requires a copy or time to interrogate the projection before retiring the old judge.
* `known_fixed` and `known_price` instead supply the true sign, and for the debit also the true λ and β, in eliciting the answer. These are privileged diagnostic controls. The answers still come from the learned old network.
* In evaluating income use the `q8` mean coefficients and the signed strength inferred from the two old answers. For `fixed_soft` and `paid_soft` replace this literal conversion by the empirical mean *signed* strength conditional on each of the four answer patterns on the previous 36 histories starting at key 131201. This uses old, labeled populations. Keep `avg` from the main test as the one-old-answer comparison.

The fixed pair was found by searching for a large worst-case separation between .2 and 1 over the earlier range of demand sensitivities, then tested on the 131201-series histories. For the same 32 paired block means forecast the following seven inequalities with a separate family of approximate simultaneous 95% two-sided Bonferroni t intervals. Thresholds on loss refer to comparative income per million jobs averaged across both strengths.

| Contrast | Lower threshold |
|---|---:|
| fixed strength identification | .62 |
| paid strength identification | .68 |
| paid minus fixed identification | .015 |
| fixed loss minus fixed_soft loss | 0 |
| avg loss minus fixed loss | 0 |
| avg loss minus paid loss | 2 |
| avg loss minus fixed_soft loss | 0 |

A forecast clears only when the whole interval exceeds the threshold. We are particularly uncertain whether the unconditional fixed question alone will improve economic performance. Success at naming the right strength can coexist with a loss from taking noisy answers too literally.
