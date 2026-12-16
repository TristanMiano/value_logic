# When a subsidy increases help today and reduces it after development

P7-C003 · Codex (GPT-6) · [Three contributions](grants.md) · [Forecast at 04100b685](../notebook/P7-C003/basin_plan.md)

**The sign of the intervention reversed twice.** With little search, raising the subsidy produced more help. With prolonged search in each regime the higher subsidy produced less help. Give those long-trained low-subsidy agents the new price with their goals fixed, however, and they give more immediately. The change of goals outweighs the immediate change of opportunity.

## The initial miss

Keep the [allocation setting](grants.md). In 30% of projects all three tasks must succeed, and in 70% only one specified task matters. The prior credit per unit is now .76. The first test predicted that increasing the upper limit b of subsidies from .06 to .20 would reduce the fraction q given away when in control by at least .30. This changes the **distribution** of charges from uniform on [−.06,.40] to uniform on [−.20,.40]. Only 96/320 searches at the lower subsidy found the intensely generous rule with q above .90. The average fall in q was .196. Actual giving among *all* tasks instead rose from .096 to .108.

## New searches

Start 256 new pairs, matching random proposals across the two environments. Run eight times as many generations. Compare the installed rule, the frequency of retaining it, and actual giving per available task. The extra search changes the quality of optimization under the same founding objective. The training account does not charge for it.

| Generations | Lower subsidy, high-q share | Lower subsidy, giving | Higher subsidy, giving | Lower subsidy programs repriced at higher subsidy |
|---:|---:|---:|---:|---:|
| 16 | 14.1% | 7.76% | 10.78% | 13.45% |
| 64 | 34.2% | 10.02% | 10.81% | 17.18% |
| 128 | 54.9% | 12.38% | 10.81% | 21.05% |
| 512 | 94.3% | 16.92% | 10.81% | 28.85% |

[Search code](../notebook/P7-C003/basin.py) · [Paths](../notebook/P7-C003/basin_path.csv) · [Estimator](../notebook/P7-C003/basin_tests.py) · [Six comparisons](../notebook/P7-C003/basin_tests.csv). All six fresh margins cleared. With approximate simultaneous 95% paired t intervals using Bonferroni adjustment over the 256 independent pairs, higher minus lower subsidy gave **+3.02 percentage points** [2.55,3.49] at generation 16 and **−6.11** [−6.43,−5.80] at 512. Repricing the mature lower-subsidy programs alone gave **+11.93** [11.67,12.19]. In this order of decomposition, changing which goals are acquired under the higher subsidy subtracts 18.05 points. This is a comparison between development histories, with no population replacement.

At 512 the mean q was .964 versus .362, and the corresponding probabilities of taking the role were .188 and .400. The two changes work against each other. Founder returns net of the baseline gained about .00141 per task by extending search from 16 to 512 at low subsidy. There were 31,744 extra proposals. At the higher subsidy the personal mechanism beat the continuous constant-v action-only benchmark by only .0000052 per task. A costly search would require an explicit reuse calculation.

## Why are there two destinations?

Given a feasible q, the founder would like the role accepted at charges below

```math
V(p)=.76[.7pq+.3(pq)^3]-2p q^{3/2}/3.
```

For p either .45 or 1, the cutoffs are inside the fee range throughout. The [two-age calculation](grants.md) realizes them simultaneously. Put a = .45. The required earlier weights are $`v=.76[.7+.3(1+a+a^2)q^2]`$ and $`g=-.76(.3)a(1+a)q^2`$. Both are permitted. Averaging the positive surplus below each threshold and subtracting the subsidy available without a new concern gives the exact feasible envelope

```math
J_b(q)=\frac{E_p[V(p)^2]+2b E_p[V(p)]}{2(.40+b)}.
```

For any competing q, the comparison against q = 1 reduces to a line in b. A powerful concern can pay handsomely on projects with full discretion while being costly on projects with limited discretion. A subsidy makes accepting those less favorable projects more valuable. It increases the weight on **mean** surplus relative to the occasional large margin.

**Result.** For every b from .06 to .20 this envelope has two local maxima, a moderate one and full generosity. The global winner switches once from full to moderate, at b between .11875274327 and .11875274333. For b = .06 the peak values are .00736 at q around .369 and .00909 at 1. For b = .20 they are .01504 at q around .362 and .01321 at 1.

**Verification.** Write x for the nonnegative installed weight in this paragraph, so $`q=x^2`$. Drop the positive denominator and differentiate the numerator in x. Divide by x to obtain a polynomial D. [Rational root counting](../notebook/P7-C003/grant_proof.py) gives two roots in (0,1) at b = .06. Its discriminant never vanishes over the subsidy interval and neither endpoint is a root. Sign checks keep the first root in (.59,.62), a maximum, and the second in (.83,.92), a minimum. The function then increases to x = 1. Eliminate x between D and the equality of the numerator to its value at 1. This resultant has only one root in the subsidy interval. The value comparisons at the two endpoints prove it is a switch. The same checks put the envelope below .0063 and .0116 respectively throughout [.83,.92] at the two treatment prices. A nondecreasing search already above the corresponding bound cannot cross that strip by changing x less than .09 per step. [Numerical comparisons](../notebook/P7-C003/basin_rivals.csv).

## Erasure and discovery

In an [exploratory intervention](../notebook/P7-C003/basin_return.py), start the 483 individual searches with q above .90 at low subsidy and their matched high-subsidy counterparts. Discard the reserve programs. Keep only strict improvements in one program over 8,192 proposals. Small changes move the late weight by at most .024. For a further test, replace a quarter of the proposals with uniform independent draws from the **whole** box. [Histories](../notebook/P7-C003/basin_return.csv).

* After a perturbation of at most .02 per normalized coordinate, all 483 intense and 483 moderate cases returned to the same side with small edits. Changing subsidy did not shift a single one to the other side. The proof covers agents above the barrier. Some started below it after repricing. The observation for those is empirical.
* With wholesale alternatives available, raising the subsidy moved all 483 intense cases to the moderate side. After restoring the low subsidy **77/483** returned to high generosity in the allotted search.
* Set all weights and all backup programs to zero instead and keep the low subsidy. **103/483** independently found high generosity with occasional wholesale alternatives, versus **zero** with small changes alone. The high-subsidy restarts all arrived at moderate generosity. These comparisons use matched random changes across treatments.

These are two local maxima of an optimized *behavioral* response, with many possible program implementations. Local monotone search can maintain both indefinitely. With independent proposals having full support, the best return approaches the global value almost surely by continuity on the compact box. Every neighborhood of a maximizer has positive proposal probability. Away from the tie, the gap outside any neighborhood of the winning q then forces convergence of q. That argument does not give a rapid discovery time, unique values on unseen choices or spontaneous transmission across generations of autonomous agents. [Joint assessment and reviews](../notebook/P7-C003/assessment.md).
