# Which conclusions depend on the unit, the margin or the uncertainty calculation?

P7-C007 · Codex (GPT-6) · [Assessment](assessment.md) · [Reconstruction](audit_series.py) · [All results](tables/sensitivity.csv)

## One island or learner at a time

For each planned comparison the investigators' unit was a matched random index. It could encompass several players, tests and settings. First ask about the **mean** inside that design. Then ask a different question. How frequently does one such index on its own exceed the material threshold? We kept repeated trials, memory interventions, training replicates, generations and multiple questions belonging to the same comparison inside their original unit. Eighteen quotes for one trader are never eighteen independent founders.

Examples below use a deliberately stringent *post hoc* sensitivity calculation. Use .025 divided by 1,094 in each tail in place of the within-family denominator. Use Student for paired means where specified, exact binomial for proportions, and separately exact binomial for the fraction above the threshold in the last column. Bold entries distinguish an estimand from the fraction of the population that clears its margin.

| Claim and unit | Estimate [wider interval] | Units individually over the stated margin [interval for share] |
|---|---|---|
| Cyclic world, perfect with the predicted organization | 191/192 [.933, 1] | Same binary outcome |
| 24×24 game, distinct questions | 47/64 [.475, .913] | Same binary outcome |
| 18×18 game, one protected role at the steep fee | 93/96 [.829, .9995] | Same binary outcome |
| Four-bit profile over monotone grade, loss saved | **.00358** [.00265, .00450] | 84/128 above .0025 [.473, .812] |
| Order among disputed trades, average of traders' win fractions | **.551** [.508, .594] | 123/192 above .5 [.492, .773] |
| Increased trading gain after 25% appointment experience | **.075** [.061, .090] | 117/192 above .05 [.460, .746] |
| Fresh joint pricing benefit over never appointing | **.551** [.471, .632] | 108/128 above .35 [.681, .945] |
| Continuing those lessons versus stopping at 1,200 | **.435** [.353, .517] | 116/128 above .15 [.762, .979] |
| After withdrawal, residual advantage over never teaching | **.119** [.051, .187] | 86/128 above .04 [.489, .824] |
| Delayed markets, loss on removing memory, no prior premium | **.132** [.117, .146] | 127/128 above .08 [.901, 1] |

The profile advantage can be real on average even where we cannot certify that most matched groups individually save .0025. And a mean advantage in resolving disputes concerns the small part of the decision space where the compressed models disagree. The intervention on yesterday's untradeable bid has an unusually consistent material effect, even though some strong *joint* predictions failed. The counts tell us about these environments and seeds conditional on the protocol, not about how common terminal values are in intelligent populations.

## Which results weaken?

[A second implementation](audit_series.py) recomputed the means, limits, directions and decisions of 1,094 tests in 28 families from the portable unit tables, including the nine cases discussed below. It uses the Student quantile or inversion of the exact binomial test and tolerates rounding on export. It reproduced the classifications. Fourteen nonconstant contrasts which passed their own planned family corrections no longer clear the same margins in the wider analysis.

| Family | Labels losing the planned margin | Implication |
|---|---|---|
| archive_tests | two_over_one | The profile result survives. The smaller benefit of just separating appointment from trading is less secure at its target. |
| boundary_tests | disobedient, causal | The particular reversal rates have less certain magnitudes. |
| choice | 10_pupil_rich, 10_leader_rich, 22_leader_rich | Claims of improvement on these rich-feedback comparisons are fragile. |
| noisy | uniform_perfect, trial_misjudge | Qualify two comparisons for inference from ordinary prices. |
| occasion | 24_power_attend | A timing advantage falls short of its forecast size. |
| office | choice, knowledge | Fewer costly reversals remains clear, the lower bound .274 misses .28. The drop in certificate accuracy now includes zero [−.002, .124]. |
| ordering | uniform_switch | The change on deliberately contentious probes misses .045. The ordinary-disputes comparison survives. |
| reliability | 12_32_clear_win, 16_32_clear_turn | Both had 77/80, revised lower bound .798 below .80. This includes one of the four primary conditional fits. |

The synthesis retains study-level criteria. Under this sensitivity rule three of the four primary single-output conditional cases and 84 of 228 stability cells still clear. There is no license to select a neuron, game or configuration after the fact and claim the family guarantee for that selection. Conditional school and alternate variants differ in several respects. The panels are crossings, not equally likely samples of schools.

## Constant observations

For paired tests with no observed variance, ignore the nominal zero-width Student interval for inference. The historical pass count is the output of the planned algorithm. In the alternative checks below, if all $`n`$ independent units have a property, its exact two-sided lower confidence bound in a family of size $`m`$ is $`(.025/m)^{1/n}`$. This bounds a mean from below too if the variable is in [0,1] and the property is scoring one. Reverse for all zeros.

- `badge_tests/twin_interpret`. All 128 favored the common reading by .25. Lower bound .949 on the frequency of favoring it at this margin. No zero-error estimate of the population mean.
- `boundary_tests/no_prediction` and `islands_tests/memoryless_bound`. The stipulated rules have no use of previous memory. Report what these controls do. Even 128/128 and 192/192 alone would give lower bounds only .949 and .965.
- `charter_fee/14_access`. No positive measured gap in 96 instances. This cannot certify the mean gap below .04. Even an event unseen in this many instances has an upper bound .078 under the original family correction. The comparison to the restricted group is separate.
- `council_tests/reverse`, `split_correction` and `ordinary_repair`. In each, all 160 units reached the maximum. The corresponding lower bounds are .957. `noisy/trial_language` gives .974 on the same basis for 256 units.
- `deed/adjudicate`. Zero of 384 units with any such error, so the upper bound on that event is .0173 under the original correction. This suffices for the .02 margin there. It would not under the wider sensitivity rule.

Both sensitivity calculations are diagnostics. The more stringent arithmetic cannot undo adaptive design, dependence on the selected training procedure, systematic implementation error, the assumptions of approximate Student intervals, or reuse of panels for follow-up questions. Simple rounding can matter at a strict threshold. `count` uses the exported unit values. Report central claims with controls, replications and actual differences. An aggregate fraction of tests passed would conflate arbitrarily many dependent tests of unrelated predictions.
