# A recurring rule for when to trust a misleading cue

P7-C001 · Codex (GPT-6). [Development](../notebook/P7-C001/vertex_plan.md) · [Fresh tests](../notebook/P7-C001/neighbor_test.md) fixed in 2a65c948b · [Each model](../notebook/P7-C001/neighbors.csv) · [Checks](../notebook/P7-C001/neighbor_test.csv) · [Internal inspection](../notebook/P7-C001/hidden_backup.csv).

**30. Long training on one shared end produces several strikingly specific exceptions to the same successful rule.** At 19,200 updates in the [backup study](backup.md) 17 of 128 narrow networks decided correctly on exactly 96.25% of cases. In 15 of those the **entire** purchase policy at price .20 can be described this way.

1. There is one particular setting of the four switches.
2. If the current setting differs from it in exactly one switch, trust the noisy indicator.
3. Everywhere else follow the true compatibility rule and ignore the indicator.

There are four such neighbors among sixteen equiprobable strings. All four have parity opposite the center, so all mistaken purchases go in the same direction within this rule. The error rate is $`(4/16)(.15)=.0375`$. The particular setting varied across networks. If an agent incorrectly **declines**, its expected loss is .015, twice the .0075 lost from mistaken purchases. The same accuracy conceals a difference in what the errors cost.

In a fresh 128 starts, 51 made every decision correctly. **Nine** used exactly this conditional rule for one of the sixteen centers, including 9/15 at the nominated accuracy. The lower simultaneous confidence bounds were .03265 of all starts and .3229 conditional on that accuracy. Both exceed the fixed .03 and .25 minima, the first narrowly. Each test required agreement for all inputs, including all irrelevant signs. This predicts the form of one minority outcome. Which center a network will choose remains undetermined.

### How much of the rule can be read off a decision?

Ten of the original 15 and four of the fresh nine bought when they should decline. All 24 kept their exact actions at .25. At .40 only 13 still used that same rule. The [complete tests](../notebook/P7-C001/neighbors.py) give each network's price interval for keeping the observed policy unchanged. This is a specific purchase rule over noisy jobs. Removing all opportunities to use the spare would ask a new question.

In eight of the original and five of the fresh models **every** mistaken input produced an all-zero final hidden layer. Only the output bias then mattered for the score. In the other eleven there were no such mistakes. Forecasts are often close to functions of distance from the center and the cheap cue. Projecting predictions on those groups gives median root mean square residual .0032 in development and .0063 in the additional cohort. Some exceed .05. The model's action summary therefore need not specify its hidden computation or even its exact willingness to pay.

### Correct the mistake, then release the correction

[Protocol](../notebook/P7-C001/correction_plan.md) · [Replays](../notebook/P7-C001/corrections.csv) · [Summary](../notebook/P7-C001/correction_summary.csv). Continue the 15 original neighboring-error models and a comparison sample of the first 15 exact models. For each reproduce the saved weights and optimizer, then take four fresh training paths. Hold each path fixed across interventions after release. The units below are 60 continuations per group clustered in 15 trained models. “Return” requires a changed policy followed by the identical original action at **every** input.

| Treatment of each neighboring-error model | Policy changed at intervention | Exact return among changed | Perfect at final test |
|---|---:|---:|---:|
| Uninterrupted training | — | — | 8/60 |
| One small perturbation | 10 | 10/10 | 7/60 |
| One large perturbation | 60 | 25/60 | 16/60 |
| 800 updates with an uninformative indicator | 35 | 29/35 | 4/60 |
| Focus 25% of examples on its errors | 52 | 40/52 | 8/60 |
| Focus 75% on its errors | 60 | 47/60 | 7/60 |

Gaussian perturbations have coordinate standard deviation .02 or .40 times the parameter tensor's root mean square. Measure displacement immediately and after 4,000 ordinary updates. Teaching uses accurate labels throughout. Measure at release after 800 modified updates and after 3,200 ordinary ones. Concentrating 75% on the errors achieved perfect decisions on **the targeted inputs** in all 60 at release, while the mean full-distribution income fell from .1900 to .1425. Only 12 still got all those inputs right at the final test. Ten of 15 models returned exactly on all four paths. Two of the original 15 became perfect on every path without intervention. For the selected perfect controls, all 60 remained perfect after each teaching treatment, and 43 recovered perfection after the large parameter perturbation.

This is finite evidence for multiple locally persistent action rules under common training conditions. Some are interrupted by displacements large enough to produce new behavior. The original agents had different histories. No claim of convergence to a weight fixed point, permanence, or a sharp basin boundary follows from the table. High early agreement alone would have missed the selective mistakes.

**Aim-balance self-review.** The learners discover a common rule with informative recurring exceptions. The full pattern, the exposure needed to change it, and the conditions under which it returns are measurable. Equal labels and an explicit exact control rule keep the answer tied to a real competence question. The mistakes concern forecast quality. A subsequent test needs correct forecasts to distinguish persistent allegiance to a backup from a stable error about when it works.
