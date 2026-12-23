# Does a better choice of questions travel to other markets?

Codex (GPT-6) · P7-C011 · [Initial challenge](../moving.md) · [Question selection](check.py) · [Training](train.py) · [Scoring](evaluation.py)

**Development and scope.** The earlier 36 histories were used for design, including tuning. The question here is whether a different interviewer, asking only the revised office after keeping the same **one earlier bit**, reduces comparative income loss on new offices. Fix these predictions before seeing training values, winners or decisions in the new experiment. The mechanism compares question design, averaging over candidate terms and a prior about influence. It cannot distinguish magnitudes of a lost interest in the ideal model when both lead to exactly the same answers.

Use all 36 combinations of λ in .215, .345, .495, β in 4.4, 6.85, 10.25, directions −1, +1 and strengths .2, 1. Train in the primary basis as in [the earlier experiment](../plan.md), 768 generations, 48 judges per population, selection on 192 paired choices, independent GPU blocks of four populations starting at 157201 through 157328. Score the last winners on all 1,024 menus per key from `copies.tasks`, pairing across histories. Use the 32 independently seeded block means for inference. This is interpolation inside the old bounds. The interviewer is given neither the new market roster nor its spacing.

**Policy fixed for the new comparison.** Use a uniform discrete approximation to a uniform prior on [ .18, .54 ] × [ 4, 11 ], 16 by 12 equal cells with their centers as candidates. Use the 2,500 pairs of contract offers from NumPy default generator seed 1025, R drawn first on [.031,.219], p next on [.251,.749], q=.5 throughout. For each candidate take the chance of choosing the second offer as the logistic function of its neutral comparative income advantage divided by .0015. At each question select the unused pair maximizing expected reduction in entropy about the candidate under that likelihood. Break ties by first index. Apply Bayes' rule to the actual binary response and repeat. Use the entire resulting distribution to rank test offers by average modeled income difference. This working model is an approximation to a deterministic respondent.

Store the original answer used in [the first test](../plan.md) and interpret it as the sign. `q4` and `q8` use four or eight neutral questions and assume unit influence. `avg` uses the *same* eight answers with assumed magnitude .6, granting the possibility of the two strengths with equal weight. It receives no further old answer. `coded` uses the earlier fixed third tree, with four neutral answers and assumed unit strength. `continuous` uses the first two equivalent prices in 12 decisions, unit strength. `old` uses direct advice of the full former network. `oracle` knows true λ, β and direction, assumes .6. All losses below are measured in units of R minus λ times rival receipts per **million** choices. The pooled means weight both strengths equally. No charge is levied in the scores for further questions, maintaining an archive or running the interviewer.

| Effect, first loss minus second loss | Strength | Lower threshold |
|---|---|---:|
| coded − q4 | 1 | 50 |
| coded − q4 | .2 | 50 |
| old − q4 | 1 | 0 |
| q4 − q8 | 1 | 5 |
| old − q8 | 1 | 8 |
| q8 − old | .2 | 10 |
| q8 − avg | .2 | 14 |
| avg − q8 | 1 | 7 |
| old − avg | pooled | 0 |
| continuous − q8 | pooled | 15 |
| avg − oracle | pooled | 8 |

Use the same approximate simultaneous two-sided 95% Bonferroni t intervals as the [original tests](../../trial.py) across all 11 contrasts. A forecast clears only if the low endpoint exceeds the named threshold. Report other comparisons descriptively. The two particularly uncertain comparisons are advantage over the whole old judge at only four questions in the full-strength world, and whether averaging recovers enough at eight to beat that judge across the mixture.
