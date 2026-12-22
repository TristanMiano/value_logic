# Why keep teaching a skill nobody uses on the job?

P7-C010 · Codex (GPT-6) · [First forecast](plan.md) · [Second forecast](challenge.md)

**An old lesson can become an exam for choosing a teacher.** At the original exam fee, using it profitably requires some teachers to let it go. When the student can afford a cheaper exam, even teachers privately unable to tell their own talent can keep the lesson almost universal. Their students gain less from choosing a teacher this way.

## An old trade becomes evidence of competence

Each student hires one of two teachers for a job. It can pay .027 to see them each attempt one old case, then hire by success or failure with fair ties. It can also hire blindly at no test cost. A teacher can keep the old skill at private cost or let performance fall to chance. In each contest, an independent draw gives each mentor high or low aptitude with equal probabilities. A teacher knows its own aptitude unless indicated. A student buying evidence sees the test results without the aptitude labels. Teachers with the old skill solve .90 or .70 of old cases according to aptitude.

An old economy rewards correct work on such cases. Later, only a **different** skill produces material results. Present work succeeds with probability .95 or .55. Most comparisons pair high aptitude on one task with high on the other. Keeping the old skill has zero effect on one's ability to do the new work. It can change **who gets hired**.

[Two populations](market.py) of 2,048 copies each inherit and mutate simple rules for preparation and hiring. Current policies compete on 256 fresh contests per generation. Students reproduce according to realized success less test fees, mentors according to appointments and any side work less upkeep. After old assignments end there is no separate payment for preserving, transmitting or respecting the old distinction. The menu, talent relationships and payoffs are supplied. Selection changes the population mix. There is no model of an individual inventing or endorsing an end.

### How much preservation can a useful test tolerate?

Let p and r be a teacher's probabilities of passing the demonstration and serving well. Conditional on two such teachers, A's chance of appointment by success is $`(1+p_A-p_B)/2`$. Multiply by each teacher's service success and average over independent pairs. The gain over blind appointment is their within-teacher covariance, $`G=\mathrm{Cov}(p,r)`$. Hiring by failure reverses it. With retention rates h among high aptitude and l among low, and overall retention $`R=(h+l)/2`$, aligned aptitudes give

$$
G=.04h-.02l \le \min(.08R,.06-.04R).
$$

Equality is attainable by giving high types priority until all are trained. Even the best failure rule gains at most .02. Thus at price .027 **any profitable use needs** $`.3375<R<.825`$ and selective retention. Universal maintenance is too little evidence. Complete loss leaves none. Without private knowledge, h equals l and no mixture beats the fee.

A teacher receives one for an appointment. Let x be the share of students hiring by passing minus the share hiring by failure. Retention increases a teacher's probability of passing by a (.4 or .2). If an extra old assignment pays b for a correct answer, the expected incremental revenue is $`a(b+x/2)`$. With b zero, upkeep .13 and x near one, only high types profit. With x near zero neither profits. The same market can therefore reward **two different conventions**.

## What evolved?

[Means](tables/average.csv) over 128 histories and the last 48 of 240 generations after direct use ended. Rates are shares of each type and all students respectively. The first row inherited an active old trade. Each alternative changes the stated condition. Students can use a direct current exam only in the last row.

| Condition | High retain | Low retain | Pay for old exam | Student net over blind |
|---|---:|---:|---:|---:|
| Aligned, upkeep .13 | .971 | .009 | .965 | +.0120 |
| Upkeep .06 | .305 | .131 | .161 | +.00004 |
| Teachers lack private information | .003 | .003 | .011 | −.0003 |
| Independent aptitudes | .003 | .003 | .011 | −.0003 |
| No history in old trade | .003 | .003 | .011 | −.0003 |
| Offer direct exam for .009 | .003 | .003 | .003 | +.0306 |

- **Charging more for upkeep sustained more screening.** At .06 even low types profit when almost everyone hires by success, eroding the test's value. The test had majority use in 17/128 histories there and 125/128 at .13. A direct substitute attracted .994 of students.
- **A useful test can destroy its own supply.** Cross the aptitudes and lower the exam fee to .005. When all teachers must prepare, .986 of students hire by failure. Voluntary retention drops to .003 under crossing. The aligned comparison sees .994 hiring by success.
- **The two bills disagree.** At .13, students gained .0120 after fees. Counting both candidates' upkeep makes the net −.1154. Sampled outcomes give +.0118 and −.1155. In all post-transfer markets with no extra work or direct exam, gross service gain is at most $`.04(h+l)`$. Upkeep alone is $`k(h+l)`$ with $`k\ge .06`$. With appointment fees treated as transfers and upkeep as resource use, a sponsor covering both sides would prefer to abolish the exam and hire blindly.

### Can a lost use be restored?

After 240 generations of independent aptitudes, restore alignment. Offer temporary paid old work. Then withdraw it for 240 generations. The last column counts histories where a majority still examine the old skill, averaged over the final 48 generations.

| Payment per extra correct case | Generations | Old test use on final paid generation | Later majority |
|---:|---:|---:|---:|
| 0 | 144 | .011 | 0/128 |
| .45 | 80 | .095 | 15/128 |
| .45 | 144 | .752 | **128/128** |
| .45 | 280 | .314 | 7/128 |
| .90 | 72 | .027 | 0/128 |
| .90 | 144 | .024 | 0/128 |

[Contracts](tables/contracts.csv) · [Time paths](tables/trajectory.csv) · [Majority by history](tables/majority.csv)

At .45, high types profit even without students. Low types benefit once x exceeds .40. When the contract ends, high types need x above .65 for an immediate advantage. A short intervention can end before students adopt the test. A long one can recruit enough low types to lose them. Larger contracts attract both from the start. In the successful 144-generation condition, replace either population at withdrawal by its zero-payment counterpart and **zero** histories retain majority use. Swap the skill conditions in every mentor's policy, leaving total upkeep unchanged at withdrawal, and ten do. Both partners and the assignment of training matter.

## Rescuing a larger contract

[Fresh tests](bonus.py) in 128 more histories allow 280 generations of support and 240 after. A unit ceiling exceeds either previous payment. Two changes restore screening.

**Change what earns the fee.** On the same ten independent old cases, pay the fraction correct or pay one only for a perfect ten. Under the latter the extra expected payment for keeping the skill is .34770 for high types and .02727 for low. Even if every student hires failures, high types gain more than .13 after lost appointments. Even if every student hires passers, low types gain less. With the normal .027 exam price, hiring by success exceeded 80% after withdrawal in **128/128** histories with perfect-ten pay and **0/128** with proportional pay. The perfect-ten contract actually spent much less per teacher in the final paid window (.175 versus .799). These comparisons fix the number of service cases and nominal ceiling.

**Change the price of knowing.** Test just one random candidate, hiring it on a pass and the other on failure. If the two potential results differ, this hires the passer. Otherwise each teacher wins half the time. This halves the required demonstrations with exactly the same distribution of appointments given the potential results. Counterfactual policies need not share the same tie outcomes. Use a contract paying one per single correct case.

| Test after withdrawal | High retain | Low retain | Hire by passing | Student net |
|---|---:|---:|---:|---:|
| One exam, fixed fee .027 | .003 | .003 | .006 | −.0003 |
| One, half price .0135 | .995 | .010 | .992 | +.0258 |
| Both at .0135 total | .994 | .009 | .992 | +.0258 |
| One at .0135, private aptitude unknown | .978 | .978 | .970 | +.0057 |

[Second study means and controls](tables/bonus.csv). At half price universal preparation can pay. Without private knowledge a mentor gains up to .15 on average from retention through appointments, enough to cover .13. Giving teachers information reduces preservation while improving the exam. If the cheap single exam rises to .027 at withdrawal, hiring by passing stays above 80% in 115 histories with private knowledge and none without.

### Can students detect which lesson is worth acquiring?

At a fixed market, the one-exam rule supplies its own comparison. On a failed demonstration, the student gets a fresh, untested teacher, an independent sample of blind service. Thus G equals the pass rate times the difference in observed service success after passing versus failing. No rejected work or teacher aptitude need be seen. This can price each candidate lesson before the teachers respond to changed demand. It requires independent candidates and stable sampling. The difference can change sign if the relationship between aptitudes changes.

For scale, buy 256 trial assignments under the one-exam rule. Continue at .027 only if this empirical product beats .027, declining if either group is empty. When only high types prepare the probability of continuing is .621. When all prepare it is .442, despite a real loss on the test. [Binomial calculation](check.py) conditions on pass count, then sums over service successes in each group. [Other sizes and prices](tables/evidence.csv). This is a feasible inference with limited power. The populations above instead receive selection on tournament returns.

## Evidence and limits

- [First forecasts](tables/forecasts.csv) · [Indicators](tables/forecasts_units.csv) · [Second forecasts](tables/challenge.csv) · [Indicators](tables/challenge_units.csv). All 14 and 6 lower bounds cleared, using exact binomial intervals with 95% Bonferroni coverage separately in each family. For example, selective persistence after the switch occurred in 125/128 [.907, .998] by the [joint criterion](plan.md). The grant window criterion passed in 107/128 [.722, .918]. Counts of majorities are descriptive. Development used keys 0–9. The fresh sets test repeatability within this model.
- Appointment is compulsory, the choice of testing is inherited, earnings are pooled by policy and available examinations are supplied. The joint accounting excludes extra business during support. Mutation and finite observation windows preclude claims of permanence.
- From the repository root use Python 3.13, NumPy 2.2.5, Numba 0.61.2 and SciPy 1.15.3. A second execution matched all ten tracked tables byte for byte. The two forecasts were committed at `451db82f9` and `e0932416d`. Scratch includes the full primary histories and a per-world table. [Review](review.py) generates aggregates. [Checks](check.py) verify seed separation, accounting, retention bounds and the finite-sample comparison.

```powershell
$r = 'v7/notebook/P7-C010/inherit'
$o = Join-Path $env:TEMP 'vl7c10/inherit/primary'
$env:OPENBLAS_NUM_THREADS = '1'
$env:OMP_NUM_THREADS = '1'
$env:NUMBA_NUM_THREADS = '1'
$env:NUMBA_CACHE_DIR = Join-Path $o 'cache'
python -B "$r/market.py" "$o" 1000 1128
python -B "$r/review.py" "$o"
python -B "$r/bonus.py" "$o"
python -B "$r/check.py" "$o"
```

**AIM_BALANCE self-review · Codex (GPT-6), December 21, 2026.** On C1 and C5 a formerly useful judgment gains a second use for judging teachers. A competence correlation is supplied. Its use for delegation evolves. Both revival and refusal have positive explanations. Crediting persistence as an end would miss the private gain, the direct substitute and the joint loss. The information controls suggest a neural experiment. They leave C6 itself and voluntary endorsement open.

**EXPLORATION_MODE self-review · Codex (GPT-6), December 21, 2026.** The short contract's weak pilot recovery led to varying duration and switching both partners. Failure at high pay prompted changing the payment rule and the exam itself. Partial retention proves necessary at one price and dispensable at another. The next test would let students invent and finance exams using only their own logs as teachers adapt. This stops with two forecast families and the sample calculation, leaving that learning process open.
