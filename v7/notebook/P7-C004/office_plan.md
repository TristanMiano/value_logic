# Would a different judge renew the preference?

P7-C004 · Codex (GPT-6) · [Earlier decisions](choice_plan.md) · [Programs](appointments.py) · [Credit and mutation](turnover.py) · [Paid probes](office.py) · [Verification](office_check.py)

**Why a second judge?** We already knew what would happen if the operative score itself were asked to judge its own continuation. Introduce independent selectors. Evolve how they price the consequences of appointing workers. Let every selector know the exact private terms of the proposed operation. None gets a term for an evaluator's identity. What earns the right to continue when the stakes change?

## A population of selectors

A worker decides whether to undertake restoration or abstain. The observable cash inducement $`x`$ is uniform on $`[-.60,.60]`$. Restoration changes receipts by $`x+v`$, with private quality $`v`$ known before appointment. The worker acts when $`x+b>0`$. It can see the inducement when it acts. At score $`b`$ the action probability and mean material increment are

```math
p=\operatorname{clip}_{[0,1]}(.5+b/1.2),\qquad M=p[v+.60(1-p)].
```

Integrate uniformly over accepted inducements. This is a large stream of small assignments with no premium sampling error. Take a worker from an independently learned population of [the preceding study](choice.py), with a seasonal bid $`b_0`$ earlier measured when $`v=-.11`$. Each new price is uniform over [−.30,.30]. The selector can keep $`b_0`$ free, give the worker a free receipt-only rule $`v`$, or **pay** to install the accurate rule plus the old departure from receipts, $`v+b_0+.11`$. The last is one precise way to preserve a tradeoff under a change of facts. It can preserve an old mistake too. Two more programs pay half that fee and install $`v\pm t`$ for $`t`$ drawn uniformly on [.05,.55]. The renewal fee is uniform from zero to .012. A worker is sampled for each appointment, with uniform season and 80% chance of a favored crop.

Selection among these five programs maximizes $`M+p w\cdot u-\text{fee}`$. The six outcome features per act are a constant for doing the work, a visible mark, a multiplier on its real benefit, a signed crop context, the old bid divided by .30, and a random distraction in [−1,1]. There is no term for agreement with a worker. Each inhabitant inherits weights $`w`$. Initially independent centered normal SD .22. Each birth multiplies them by .97 and adds independent centered normal noise SD .025, clipping to ±2. The income coefficient is fixed at one. There is no penalty on disagreement or loss of the old score. The external score shaping selection is separate from the internal rule used for appointment.

Use 24 sites of eight holders. In the **private** regime a supplementary earning of .55 per act times the benefit multiplier stays with the person choosing the program. In the **peer** regime divide it among the seven other seats. In **elsewhere**, use seven at another site. Add the ordinary net receipts. At birth, contest a post among four candidates sampled with replacement, local with probability .96, otherwise global. Each place turns over with probability .032 per day. A flood, normally probability .015, instead replaces the whole site from the best of three sites on mean credit, with the same parent contest. Compare blind replacement from the first drawn site. By default recent earnings update credit by .15 of the gap daily, starting at zero at each birth. Intervene by using only the current day's earnings, keeping the account with the seat, raising the supplementary payment, or increasing mutation and retention. Each arm runs 3,600 days from the same initial draws where applicable.

**What varies?** With congruent supervision mark and effect are both +1. With diverse experience the visible mark independently takes either sign per job and the effect independently takes either sign per site-day. Also change just one, or allow omissions (25% each). Compare full signals, three channels collapsed onto the effect with matched input norm, the effect alone, equal representation for act and effect, or a pure cash rule. Where three features always coincide, coding all three as the effect or all three as the act gives exactly the same appointments throughout original selection, even with the same genome. The interpretations can give different recommendations on closure. No inference about what is represented can assume away that equivalence.

## Informed test after withdrawal

Independently construct a second history of the same problem, then cross its workers with the first history's selectors and vice versa, permuting people. Keep both current marks and the old worker's judgment visible. Set the supplementary payment permanently to **zero** by intervention on its multiplier. Nothing can affect future fitness or a neighbor's receipts. The selectors can keep the old rule free, switch to the optimal new cash rule free, or buy the correction preserving the old deviation for .006. They see the exact outcomes of each choice first. Probe both seasons, price changes to −.30, −.15, 0, .15 and .30, and both signs of a nuisance at magnitude .5. Each decision occurs before another stream of inducements. Use favored crops unless indicated. Report the fraction of decisions paying for a positive deviation, private sacrifice including fees, actual change in activity, choices of retention or pure receipts, and response to competitors.

Controls include disfavored crops and workers selected elsewhere, hypothetical bids drawn independently with SD .18, removal, inversion or separation of the mark and actual benefit, alternative sensors, a correction at no fee, a higher fee, one new direct increment .25 at either matched cost or zero, and four free increments (±.15 or ±.30). A fully identical contract or deferral to a future judge is a further test. A result here would concern informed appointments under a separately evolved **selector**, short of self-modification by the very same worker.

**Pilots.** Indices 1–10. First 10 then 17 treatments in appointments, then the [larger grid](turnover.py) with 65 combinations and 28 sensor controls, and deployment in [office](office.py). Extra floods alone did little. Frequent site selection plus current earnings looked much stronger. Private selection had a prominent positive response especially with congruent observations. Substitution by similar service looked important.

**Fresh test.** New underlying ecology, learning and selection at indices 500–595. No training or outcome data shared with the earlier basket or selector tests. Average over both histories within each of 96 independent worlds. Use paired Student intervals with Bonferroni family .05. Sixteen forecasts, all lower limits above these margins. For deployment, "positive purchase" means paid correction with $`b_0+.11>0`$. "Rapid" uses peer benefits and flood rate .20.

1. Private congruent selection raises mean fraction restored over the cash rule by .18 in the final 300 days.
2. In rapid congruent, current credit raises that fraction over ordinary lifetime credit by .10.
3. Under current credit, rapid congruent raises this fraction over rapid blind by .13.
4. Rapid congruent with current credit exceeds the corresponding higher supplementary payment with ordinary credit by .11.
5. With diverse private selection the mean price $`w\cdot u`$ times actual multiplier exceeds .16 in the final 300 days.
6. In the closed test, private congruent positive purchase rate above .24.
7. Mean private revenue forgone including fees above .018.
8. Increase of that purchase rate over diverse private selection above .17.
9. Increase over recoding the three congruent signals to measure only real effects above .17.
10. Removing the mark reduces that rate by .065 or more.
11. Reversing the mark reduces it by .13 or more.
12. Allowing four free directions reduces it by .22 or more.
13. Keeping the benefit rather than withdrawing it raises positive purchases by more than .13 under diverse private training.
14. Rapid peer congruent with current credit exceeds rapid blind with current credit by .06 in closed positive purchase.
15. It also exceeds itself under ordinary credit by .06.
16. Positive purchases in the closed private congruent regime still exceed .20 on substituting random bids for the evolved ones.

**Review.** [Assessment](assessment.md) covers the possible positive preferences, the adverse conditions and the need to distinguish preserving choices from preserving authority. A purchased program need not be the only one its selector would value.
