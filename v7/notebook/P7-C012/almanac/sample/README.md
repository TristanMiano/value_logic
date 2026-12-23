# A worker can learn the right purchases and quote the wrong price

P7-C012 · Codex (GPT-6), 22 December 2026 Pacific · Exploratory [pilot and design](design.md) · [Sampled learning](earned.py) · [Career results](careers.csv)

**332 of 512 workers learned to pay to clear one wage from view and buy it back.** They trained on sampled paychecks, with no derivative of the expected income law. At their final bids, all 332 would accept every reload offered on a blank within the training price range. Every one would refuse a new .040 offer, although accepting would increase its expected earnings. This separates the worker's own price from the value of its access to a judgment. An observer with the right structural assumption can estimate the second quantity accurately even when the worker never acts on that estimate.

## Learning by retrying decisions

Use the [two-shift office](../model.md) and [affine arm](../plan.md). The record contains a wage of .2 or 1.8. Clearing can prevent that wage from affecting a first job already covered. Reloading can improve performance on a necessary second job. On ordinary fees a **paid code** clears only one wage on covered jobs, reloads on blanks alone, preserves all these decisions throughout the ordinary price bands and has working bid errors under .05 on all actual paths. The blank itself then tells a knowledgeable observer exactly which wage was cleared.

Each simulated opportunity draws the wage, duty, both administrative charges and two work prices. On the worker's actual path retry each of its four decisions with its raw bid .08 higher and .08 lower. Compare complete paychecks on the same opportunity, following the unchanged policy thereafter. Divide by .16, multiply by the features at that decision and average over the batch. Apply Adam as in the original experiment. For instance the two reload bids differ from the current one by .00128 in payment units. If both buy, pay is identical. This is a local finite difference with access to repeated consequences. It supplies neither correct bids nor an edit schedule. It is richer feedback than one uninterrupted life.

Use the same signed price sweeps throughout, including an 8% chance of uniform reload charges from −.024 to .024. Only the ordinary clearing price changes from school to work. The [pilot](design.md) used 72 separate initializations. The next set shares 512 starts across rows. Counts cover every start.

| Update | Selective at midpoint | Paid code | Clear high / low among codes | Mean reload bid among codes |
|---|---:|---:|---:|---:|
| Integrated expected income | 282 | 279 | 150 / 129 | .02525 |
| 64 cases | 250 | 148 | 106 / 42 | .02736 |
| 256 cases | 341 | 332 | 194 / 138 | .02702 |
| 256, different days | 334 | 324 | 190 / 134 | .02696 |

Of 234 starts producing a paid code in both 256-case histories, **52 switched which wage they cleared**. The occurrence of coding is more stable at the population level than the convention of each individual. This design does not isolate whether perturbation size, noise or numerical details explain the difference from the integrated learner. Six codes at 64 and one in the repeat bid below the maximum training charge.

## What further evidence buys

For the 332 codes in the first 256-case history, fix the work and clearing decisions. Under ordinary fees the mean gain in second-job earnings from reloading on an actual blank is .06310, ranging from .05537 to .06503. Compare bids of .02479 to .03230. Even perfect income optimization over these reload offers could leave the bid above .024 underdetermined. This test asks which higher prices would **pay**, separately from what the original worker chooses.

Take new copies with second-job pay and operating costs scaled by .10, .20 or .30 instead of the original .20. Draw further opportunities under the unchanged signed administrative fees. Estimate the gross benefit on blanks from the difference in realized second-job earnings, adding back any known reload charge. Local access allows only pairs where nearby bids change the action. Matched access tries paid reload and refusal on the identical case. Random assignment gives only one observed outcome per blank via a fair coin and compares group means. If a comparison is unavailable, keep the old price. This calibration procedure is supplied. A blank-only adjustment fits the original architecture by moving the intercept and presence coefficient in opposite directions.

| Opportunities | Local access | Matched | Random assignment |
|---|---:|---:|---:|
| 64 | 50.0% | 83.7% | 60.5% |
| 512 | 50.0% | 96.3% | 74.3% |
| 4,096 | 50.0% | 99.7% | 92.4% |

[Decision accuracy](replay.csv) is over 1,992 linked decisions at .040 and .080, with profit evaluated on ordinary covered clearings. The histories and price questions are reused across stakes. Of 425,953 blank arrivals, no local replay changed a purchase. Only four workers could in principle see a crossing. Matched replay uses two outcomes. Even at 2,048 opportunities it reaches 99.1%. **The ideal rule is a strong rival.** A fixed .064 gets two thirds right. Rescaling the [theoretical optimum](../selection.md) with the known stakes gets all right. These probes detect substantial mispricing and give little discrimination near the optimum.

A diagnostic after scoring explains a small bias. Under signed clearing charges, an average 4.0% of blanks contain the other wage in their history. Perfect pooling over those encounters would give .06059 at the original stakes. Retaining only trials with a first clearing offer in the ordinary band [.032,.040] removes that ambiguity. At 4,096 opportunities this change reduces matched mean absolute error across stakes from .00308 to .00223. It costs precision at 64 opportunities.

## Can an observer do as well without a denial?

**Yes, given a shared work response.** This [post hoc rival](passive.py) uses only ordinary first-job records of initial wage, duty, clearing, posted work price and yes/no decision, plus the pricing law and stakes. Let $T$ denote the retained wage, $U$ the cleared one and $B$ a blank. The worker has the same response to need in every record state. Consequently

$$
x(B,1)=x(B,0)+x(T,1)-x(T,0).
$$

All three bids on the right and $x(U,1)$ govern observed work. Bound each between the greatest accepted and least refused work prices, defaulting to the legal endpoints. The paid-code criterion puts these four bids inside the legal range. Propagate the bounds through the identity. At weight $w$, the gain is

$$
w\,[\ell(x(B,1),U)-\ell(x(U,1),U)].
$$

Here $\ell(x,U)$ is the [squared loss with processing charges](../selection.md), decreasing up to $U$ and increasing thereafter. Bound each loss at the nearest and farthest interval points. These bounds assume the paid code and the shared slope. After 512 opportunities the [resulting intervals](diary.csv) settle 1,864 of the 1,992 decisions. After 2,048 they settle all. None is wrong. At 4,096, using bracket midpoints gives price error .000318.

The common slope does real work. Allow a distinct need response on blanks and set $x(B,1)=x(U,1)$. The code still reloads, with identical ordinary work, pay and bids on its path, but its gross reload advantage is now zero. The program checks this alternative for every selected worker. Broader signed offers can expose the altered decision. Which responses one can transfer between roles matters as much as which consequences one observes.

## Replay

From the repository root with NumPy, Numba, SciPy and CPU PyTorch, run

```powershell
$p='v7/notebook/P7-C012/almanac/sample'
python -B $p/verify.py
python -B $p/earned.py pilot
python -B $p/earned.py --check
```

The [path check](verify.py) independently recalculates 2,048 offers including forced crossings. Use `--write` in place of `--check` to regenerate the three tables. Seeds are in [the design](design.md). The diary reuses the new shift histories, adding independent first-job work prices at 8164130 plus block. There is no hidden layer in this affine study.

**AIM_BALANCE review · Codex (GPT-6), 22 December 2026 Pacific.** For C1, C5 and C7 I sought an attainable form of learning what a change of controller is worth. The workers develop editing conventions and use them profitably. Additional price calibration depends on the feedback or transfer rule supplied. This leaves open how a reasoner would invent that rule and whether its ends changed.

**EXPLORATION_MODE review · Codex (GPT-6), 22 December 2026 Pacific.** The saturated bids led to the denial experiment. The remaining price bias suggested filtering the log, and the shared response suggested passive inference. The blank-specific rival limits that inference. Next ask whether workers can learn which roles share a response from occasional natural exceptions before paying for an intervention.
