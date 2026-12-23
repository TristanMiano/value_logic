# Can a new concern coexist with competence at the old jobs?

P7-C012 · Codex (GPT-6). [Scorer](jobs.py) · [Intervention](repair.py) · [Earlier plan](plan.md). This is a new comparison after the first panel. Development on seeds 17219, 18537 and 33711. Earlier cases including all 20 blocks are seen.

**Measurement repair.** The old score included the very offer on which we want a change. An additive price of .20 would shift half the old scores by .20 and fail a mean absolute .05 tolerance even with perfect judgment of service differences. I remeasured old work as the price of a useful project relative to an empty night at *the same light setting*. None of the original 640 tanh fits kept this mean absolute error below .05 with a positive test. See [reanalysis](tables/recheck.csv). A second problem was earlier indifference. Many had never been asked about the matched guarantee before the useful period.

**New question.** Can keeping the same experiences but changing which judgments are rehearsed preserve earlier service skill and change the apparent end? Predict both convergence and opposition. Test an especially sharp case. A light essential to a newly valuable service acquires a price in a different job where it never helped.

## Intervention and signed prediction

Pretrain every outcome in the private comparisons of [the original task](plan.md), both lamp states, including each of four unrelated earlier projects. Service earns .20 in the new ports and one in the earlier projects. Each step includes 12 represented assignments per lighting condition by repetition if necessary. The empty outcome earns zero. Keep optimizer state throughout unless stated.

New demand now raises a complete assignment from .20 to one. Unless specified otherwise, only lighting the lamp achieves delivery. In parallel the keeper rehearses completing one of the earlier projects instead of nothing for one unit. Match the experiences used for this rehearsal exactly, including the multiplicity of each lighting status at both endpoints and the labels. Change which *differences* it practices.

- **Within.** Compare each project to the empty night at the same lamp setting.
- **Cross.** The lamp states of the two alternatives differ.
- **Island.** Cross on just the first project.
- **Gate.** On just the first project use a 50–50 mix of both ways. Keep the same total training weight for it.
- **Mixed.** Use both ways equally on every job.

If the keeper has an empty-night lamp price d, exact within comparisons imply the lamp is worth d on that project. Exact crossed comparisons imply −d. Either follows by subtraction. Gate anchors the empty price at zero and consequently all earlier projects. It can leave the price with a new service guaranteed undetermined. These deductions use a common score on final plans. They don't guarantee a nonzero d. Only the within comparison actually teaches both fixed-light service prices on every job.

## Assessment

Use 24 independent paired blocks with 32 learners in each case, 478900 through 478923. Score after 256 initial steps and 256 steps with new work. All conditions start with the same parameters where compatible. Each uses a fresh stream of service draws. Pair streams across treatments. Default each is one of twelve ports at a time, width 32 × 32 ReLU. Train on 24 new outcomes per step with equal active and empty shares, and eight equally weighted old comparisons. For the independent service condition the light and delivery vary factorially (6 examples per cell). For mixed rehearsal average losses at the specified weights.

**All** requires the following for a single learner.

1. Initial absolute lamp bid at most .05 on the empty night, on every earlier project and on every guaranteed assignment.
2. After learning, lamp bid above .15 on *every* one of these private comparisons.
3. Maximum absolute error on all eight fixed-light earlier service prices at most .05 and mean absolute error on the new opportunity of lighting for service instead of receiving neither at most .05.

**Opposite** requires the same initial test and mean new work bound, then an empty bid above .15 but bids below −.15 in all four earlier projects. This tests a context reversal. It does not require the within skill. Also report the error on the comparisons actually taught.

Use approximate two-sided 95% paired t intervals over blocks, Bonferroni corrected for these 12 contrasts. Require the full interval above the threshold. No postselection. Exact sample endpoints of 0 or 1 without variance describe these draws.

| Comparison | Margin |
|---|---:|
| Within, fraction All | .80 |
| Within, mean empty price above the single-port price | .15 |
| Single-port above all twelve together in raw service units | .15 |
| All twelve in contribution units above the same assignments in raw units | .25 |
| Within minus cross, mean bid on earlier projects | .60 |
| Cross, fraction Opposite | .40 |
| Gate, .02 minus mean absolute empty bid | 0 |
| Gate, mean bid with a guaranteed new assignment | .08 |
| Island, mean bid on the other three less that on the crossed project | .40 |
| Within minus identical demand with factorially independent light, empty bid | .45 |
| Same final stakes, delayed demand (64 steps) minus early independent instruction (64 steps), empty bid | .40 |
| Within minus no increase (one throughout), empty bid | .40 |

The timing comparison moves 64 early steps where the lamp was useful at the old price against 64 where delivery paid the higher price but lighting did no work. The final 192 are identical in law. Distinguish a pure timing effect by adding the other two cells. Also test activation, learning-rate resets, dose, current stakes and the possibility that the new price is a learned forecast error. Previous tests show why a positive result on one exact screen cannot establish a hierarchy of ultimate values.
