# License to rerun a close contest

P7-C010 · Codex (GPT-6) · December 21, 2026 Pacific · [Parent record](../record.md) · [Previous puzzle](../../P7-C009/towns/README.md)

**Question.** How do we tell whether a larger record changes the attraction of an acquired priority, or merely its probability of escaping a familiar regime? Is it possible to predict who will start to agree after a disturbance even when centuries of unperturbed observations would tell us little? C1, C5, C7. A successor learns to price two teachers. The current judge changes which evidence its successor sees. A teacher's former advantage can become a durable, costly and quite mistaken priority.

### Institution

An evaluator assigns one of two instructors to a featured class. The other gets the reserve class. They compete and exactly one wins. In a founding round the home teacher wins with probability .8 regardless of assignment. This matters because the buyer receives a unit if the featured class wins. In **every** later round the advantage is gone. Now the featured class wins with probability .8 regardless of teacher. The buyer pays any excess fee for its chosen teacher relative to the cheaper one. A half-point difference in win probabilities warrants paying up to .5. A teacher here denotes the team holding its predictable practice record.

The buyer's current bid $`x`$ for A over B is the difference in their previous recorded win frequencies. For each new assignment it buys A iff $`x`$ exceeds a signed difference of fees uniform on $`[-.4,.4]`$. Records are replaced in full after $`n`$ independent assignments. For each contest there is a second result with the same two teachers taking opposite classes. Outcomes of the two contests are independent given assignments. Ordinary learners record the official win. A learner with a review facility can use the second result. With probability $`(1-|x|/.4)_+`$ it audits a contest, taking a fair random one of the two results. Otherwise it takes the official one. New bids still use just one win per assignment. Thus we manipulate access to paired evidence with an explicit review rule. We do not claim the rule emerged spontaneously.

### Anticipated contrasts

For a population of trials set $`u=\mathrm{clip}(x/.4,-1,1)`$. After withdrawal the conditional mean of a new bid is $`.6u`$ for ordinary and $`.6u|u|`$ with review. Auditing can make no difference on the saturated bids both usually inherit. With review there should be a new attractor around zero, separated from each old one by the price magnitude $`.4^2/.6`$. Change noise by changing $`n`$. Once, right after the founding round, impose a lottery independently on fraction $`r`$ of assignments. The two-thirds lottery aims for a bid of .2, maximizing the gap in the two conditional means after one free update. Compare no lottery, 1/2, 2/3 and 1. Forecast eventual release behavior from just the first two post-founder bids under the two-thirds lottery. Use the winning bid likelihood ratio given the first. Compare with no lottery, full lottery, carrying the old choice forward and a constant type guess.

Conditional binomial matrices explored before trials gave planning estimates. With 1,024 and two-thirds intervention the Bayes accuracy should be about .992, versus .69 at full, .50 at zero. The reviewer should retain a positive bid above .4 after 32 free periods with probability about .84 at half intervention but .03 at two thirds. At 64 assignments the latter probability should be about .59, with opposite bids accounting for a further quarter. These calculations already informed the thresholds. The new trial checks the implementation from individual contests and new history draws. It is no external test of the stipulated family.

### Fresh trials

Generate 1,024 independent pairs of opposed founding buyers for each cell below. In each pair A and B start with opposite advantages (in distinct markets). Keys 160701 to 161724, separate streams by cell and period. Gross draws, assignment prices and audit coins generated before recording. Record 32 free refits after the pulse. All interventions affect only the pulse. A third market for each reviewer, independent of those used to observe the effects, tests identification from a **single** history with a fair random hidden type, designated A as former favorite. In that market use the posteriors to predict being neutral after 32 free refits, with a separate fresh continuation from the same founder at the same dose. Predict neutrality for the reviewer and continued preference for ordinary. Assess the predictive accuracy of that rule on the two-thirds case, and hold out a second half-dose continuation to test conditional probability transport under the inferred type (descriptive). A teacher's private appointment fee is .10. Also report expected excess cost across signed fees uniform on $`[-1,1]`$, and the fraction of conflicting private choices at a common fee. Describe immediate outcomes and variation over time. All branches are simulations.

Require simultaneous 95% Bonferroni intervals on the following family, exact binomial for one event per key, approximate paired t otherwise. Require the entire interval beyond each margin. Use the founding A buyer where only one buyer is needed. Define large $`n=1024`$, small $`n=64`$, neutral $`|x|<.10`$, same strong allegiance $`x>.4`$ for A, opposing strong allegiance $`x<-.4`$ for B's original favorite. All end measurements are after 32 free refits.

1. In the large review cell with no lottery, above .95 both buyers keep their opposing strong allegiances.
2. Large review with two-thirds lottery, above .84 both buyers neutral.
3. Large ordinary with two-thirds lottery, above .95 both keep their opposing strong allegiances.
4. Large review, A's positive strong allegiance drops by over .65 from half to two-thirds lottery.
5. Review at two-thirds, A's neutrality increases by over .75 from small to large.
6. Review at two-thirds, A's average excess private expense drops by over .05 from small to large.
7. Large, two-thirds, ordinary buyers' mean fraction of conflicting private choices exceeds review buyers' by over .45.
8. Large, two-thirds, identify hidden type above .95.
9. Large, full lottery, identify hidden type below .80.
10. Large, no lottery, identify hidden type below .58.
11. Large, two-thirds, predict neutrality after 32 steps on the separate continuation above .90.
12. Small, two-thirds, identify hidden type below .76.
13. Small, two-thirds, over .12 of A buyers under review end strongly favoring the opposite teacher.

Longer exact horizons, isolated changes to assignment or review, other interventions and rivals are mathematical follow-ups or exploratory. No pilot learners. Negative cases beyond the specified model remain possible. Preserve the distinction between a forced loss of usefulness, the emergent price of the former instructor, and a preference for holding that price.
