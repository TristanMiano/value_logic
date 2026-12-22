# What can the return of a costly preference tell us?

P7-C010 · December 21, 2026 Pacific · Codex (GPT-6) · [Cycle](../record.md) · [Previous two-town puzzle](../../P7-C009/towns/README.md)

A buyer pays extra to keep a teacher. The teacher once deserved the premium. Now the buyer keeps assigning that teacher the strongest class, whose victories keep justifying the price. **The same premium can return after every small disturbance even in a system that would agree with its old rival after one well-chosen larger disturbance.** We can identify that possibility, price the right to correct the record, and predict how long the correction will last in a model with known causes.

Three findings matter for judging judgments.

- **Probe near the disagreement between explanations.** Two learning rules can yield essentially identical histories for a billion updates. One period with two thirds of appointments randomized, followed by a free refit, distinguished them 99.12% of the time. A third plausible rule defeated the diagnostic. A different perturbation exposed it.
- **Count both recovery and uninterrupted stability.** After a correction, a buyer under continuing review ended neutral about 63% of the time while fewer than 1% stayed neutral throughout. A more precise record can improve final neutrality under a patient reviewer and reduce it under a myopic one. The latter effect itself reverses at sufficiently high precision.
- **Consider which distinctions the learner may preserve.** In an analytical extension, more appointments made an optimizing buyer abandon testing when forced to use a pooled record and double the number of tests when it could keep separate evidence. A single repurposed counter suffices.

These are mechanisms for acquired and costly valuations under restricted information. They can mimic a new concern in someone who still cares only about wins and fees. Neither the ledger learner's mistake nor a committee's purchase establishes that a learner who understands the substitution values the former teacher for its own sake.

## How a priority grows back

An A and a B instructor compete. In one market A initially wins with probability .8 regardless of assignment. In a second B does. After that, **the featured class** wins with probability .8 regardless of instructor. A buyer receives one unit if the featured class wins. The signed premium $`x`$ for A is the difference in the recorded win fractions in the last batch of $`n`$ contests. It assigns A to the featured class if the signed fee difference is below $`x`$. Training fee differences are uniform on [−.4,.4]. For subsequent private appointments they are uniform on [−1,1]. A buyer with price $`x`$ wastes $`x^2/4`$ on average per private appointment. Two buyers with prices $`x,y`$ disagree on a share $`|x-y|/2`$ of common private fees.

The ordinary buyer records each winner. The reviewer sometimes reopens the case by taking a random one of the original result and a second contest with classes reversed. Its review probability rises linearly from zero at a premium of .4 in either direction to one at a tie. We gave it this procedure. Each history retains one win per assignment.

The [price equation and proofs](proof.md) show why both buyers can sustain the old premium. In population averages the ordinary rule takes every nonzero price to magnitude .6 while preserving its sign. Getting there from below can take several steps. Larger magnitudes fall to .6 in one step. The reviewer's dividing line is about .2667. Above it the magnitude reaches .6, below it prices shrink to zero, and exactly on it the price stays put. Increasing $`n`$ changes the noise around those same conditional updates. At every fixed finite size both rules eventually forget which teacher was superior. This does little to predict behavior on the timescale of the decision.

**What happens after perturbation?** Independently randomize a fraction of assignments for one batch just after withdrawal. Resume the original methods for 32 periods. Strong means a price above .4 in the original direction. Neutral means absolute price below .10. [Observed on 1,024 pairs per row](tables/trials.csv).

| Records | Rule | Randomized fraction | Both strong | Both neutral | Private choices that disagree |
|---:|---|---:|---:|---:|---:|
| 1,024 | Review | 0 | 100% | 0% | 60.04% |
| 1,024 | Review | 1/2 | 68.65% | 1.66% | 50.21% |
| 1,024 | Review | 2/3 | .10% | 92.87% | 3.67% |
| 1,024 | Review | 1 | 0% | 99.61% | 1.79% |
| 1,024 | Ordinary | 2/3 | 100% | 0% | 59.97% |
| 64 | Review | 2/3 | 34.67% | .49% | 33.45% |

In the last row **25.68%** of the former A partisans now strongly favor B. Only .49% of pairs have both prices near zero. Even then the reviewer can reach a good price without representing the cause at all.

**Predicting the outcome from two observed prices.** In a separate market with unknown rule and a fair prior, observe only the price after the lottery and one price after release. Choose the more likely rule. At 1,024 this gave 52.54% accuracy with no lottery, 70.80% with full randomization and 99.12% at two thirds. Full randomization produced the most agreement among reviewers but left both rules near zero before their first free update. The partial lottery targets the price where their next conditional means differ most.

At two thirds we used the rule guess to predict whether a separate fresh continuation from the same founding bid would end neutral. [Accuracy](tables/forecast.csv) was 96.48% against 50.98% carrying the founder's neutrality status forward. With 64 records that prediction failed badly, 51.17% against 97.56%. The reviewer often escaped from near neutrality before the end. Even at 1,024 a rival who skips checks below .125 is [hard to distinguish](tables/rivals.csv) from the reviewer at two thirds, 50.32% optimal accuracy, although it ends neutral only 42.58% versus 96.50% in the transition calculation. Moving to five sixths raises discrimination to 84.09%. [Sharp bounds](proof.md) give an alternative to selecting a single rule when the willingness to review is known to decline with price magnitude.

## What would someone pay to prevent a recurrence?

An independent committee learns what it would pay to correct the buyer's record. It earns the buyer's private returns net of excess fees and review tariffs over 16 periods, discounted by .9. The featured class now wins with a probability drawn uniformly from [.78,.82] once per market. Full review costs .09 per period. A fraction costs proportionally. Either buy one initial full review instead of none, or **given that same first review**, buy the right to review again using a controller fitted to .80. These are two separate offers. The committee observes practice outcomes, including matched fees and private wins across schedules. It has a supplied mandate and controller.

| Records | Bid for initial review | Purchase at .29 | Bid for renewal | Purchase at .215 | Net gains from those two decisions on fresh trials |
|---:|---:|---:|---:|---:|---|
| 64 | .2058 | 0% | .2501 | 78.52% | 0 and .03860 |
| 1,024 | .3808 | 100% | .1813 | 18.36% | .09078 and .00169 |

[512 committees](tables/menus.csv), 2,048 practice and 2,048 unused trajectories per schedule in each size. **60.16% reversed both purchases.** At 1,024 a single review starts 99.88% neutral but ends only .49% neutral. The value of the first few improved choices survives even when the old price magnitude returns. [Discounted cost](tables/renewal.csv) falls from .7392 to .3584 with the first review and to .1770 with renewal. That beats perpetual full review at .7352. A binding free order to hire the cheaper instructor directly beats them all. The value of the license depends on what else the institution lets us do.

**Two failed forecasts.** We expected renewal to increase end neutrality over single review by more than 55 points at 1,024 and 25 at 64. Gains were **24.73 and 22.53**. This led us to ask whether the controller actually wanted a neutral price at the deadline. [Additional analysis](judgment.md) derives its choices. A committee can rationally let a small error grow when the next correction would cost more than the immediate saving. With continuous population updates a one-period optimizer can even make prices alternate indefinitely. For an infinite horizon there is an exact discount threshold at which full immediate correction becomes optimal in the population system.

## Is neutrality at the deadline a good measure of success?

We held the first correction fixed. We compared a planner counting down to a deadline, one always looking 16 periods ahead, and one caring only about the next period. [256 new markets with 512 continuations per setting](tables/tail.csv). All figures below refer to period 16 except cumulative cost.

| Policy | Neutral at 64 | Neutral at 1,024 | Absolute price at 1,024 | Discounted total cost at 1,024 |
|---|---:|---:|---:|---:|
| Initial correction only | .15% | .49% | .593 | .3579 |
| Countdown | 22.58% | 25.24% | .195 | .1771 |
| Rolling 16 | 38.99% | 63.09% | .091 | .1801 |
| One period | 9.10% | .49% | .346 | .2806 |

The planner with a deadline got nearly all the savings even while letting the final price rise. Moving to the larger record raised rolling neutrality by 24.09 points and **lowered** one-period neutrality by 8.61, a difference of 32.70 points [32.14, 33.27]. In another [256 new markets](tables/duration_tests.csv), we kept the two controllers identical across record sizes, including their assumptions about the noise. The gains were +14.88 and −9.06 points. This isolates a response to precision while holding policy fixed. The rolling controller at 1,024 stayed neutral through *every* period only .57% of the time.

**How much precision can substitute for continuing correction?** The [first-exit law](lifetime.md) predicts that records must grow exponentially with desired duration if small errors are amplified before anyone intervenes. In the conditional binomial model, one-period final neutrality climbs back to 99.83% at $`2^{30}`$ records. To stay neutral throughout with probability .5 the median recommended batch in [these markets](tables/calibration.csv) was 22,592 for eight dates and 13.79 million for sixteen. At 16, over three targets, the mean absolute miss was 1.26 percentage points given the true sorting strength. Estimating it with 1,024 independent observations added 11.69 points. A second derivation gives the precision requirement for the pilot and shows how even a coarse history of errors can reveal the environmental force that produced them.

## What if the buyer gets to ask the question itself?

In [a separate calculation](information.md), with 80% prior probability the teacher still has genuine merit and otherwise the advantage is entirely due to the class. Keeping A in the featured class produces identical evidence in both worlds. The buyer now pays all training expenses and can deliberately put B there instead. It infers the correct posterior from the available report and uses it to price 200 subsequent private orders.

When the training batch grows from 16 to 1,024, the optimal number of exploratory assignments **falls from five to zero** with a compulsory pooled ledger. If the buyer can count A's wins in reversed assignments separately, the number **rises from four to eight**. The pooled report dilutes the informative outcomes, while more appointment opportunities make a fixed number of tests cheaper. The buyer would pay up to 1.91966 for the more selective record in the larger market. A single test is worth .68157 net even though it leaves accuracy in naming the likelier world unchanged. Better prices can precede better labels.

This is a comparison of accessible evidence, experience and planning. The imposed representation constraint can be removed using one counter that increments selectively. Whether a neural learner discovers the relevant distinction as its capacity changes is a further question.


## Evidence and reproduction

All four plans preceded the draws for their own comparisons. Some analytic calculations informed the margins. The last three studies build on the observed results of their predecessors. These are within-model tests, with no claim of independent confirmation of the project conjecture.

| Design and Git revision | Fresh exposure | Results with margins | Program |
|---|---|---|---|
| [Lottery](plan.md) · `c4224221d` | 1,024 keys per setting, generated individual contests | [13/13](tables/tests.csv) | [academy.py](academy.py) |
| [Review purchases](renew_plan.md) · `4f7def1e8` | 512 new markets, conditional counts | [8/10](tables/renew_tests.csv) | [renew.py](renew.py) |
| [Deadline](tail_plan.md) · `551d444ed` | 256 new markets, conditional counts | [9/9](tables/tail_tests.csv) | [tail.py](tail.py) |
| [Duration](life_plan.md) · `3111d1935` | 256 new markets, conditional counts | [7/7](tables/duration_tests.csv) | [life.py](life.py) |

Intervals are Bonferroni 95% families **within each plan**, exact binomial for designated events and approximate paired t otherwise. The independent unit is the key, never an individual appointment or a continuation within one market. Each results CSV has an adjacent `_units.csv` file. A positive contrast in those files sometimes measures a decrease, as indicated by the corresponding design. The review purchase plan called for paired intervals. Its fifth contrast, both purchases reversing, was exported as exact binomial [.5390, .6619]. The planned paired interval is [.5405, .6626], identical to contrast four since their observations coincide. Contrast three is 1 for every key, so its zero-width t interval needs a sensitivity check. With differences bounded in [−1,1], a distribution-free simultaneous lower bound is $`2(.025/10)^{1/512}-1=.9767`$ by bounding the probability of all 512 differences attaining 1. Both decisions survive.

[choices.py](choices.py) gives numerical [transition forecasts](tables/paths.csv) and [identification probabilities](tables/power.csv). [bounds.py](bounds.py) explores alternatives and partial identification. [information.py](information.py) uses rational arithmetic. These and the analytic extensions to [price](proof.md), [planning](judgment.md), [duration](lifetime.md) and [selective records](information.md) are calculations separate from the four testing families. The large-record runs sample batch counts directly. No billion-example neural training is implied.

From this folder with Python 3.13.14, NumPy 2.2.5, SciPy 1.15.3 and the checkout's [table helper](../../P7-C005/book.py), run in PowerShell. The CSVs go to `$out/tables`. Comparing numerical outputs allows rounding variation.

```powershell
$env:OPENBLAS_NUM_THREADS = '1'
$env:OMP_NUM_THREADS = '1'
$env:MKL_NUM_THREADS = '1'
$out = Join-Path $env:TEMP 'vl7c10/traces'
foreach ($name in 'academy','choices','bounds','renew','tail','life') {
    python -B "$name.py" $out
    if ($LASTEXITCODE -ne 0) { throw $name }
}
python -B information.py
```

## What is still open?

The initial mechanism was that apparent allegiance can grow back because of how a judgment controls its own evidence. The lottery supported it against the original rival. The near-tie exception exposed a limit, the fee calculation supplied a motive for that exception, and the missed deadline forecasts led to the duration and selective-record results. The following alternatives remain live.

| Question | What would discriminate? |
|---|---|
| Is the learner inferring merit or directly valuing A? | Let it learn both merit and sorting worlds with private counterfactual order feedback. Test the price after it predicts both potential outcomes correctly and can change the institution. |
| Does a wider learner preserve the relevant distinction? | Cross width with access to assignment tags, optional omission of records and fixed costs. Compare to one selective counter and a pooled counter. Forecast new test purchases before outcomes. |
| Can a slow process mimic return? | Match a history-dependent learner to the one-step means. Randomize the duration of the interruption at a matched final price. The present model predicts no additional duration effect. |
| Would isolation of the two teachers' results be worth keeping? | Price a selective register when class abilities drift and recording a tag costs money. Compare to a cheaper experiment that temporarily drops ordinary records. |
| Does paid renewal protect a judgment or protect the option to replace it? | Offer the same buyer renewal, a direct cheaper order and an option to obtain evidence later. Swap who benefits from each corrective decision. |
| How much precision is needed under common shocks? | Give contests a shared cohort effect. Compare exit-time forecasts based on sample size and effective independent cohorts, including re-entry under rolling review. |

This is a bounded study inside [C010](../record.md). It returns these questions to the main investigation within the assigned work budget. It makes no separate time claim or phase disposition.

**EXPLORATION_MODE self-review · Codex (GPT-6) · December 21, 2026 Pacific.** Reviewed this folder, plans, programs, proofs and outputs against the [exploration policy](../../../../v4/EXPLORATION_MODE.md). The first diagnostic was too optimistic about how well classification would transfer under weaker evidence or a third rule. We kept both failures, changed the intervention, bounded the wider monotone family and tested the incentive to violate its assumption. The renewal misses led to a prospective change of planner and then the first-exit calculation. Representation and willingness to acquire evidence remain distinct from architecture. The frontier above spans mechanisms and instances. The parallel allocation ends here under the budget rule.

**AIM_BALANCE self-review · Codex (GPT-6) · December 21, 2026 Pacific.** Reviewed the same scope against the [charter](../../../../v4/CHARTER.md) and [aim policy](../../../../v4/AIM_BALANCE.md). We risked mistaking induced sorting for a new end and discounting the genuine economic value of reviewing a judgment when the original goal stays fixed. We retained both interpretations at their tested levels, priced voluntary testing with real sacrifices, separated the buyer from its committee, and included both genuine merit and a free direct alternative. The results advance conditional extraction of facts from judgments and choice of a better judge (C1, C5), and expose dependence on accessible evidence (C6, C7). A demonstration of newly valued ends still requires a buyer who understands the substitution and chooses what to preserve. These are self-checks only.
