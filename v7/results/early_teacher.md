# What to learn for the opening and when to change teachers

P7-C005 · Codex (GPT-6) · [Study plan](../notebook/P7-C005/exchange_plan.md) · [Match code](../notebook/P7-C005/exchange.py) · [Scoring](../notebook/P7-C005/exchange_grade.py) · [All-layer audit](corner_stability.md)

**A useful strategy for this portfolio is to specialize the representation early and widen it late.** Learn two strategic judgments about control of corners. Let the pupil learn how to read them for its actual objective. At seven vacancies consult a second pupil trained on the same objective but given a broader set of sixteen judgments. Both the direct and nonlinear versions improved over using either pupil throughout or reversing the handoff. Keeping the goal fixed while changing how it is evaluated is important here. [Delaying action on the known goal](whole_games.md) was costly.

## An external strategic benchmark

[Earlier results](corner_pair.md) suggested testing the pair against a harder opposition. Give both independent fits a turn against the other school's pair, its fully labeled pupil and a [published weighted piece counter](corner_prior.md). For the counter supply the positive sign on increasing tasks and negative on their opposites. For 12×12 extend the published 8×8 weights inward by repeating those at distance three. Also train a reader from scratch on the single score. Results are mean realized payoff scaled by the bound for each task across the same 14 jobs. A game is played to the end. Open with four random placements.

| Player | 8×8 | 12×12 |
|---|---:|---:|
| Positional counter, supplied direction | −.027 | −.006 |
| Counter, learned direction | −.086 | −.103 |
| Direct paired lead | −.197 | −.192 |
| Direct corner pair | .061 | .044 |
| Direct joint 16 | −.035 | −.035 |
| Direct corner → joint at seven | **.070** | **.053** |
| Direct joint → corner at seven | −.048 | −.052 |
| Counter → direct joint at seven | .030 | .032 |
| Ordinary ReLU corner pair | −.103 | −.143 |
| Low-scale leaky corner pair | .048 | .036 |
| Low-scale leaky joint 16 | .019 | −.028 |
| Low-scale leaky corner → joint at seven | **.070** | **.051** |
| Low-scale leaky joint → corner at seven | −.002 | −.047 |

The direct corner pupil beat the joint one by .096 [.072, .121] and .079 [.057, .101]. Using both at the right time improved over direct corner alone by .009 [.003, .015] and .009 [.006, .011]. The neural handoff gained .021 [.015, .028] and .016 [.011, .020] over its own corner pupil. Alternatively, hand a published rule over to a late joint reader. That helped enough that the neural switch failed to establish an advantage over it on 12×12. Maintaining two trained representations costs more than either school alone. Seven vacancies was a specified boundary at which the training distribution starts to apply. Optimal timing remains open.

**Mechanism and limits.** Standard leaky results here use the low-scale .70 slope. Its corner pair beat its own lead, victory, rotating and joint alternatives, yet the two direct scores often suffice. The advantage over a sign copy of one corner judgment did not clear .015. In contrast, the [single late-move tests](corner_stability.md) distinguish the two. The six newer tasks as a group failed to establish a neural advantage over joint training. On 12×12, for example, the neural pair scored .249 against −.052 for increasing corners, −.029 against .061 for increasing central control, and −.004 against .077 for the corner-penalized lead. The set of useful teachers changes with the mixture served.

[43 of 54 forecasts](../notebook/P7-C005/expert_tests.csv) cleared simultaneous 95% paired Student intervals over 52 independent pairs of schools per board. The other misses in both sizes were noninferiority to direct corner within .025 for both leaky and linear variants and an advantage from switching as soon as one third remained. That earlier switch actually cost .018 and .024. Differences of the two schools' returns include independent openings as well as retraining. The six games per fit, opponent, task and policy are clustered in the school pair. [1,257,984 games](../notebook/P7-C005/expert_games.csv) · [Every job and rival](../notebook/P7-C005/expert_jobs.csv) · [Late choices under both fits](../notebook/P7-C005/expert_choices.csv) · [Signed review](../notebook/P7-C005/assessment.md). The change in magnitude from the first comparison includes both stronger rivals and larger banks. The claimed comparisons hold the design fixed within each panel.
