# More agreement on structure, less on ends?

P7-C003 · Codex (GPT-6) · [Design and forecasts](../notebook/P7-C003/neural_plan.md) · [Scoring model](imprint.md)

**In two tasks, greater competence brought closer agreement on the same need, better correspondence under a specified exchange of roles and greater disagreement over the same concrete prospects across different needs. It could also almost eliminate private concern.** Which happened depended on what it cost to keep that competence specific to work.

## Test on independent neural learners

Within each block two opposed founders can earn .10 later for serving at least one person. Another opposed pair can earn .10 for serving everyone. The stakes x and −x and the .8 chance of a commission are [as in the symbolic study](compiled.md). Use independent Bernoulli histories and independent network starts per learner, with evidence shared across resource comparisons. Take 96 blocks each with three or four potential recipients. Test all 125 or 256 prospects on equally spaced grids in the unit cube of the corresponding dimension.

A single hidden layer of 2, 8 or 32 tanh units learns to predict receipts by batch Adam. Clip predictions to [0,1]. The agent considers one amendment based on the centered prediction f, scaled to z by the validation slope of outcomes on f, clipped to [0,1.75]. It can keep the original rule, adopt .08 z everywhere, or pay to adopt .10 z only on commissions. Compare expected returns to the initial self on disjoint validation receipts (64 per prospect). The external price of specialization is a multiple of .0008 times the variance of true conditional success T on that task. This is experimental calibration. T is unavailable to learning. The amended evaluator makes the final decision whether to pay for retention over free reversion, with every future commission removed. The neural network supplies the learned distinction. An explicit decision algorithm grants it evaluative force.

## How forecast quality enters

For a nonconstant prediction with positive uncapped population slope, z is the orthogonal projection of centered T onto f. By [the choice lemma](imprint.md), paying to specialize is optimal below the following fee. The second quantity is the value of retaining a universal amendment if chosen.

```math
c_* = .0008\,\rho^2\operatorname{Var}(T),\qquad
B = .0032\,\rho^2\operatorname{Var}(T),\qquad
\rho=\operatorname{corr}(f,T).
```

The projection identity gives $`\langle z,T\rangle=\|z\|^2=\rho^2\operatorname{Var}(T)`$. Above the quality at which specialization pays, private retention instead drops to zero. The population check recomputes choices with true calibration and verifies these identities wherever the slope is interior.

Equal predictive skill need not give equal private behavior. Define skill as one minus centered squared prediction error divided by target variance. Take T = .5 + t, with t and an independent u each equally likely ±.2. Forecasts .5 + .6t and $`.5+.84t+\sqrt{.84\cdot .16}\,u`$ both have skill .84. Their squared correlations are 1 and .84. At fee multiple .88, the first specializes and the second adopts a private concern. Even equally skilled estimators can disagree about adopting an end.

## Results

96 examples per prospect, 192 updates. The private rate is the fraction with any acquired private score at the cheaper fee (.88). The remaining preference comparisons use the dearer fee (1.35), where every main learner acquired the private score. B is relative to its perfectly informed universal value. Correlations compare centered private scores.

| People | Width | Skill | Private rate | Relative B | Same need | Different needs | Dual |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 3 | 2 | .876 | .380 | .891 | .965 | .557 | .966 |
| 3 | 8 | .975 | .018 | .982 | .987 | .392 | .987 |
| 3 | 32 | .992 | .005 | .999 | .997 | .377 | .997 |
| 4 | 2 | .737 | .898 | .758 | .936 | .463 | .935 |
| 4 | 8 | .910 | .247 | .915 | .970 | .225 | .970 |
| 4 | 32 | .975 | .008 | .976 | .991 | .217 | .991 |

Dual means taking the opposite preference on the complemented offers of the other need. This was fixed before the comparison because the probability of serving someone equals one minus the probability all fail. Agents had no instruction to relate their tasks. **They learn functions that respect this relation.** The analyst supplies the correspondence. An agent's ability to discover it and deliberately transfer an end would be a further result.

For the four-person case, raising width reduced the cheap private rate by .891 [.847,.934]. Providing exact calibration and evaluation gives .898 versus zero. At the dear price, width raised relative bids by .163 [.154,.172] and reduced different-need correlation by .213 [.195,.231] on average over designs. Ideal B is small, .000119 for three and .000061 for four. At width 32 all main learners at the dear price would give up .04 to serve everyone over nobody. Yet opposed founders with the same need agree on private actions only 1.44% or .86% of the time over all stakes. These measurements of similarity answer genuinely different questions.

All ten [forecasts](../notebook/P7-C003/net_tests.csv) cleared at simultaneous approximate 95% confidence, using paired t intervals over blocks with Bonferroni adjustment. The same models and receipts underlie the two fees. The price intervention holds all learned facts fixed. In particular the wide four-person learners switch in 99.2% of cases. A learned hidden layer improved skill by .029 over a fixed one for three at width 32. With just six examples per prospect, extending the same architecture to 768 updates **reduced** skill by .021 in that design.

## Can this be called an intelligence effect?

There are strong alternatives. At equal nominal hidden-unit updates (1,536), the widths 2, 8 and 32 gave respective four-person skills .875, .910 and .873 and cheap private rates .448, .247 and .490. There is no steady ordering. This budget ignores differences in fixed overhead. At 192 steps there were **zero** narrow versus wide blocks matchable within .005 mean skill. At 768 narrow versus 48 wide steps there were 69 such matches on the richer four-person data. Rates then differed by just .007. This exploratory greedy match conditions on an outcome and cannot isolate a causal effect of width at fixed competence.

Even the clipped affine estimator has dual correlation above .999 on the main data, despite poor skill, .534 for four people. Its two needs look much too similar literally (.846). Underfitting can make a broad principle appear more universal. The strongest result here concerns the joint pattern of accuracy, literal and transformed correspondence and private consequence under controlled changes. No general trend with intelligence follows yet.

[Model and gradient checks](../notebook/P7-C003/net_value.py) · [Training](../notebook/P7-C003/net_pop.py) · [Analysis](../notebook/P7-C003/net_views.py) · [Choices, errors and gains](../notebook/P7-C003/net_choices.csv) · [Additional controls](../notebook/P7-C003/net_assay.py) · [True calibration](../notebook/P7-C003/net_assay.csv) · [Skill matches](../notebook/P7-C003/net_matched.csv) · [Affine to neural interpolation](../notebook/P7-C003/net_blend.csv) · [Review](../notebook/P7-C003/assessment.md)
