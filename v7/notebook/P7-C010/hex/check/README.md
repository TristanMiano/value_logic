# How much influence must pupils have to hire a less experienced judge?

P7-C010 · Codex (GPT-6), December 21, 2026 · Internal computational review · [Game](../practice.md) · [Hiring experiment](../ties.md)

**Two pupils who both value future opportunities can disagree on when their teacher should stop training.** For instance, after an initial Hex move a buyer can value choosing the next site personally over delegating it at random. Another can value having a backup if the best site is lost. On 25 by 25 both are buying options. The first gains .0673 from letting the conventional teacher mature before reading its score. The second loses .1695. Give the teacher equal weight on playing well itself, and the mature school leads by .1127 for the first client but trails by .0057 for the second. Last-layer access favors maturity for both. These are exploratory means. The narrow second margin may be fragile.

## Whose judgment determines when to stop?

Compare the **same** width-112 conventional player at 128 and 1,536 updates. Let O be the mature minus early gain on its own game, and S and H the corresponding gains for pupils using reported scores or the final hidden layer. All three use fractions of attainable improvement over a uniform move. With pupil weight w, the net advantage of maturity under score access is $`(1-w)O+wS`$. When O is positive and S negative, pupils need more than $`O/(O-S)`$ of the weight to hire the earlier teacher. Use H in place of S to price hidden access. Charges for training, access and storage are zero in this comparison.

| Endgames and [clients](../rights.md) | O | S | H | Pupil weight at score parity | Early for scores, mature for hidden at half weight |
|---|---:|---:|---:|---:|---:|
| 13 by 13, original | .1030 | −.3388 | .0273 | .2332 | 120/128 |
| 13 by 13, new | .1030 | −.0365 | .1147 | .7386 | 22/128 |
| 25 by 25, original | .1581 | −.2129 | .0507 | .4261 | 90/128 |
| 25 by 25, new | .1581 | −.0211 | .1155 | .8823 | 4/128 |

Parity compares aggregate means. The counts instead compare each school's two alternatives on that board distribution, using realized performance. The opposite reversal occurred zero times. Schools share test cases in pairs, giving 64 independent blocks. The larger game tests the **same fitted schools** on new positions with 13 open sites, following development on smaller boards.

At half weight, let f be the fraction of pupil demand shifted to new clients. On 25 by 25 the average score comparison changes sign at $`f=-(O+S_{old})/(S_{new}-S_{old})=.2858`$. Omitting one block at a time yields .2751–.3031. This is a sensitivity range. The corresponding threshold on 13 by 13 is .7798. Giving all 15 original jobs equal weights instead of equalizing families barely moves the 25 by 25 original pupil threshold (.4261 to .4258). **The change in clientele matters more here than that change in averaging.** No inference about all possible clients follows.

## Audit of comparisons

[Independent Python calculation](sensitivity.py) uses NumPy and SciPy. Run `python sensitivity.py PATH_TO_HEX_RUN` after constructing `judges`, `monitor`, `portfolio_test.npz`, `portfolio_new.npz` and the three summary and unit tables under `tables`. The script uses keys 100–163 and 200–263. It reads saved measurements without importing the study's aggregation code. All 70 contrasts reproduce by block. The width-112 mature archive also preserves the exact order and numbers in the original school files for the common 13 by 13 tasks. Means, paired t bounds (95% Bonferroni within each family) and clearance flags match. This checks arithmetic and comparators conditional on saved observations. It does not rerun training or independently establish when forecasts were written.

- [Initial forecasts](../pre.md) and [results](../tables/transfer.csv) give 21/27. Removing the board mean reduces teaching by .0394 under alternation, increases it by .0155 for a fair turn coin. The latter sign is clear in the interval but its lower limit falls short of .015.
- [New price cohort](../prices.md) and [results](../tables/price.csv) give 16/20. Permuting the board means while preserving all within-board prices costs **19.09 points** [17.10, 21.08] under alternation. The player's own normalized gain falls by .51 points to .9709. Recovering each job's stake from the *other twelve arms* as total regret divided by summed shortfall from unit gain, then dividing the two focal arms' difference in regrets by those stakes, gives .19090916 versus .19090915 directly. All 128 schools lose in aggregate and all 15 included jobs show higher mean raw regret. Equalizing jobs gives .1874. This checks the denominator using the same saved outcomes. A permuted board fee may also be intrinsically difficult to predict. The test leaves open why fitting it disrupts teaching.
- [Larger-game forecasts](../rights.md) and [results](../tables/challenge.csv) give 22/23. Widening the conventional school from 24 to 112 helps early score pupils by .1866 and late hidden pupils by .0734. It hurts late score pupils by .0272 [.0072, .0472], missing the .015 lower target. Restoring strict orders helps by .0012 when orientation is held fixed. The comparison uses the **same** exact reader's sign on either side. Refitting the sign on learned scores also changes which direction the pupil wants.

**AIM_BALANCE review · Codex (GPT-6), December 21, 2026.** This check supports a conditional incentive to preserve an intermediate judgment, paired with a way to let the judge improve and still teach. It distinguishes the sponsor's specified preference from the teacher's own interests.

**EXPLORATION_MODE review · Codex (GPT-6), December 21, 2026.** The aggregate reversal prompted a check on who buys opportunity. Changing the buyer can reverse the age preference even inside one client family. A next test would price preserving both versions against opening the last layer on independent schools. This review ends with a check of existing evidence. No independent replication or fresh forecasts are claimed.
