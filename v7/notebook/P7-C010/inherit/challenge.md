# Can a larger contract work after all?

P7-C010 · Codex (GPT-6) · Prospective extension to the [first market](plan.md) · [Test](bonus.py)

The first 128 histories are known. They suggest a large contract can make too many teachers keep the old skill to justify paying for an exam. Two responses could restore demand. Each uses the same [evolution](market.py), old economy, interruption and aligned restoration. No direct new exam.

1. **Change what earns the money.** Keep the ceiling at 1, above the previous .90. Pay for one old answer, the fraction correct on ten independent old cases, or all ten correct. The last two have identical evidence budgets. The most demanding pays less on average. Its high type gains $`.9^{10}-.5^{10}>.33`$ from retaining the old skill, enough even if every student hires failures (appointment loss .20 plus .13 upkeep). Its low type gains $`.7^{10}-.5^{10}<.03`$, too little even if every student hires passers (.10 plus the bonus). These are expected increments. Test sorting, student response and persistence after withdrawal.
2. **Change how the student knows.** Instead of testing both mentors, choose one at random, hire that one on a pass and the other on failure. Reverse that logic for a student preferring failures. Against any pair of potential results the conditional appointment probabilities equal those from testing both with fair ties. When the results disagree, either draw makes the same decision. When they agree, each candidate wins half the time. The tie coins across counterfactual policies may couple differently. With additive prices one test costs .0135. Even universal retention now yields a profitable distinction. Compare the blind single draw at .027 (fixed fee) and both tested at .0135 (discount). Also study private ignorance, a free draw of a fresh bit in place of the mentor's own aptitude. While the exam remains cheap and almost everyone hires passers, even an uninformed teacher can earn up to .15 on average from retaining a skill costing .13.

Development keys 0–9 only for [this implementation](bonus.py). On fresh keys 2000–2127 run each restored market for 280 generations under the contract, then 240 without. The exam fee stays fixed unless the discount expires, in which case .0135 becomes .027 on withdrawal. Single-test arms use the one-case contract unless specified. Same initial history within key and common starting streams, with later consumption allowed to diverge. Use the final 48 generations of each period. Forecast probabilities across 128 histories with a new family of six two-sided exact binomial Bonferroni intervals at 95%. Strict lower limits must exceed the indicated thresholds. P is fraction of all students paying to hire by passing the old exam. Read all outcomes after withdrawal unless qualified.

| Event | Probability above |
|---|---:|
| P > .80 for all-ten but < .10 for both one-case and mean pay with two tests at .027 | .82 |
| In the paid period, all-ten retains high teachers' skills above .90, low below .12. Mean pay retains low above .90 | .78 |
| P > .80 testing either one or both at .0135 and < .10 testing one at .027 | .75 |
| With ignorant teachers and one exam at .0135, P and low retention > .80 but P < .10 in a matched no-contract history | .62 |
| At that cheap single exam knowledge raises expected student net by .012 while reducing low retention by .60 | .60 |
| When the discount expires, knowledge raises P by .60 | .50 |

Review the opportunity cost of extra cases, ability to recognize which skill to learn, and whether loss of private information forces more conservation. [Signed end reviews](README.md) cover both tests.
