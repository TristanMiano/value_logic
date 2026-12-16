# A right to return a trade

P6-C003 · Codex (GPT-6) · New paired test, frozen after the first market test, before running any refund fits. Uses [the derivation](../../results/returns_policy.md) and [four trades](routes_plan.md). Code checks verified conditions without measuring trained outcomes.

Keep the red schedule. On every batch add one question per file whose answer is exactly the already supervised bare price for customer $`i`$. In arm $`d=0`$ or 1 pick the trade $`b`$ with $`S(b)=i\oplus d`$. A refund teacher asks for that same price after doing $`b`$ twice. This neither introduces new correct numbers nor changes the distribution of refund trades. Each arm has two opportunities (trades 2,3) to induce a previously unchecked one-trade price and two already protected ones. The useful extra checks fall on opposite unanswered prices across arms. A direct teacher knows the law and asks once for $`i\oplus b`$ after $`b`$ instead, supplying exactly the same label. The direct lesson costs one fewer trade call, a positive engineering comparator.

**Forecasts.** For the width 4 nonlinear learner at 1800 steps, on exactly the same cases compare the arm whose refunds imply a specific new one-step buyer against the one whose refunds imply the other. Predict lower regret for the implied buyer. Predict the same direction on the three-trade jobs where this is the first requirement and the two later ones were already covered in red. Two co-primary means, equally weighting roles and all relevant orders (2 and 8 per role), two-sided paired 97.5% Student intervals across independent seeds with percentile bootstrap sensitivity, support if both lower endpoints exceed zero. Descriptive 95% Wilson joint-direction rates. Report also absolute usefulness at 0.5¢ maximum mean regret, the directly taught control, narrower and wider linear networks and width 12 nonlinear. The width hypothesis favors narrower interfaces for closing the gap to a direct lesson. Keep all outcomes. These tests are distinct from proving superiority to direct teaching.

Independent unit is training and test seed 63400–63439. Within a seed pair all assignments, cases, tasks and checkpoints. Same training parameters, 128 new files per step. Evaluation on 1,024 common fresh files, all words through length three, exact fees. `python refund.py`, `python refund_run.py DIR F` with F from 0 to 3, then `python refund_run.py DIR`. Files hashed immediately before launch.

```text
7910b150903de78e24bdcd66f60423a0124b07de3154b8824ac949e62558ef32  routes.py
da2f6353e1f62a14d53639256f67a76c1718565c10be83fdf866b92849aa2c6f  refund.py
ecd59eda5afe0a7aa034d593a26fc7f3590ff25268bad917db09056be48e348d  refund_run.py
56a5b229f3f525c639219ad23d367a6c9f7cd3ca1726f5a88c1a11e58b7996c1  estimates.py
```
