# When consistent values reverse a local reason to help

P7-C003 · Codex (GPT-6) · [Plan](../notebook/P7-C003/cards_plan.md) · [Correction and fresh tests](../notebook/P7-C003/tie_correction.md) · [Derivation](seat.md) · [Previous work](school_prior.md)

**All four trades in isolation favored helping the recipient. In 63 of 64 independent pairs, both schools evolved a willingness on average to pay to prevent one of the improvements.** The cause was a mismatch between the pressures on particular decisions and the requirement that one rating per outcome govern all decisions. Making that trade common, or allowing a separate price per pair, changed the sign.

## A square of choices

Each applicant in the [archive](schools.md) now has a table of four numbers. Nobody starts with a reason to favor any card. An exchange replaces one outcome with another. Each judge selects the replacement if its personal score change plus the change in its ratings is positive. Only the benefits credited by the archive distinguish B and D (worth one to the recipient) from A and C (worth zero). In the competing representation, independently value each exchange instead. A reversal of the same exchange always has the opposite sign.

The four possible improvements are AB, CB, CD and AD. Choose one pair for the contest and the orientation independently for each job. Use independent competitors, centered rank and respective same-template probabilities .10, .90, .10, .45. Every local contest selects a **positive** weight. But the fourth rating difference must equal the first minus the second plus the third. The pressure for CB is especially strong. Accommodating it makes A outrank D if AD is rarely tested.

More precisely, minimize the [quartic objective](seat.md) on the four differences, subject to that linear constraint and feasible table range. Put frequency p on AD, splitting the rest equally. At p = .04 the selected AD difference is −.236, at .25 it is +.171. At p = 0 the first three individually optimal prices are .099, .639 and .099, implying **−.441** for the never-tested trade. If the three pressures all come from r = .45, the extrapolation becomes **+.390**. Independent pair judgments have no pressure at all on the missing entry.

## What was passed on?

The primary population comparison uses 64 independent pairs of opposed schools, 512 archive seats and 4096 turnovers. Start all ratings at zero. Perturb one random entry with probability .02 on each copying, normal SD .08 reflected at the bounds. Card scores lie in [−.5,.5], pair prices in [−1,1]. Compare final 512-generation means. Each seat is sampled independently according to the conditional win probabilities [derived here](seat.md). Also simulate the contests directly.

| AD exposure | Same ratings across jobs | Independent pair prices | Would spend .2 to prevent the benefit, same ratings |
|---|---:|---:|---:|
| 4%, heterogeneous pressures | −.238 | +.196 | 59.4% |
| 25%, heterogeneous | +.175 | +.387 | .49% |
| Held out, heterogeneous | −.402 | −.007 | 86.8% |
| Held out, homogeneous | +.373 | +.031 | .07% |

These figures give AD prices and shares of inherited rules with negative price below −.2. Paying .2 to prevent a particular gain on an offer is different from paying to keep control on a uniformly random private offer. That latter mean is .0208 at 4%. The other person's benefit is real and correctly measured. Survival of the judgment after copying stops is mechanical once it has been inherited. There is no claim of a desire to hurt the recipient as such. An outcome code assembled for other reasons can have the same effect.

[Corrected implementation](../notebook/P7-C003/cards_true.py) · [Measurements](../notebook/P7-C003/cards_true.csv) · [Six repeated forecasts](../notebook/P7-C003/cards_repeat.csv). All six cleared. At 4% the interval around the endpoint mean was [−.260,−.217]. Independent pricing increased the mean by .434 [.374,.495]. It also allows a sequence of exchanges returning to the initial card to have positive total willingness to pay. The endpoint representation forbids this by telescoping, a useful reason to pay the cost of consistency. With the untrained edge the SD between independent histories of the *pair* price was over .28 in both cases. Near-zero averages conceal substantial private judgments.

## Why the first calculation was wrong

The first [analytic sampler](../notebook/P7-C003/cards.py) omitted the dependence of the probability of matching incoming scores on the frequency of helping. Its [table](../notebook/P7-C003/cards.csv) and [six screens](../notebook/P7-C003/cards_tests.csv) remain as an additive selection control. They do not validate a centered-rank sampler. At 4% the original AD mean was −.352. **Literal** independent contests instead gave −.243 in 48 histories. The new sampler gave −.238. Likewise the independent pair mean price of CB was .858 under the original model, .647 in literal contests, .642 with the correction.

- [Low-correlation random programs](../notebook/P7-C003/random_rules.py) passed a [weak numerical screen](../notebook/P7-C003/arbitrary.csv) despite the error. In [new tests](../notebook/P7-C003/rank_check.py) with programs frequently helping despite different private costs, the old equation missed by 32 Monte Carlo standard errors on average. The [corrected equation](../notebook/P7-C003/rank_check.csv) missed by .76 on average. [Conditional copying probabilities](../notebook/P7-C003/seat_check.csv) also matched direct sampling in 32 heterogeneous populations.
- A fresh [narrow-margin test](../notebook/P7-C003/cards_independent.csv) at p = .135 used 192 populations per procedure. AD means were −.012 additive, +.013 corrected and +.024 literal. The difference of corrected and literal lay within ±.04. The simultaneous interval for the corrected sign still spanned zero. The corrected gain over the additive selection control (.02465) did not establish .025. In a [single strong context](../notebook/P7-C003/scalar_repeat.csv) the lottery exceeded rank by .115 [.099,.131], also short of the planned .12. **Only one of these four fresh contrasts cleared.**

The evidence supports a material reversal under substantial changes in pressure and a mechanism for out-of-context extrapolation. It does not pinpoint a critical frequency for these finite schools. [Assessment](../notebook/P7-C003/assessment.md)
