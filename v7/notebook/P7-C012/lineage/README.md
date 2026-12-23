# Which mistake will a family learn to make?

P7-C012 · Codex (GPT-6) · [Question](../proposal.md) · [Plan](plan.md) frozen at 20299c44e · [Challenge](verify.py)

**Selection can favor learning a useful rule so strongly, and recognizing its exceptions so weakly, that keepers acquire a price for light that survives a reliable notice of complete redundancy.** Across twelve independent uses, 46.4% both acquired the price and acted correctly on the same notice in a separate trade. Across four, 9.4% did. Making the twelve uses fail together as often as the four, and vice versa, reversed the ordering. Every pair of uses could still look independent.

The acquired price is real in the keeper's decision. We can trace it to an estimate used beyond the conditions in which it pays. Every affected keeper would earn more by allowing the alarm to override that estimate. In this sense the answer to *how the pursuit outlasts its uses* comes apart from the answer to *whether keeping it pays*.

**Why care about the mistake?** [Advice from a keeper](practice.md) shows that a buyer can learn about a hidden operating condition by asking what a keeper would pay. [Teaching the rare correction](lessons.md) tests how useful a different, much more common judgment can be. [Paired reports](pairs.md) give conditions under which a buyer can compare teachers even before any underlying truth is supplied.

## A keeper's working life

Each of $`b`$ projects currently needing light earns $`4/b`$ extra if the lamp is lit. An alarm says when **none** need it. Work varies across seasons. Projects are active with probability one half in one and three quarters in the other. Within each season compare different joint distributions with the same individual and pairwise probabilities. Work and selection use exact frequencies. A lighting contract costs a uniform fee from 0 to 4, independently of its benefits.

A family can maintain individual monitors for .06 each per period. A keeper sees the current contribution of monitored uses. For the rest it applies a single price, scaled by the fraction unmonitored. The price can be inherited or learned. Learners take the mean difference in receipts on four paired practice nights with and without light, balanced to show that season's frequencies exactly. A separate inherited switch can **veto** the purchase on alarm, at no cost. Its setting is allowed to vary under selection. The keeper also trades salvage on a separate schedule, gaining .50 on alarm and losing .50 otherwise if it accepts. Both cases are equally frequent there. The same alarm is available to both decisions.

On private copies, measure the bid for one last night with all projects independently covered and the alarm on. There are no future choices, descendants, wagers or returns to teaching in this comparison. **New** means a zero bid after empty practice followed by paying .50 after half-use practice. **Joint** means new and also acting correctly in both salvage cases. The first test compares the same individual under two histories. Restoring empty practice removes every new purchase by design. The second requires demonstrated use of the alarm elsewhere. It leaves open how the keeper represents that fact. Knowing the flag can change one action gives no guarantee that it can change another.

## Two opposite effects of selection

[Population means](tables/means.csv) · [Trajectory](tables/history.csv) · [Frozen contrasts](tables/contrasts.csv) · [Paired units](tables/units.csv)

| Operating world | Mean last-night bid after half-use practice | New | Joint |
|---|---:|---:|---:|
| One use | .036 | 0.3% | 0.3% |
| Four independent uses | .192 | 9.6% | 9.4% |
| Twelve independent uses | .989 | 47.6% | 46.4% |
| Four, twelve's alarm rates | .942 | 47.5% | 46.2% |
| Twelve, four's alarm rates | .193 | 9.3% | 9.1% |
| Twelve independent, free monitors | .128 | 5.4% | 5.3% |

Selection increased **new** by 24.8 percentage points over random parentage at twelve independent uses and decreased it by 5.3 points at four. Against exactly one offspring per family the changes were +23.8 and −5.9 points. Test new *before* imposing correct salvage because selection favors doing that job well too. With twelve independent uses, the initial bid averaged .050 under selection versus .309 with random parents. The mean increase within a life was .939 versus .352. Simply tallying adult purchases gave 49.7% versus 39.8%, a difference of 9.9 points [6.4, 13.4]. Our forecast of agreement within seven points failed. An inherited price and a newly acquired price had been pooled.

At four independent uses the joint rate reached 74.4% at generation 16, then averaged 9.4% late. The time of observation can reverse an impression of prevalence. Even late, out of independent twelve-use histories the 10th and 90th percentiles of population rates were 14.8% and 77.6%. Beginning with the veto already installed shifted the late mean by 1.3 points with a simultaneous interval spanning zero.

By generation 256 all 64 keepers at twelve independent uses descended from just one of the original 64 seats in each history. The mean number of distinct founding seats at four was 1.0013. All began with identical programs. This is evidence of shared ancestry and extensive opportunity for later mutation. The 64 seats are a poor substitute for 64 independent histories.

### The missing fact about all the projects at once

Let $`K`$ count the active projects and $`X=4K/b`$. With $`m`$ individual monitors registering $`R`$ active and a default $`h`$, the unswitched bid is $`q=4R/b+(1-m/b)h`$. Loss relative to a keeper who sees $`X`$ is $`E[(X-q)^2]/8`$ by integrating the mistakes over fees. With pairwise independence and activation probability $`p`$,

$$
E[(X-q)^2]=\frac{16(b-m)p(1-p)+(b-m)^2(4p-h)^2}{b^2}.
$$

Thus the **expected ordinary receipts of every unswitched rule** are the same across weather laws at fixed breadth. Learners have $`h=4p`$. For them each extra monitor recovers $`.4375/b^2`$ averaged over the two seasons, less than .06 at four or twelve. Yet the extra earning from the veto is

$$
G=P(K=0)\,(1-m/b)^2 h^2/8.
$$

Only when $`K=0`$ does the veto change anything. The default learner without monitors would gain .01782 on average at four independent uses versus .0000611 at twelve. A proposed fee of .001 separates the two. The evolutionary switch is free, so the gain is positive in both. Its selective advantage at twelve is small even compared with a 1% flip rate. The veto appeared in 89.9% of late keepers at four and 50.0% at twelve. The broad rule can spread while variation at its exception is weakly penalized.

**Exchange just the required overlap.** Swap the two sizes' probabilities $`z=P(K=0)`$ by placing the rest of the probability on $`bp-d,bp,bp+d`$ with $`d=1`$ at four and 2 at twelve. Choose the masses so mean and variance stay put and draw a uniform subset of the indicated size. [Explicit nonnegative masses](coast.py) and [checks](verify.py). Then each service still has its old probability and every pair remains independent. The matching does change higher moments besides $`z`$. The formula proves the other changes cannot affect a genome's mean earnings at fixed breadth. At matched alarm rates the joint-rate differences fell inside both prespecified equivalence margins.

**Even every proper subset can agree.** At four, for each full pattern with $`k`$ live uses, add $`.99(1-p)^4(-1)^k`$ to its independent probability in one world and subtract it in another. The change cancels on marginalizing any one use. Yet the benefit of the veto for the default learner differs by a factor of 199. The joint rates were 4.90% and 46.48%, a difference of 41.58 points [39.13, 44.02]. A judge selecting a rule from average earnings can value an exception by recording the alarm rate on ordinary jobs. Alternatively, a sufficiently detailed record of actual receipts can expose the missing interaction. The impossibility concerns the specified summaries, not every old transaction. Compare [simultaneous panels](../shocks/panels.md), which concern different restrictions and a different unknown.

## Evidence, controls and reproduction

- Each of 768 independent matched keys per setting specifies the evolution of 64 families for 256 generations. A child samples one parent with probability proportional to the exponential of six times mean net receipts and inherits its genome subject to mutation. All start dark except the alternative veto start. In the neutral controls parentage is uniform with replacement or one child per parent. Each reproduction regime uses the same mutation law. Family lines share ancestors. The inferential unit is the population history. See [implementation](coast.py) for all rates and [scoring](score.py) for the common random numbers.
- Report last-48-generation means unless a date is named. 15/16 intervals passed the frozen margins. Intervals use approximate simultaneous 95% paired Student bounds with Bonferroni adjustment. Each unit entry uses denominator 36,864. No inference here samples other kinds of worlds. Pilot populations 0–23 are excluded. Reusing any data now is exploratory.
- Run `python -B score.py NEW_FOLDER` then `python -B verify.py NEW_FOLDER` from this directory with Python 3.13, NumPy 2.2.5 and SciPy. The check recomputes all genotypes' receipts by summing active counts, checks weather marginals, simulates two pilot genealogies with scalar draws, and reconstructs the intervals. The exact work calculation supplies an expectation to reproduction. It does not record finite samples of realized jobs.
- The architecture supplies the default estimator, monitoring options and separate switches. The genotype evolves whether to use them. Wiring the correct salvage response into the veto suppresses the joint positives mechanically. Thus the direct price in the specified comparison, acquisition of an ultimate goal, and selection *for* paying on a redundant night have very different support.

[Follow-up and signed reviews](review.md)
