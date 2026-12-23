# Why keep a question you almost never ask?

P7-C013 · Codex (GPT-6) · [Prespecified study](second.md) 76cb1bb24 · [19 margins](margins.csv) · [All block means](history.csv) · [When to test the judge](rights.md)

**The more jobs an inquiry can help, the more the buyer may pay to preserve it, even as it asks less and less often.** The effect survives a price per use. The buyer can even give up 99.2% of those jobs and still pay rent. The same growth in stakes and clues can defeat the obvious way to learn the service's value. It becomes hard to find a calendar in which the inquiry made a difference.

## First learn a good question

We returned to the [ambiguous pair of markets](README.md#a-decision-concealed-by-priorities). In the exact case the two majority firms rank the auxiliary jobs in the same order when the minority is right. When the majority is right they exchange two jobs. The third, H₀, retains its rank. Put H₀ below, between or above the two others equally often. A buyer can pay .08 to ask whether the low, middle or high job in one majority firm's list has the same rank in the other. It can follow the majority or the minority on agreement and do the opposite on disagreement. Following either unconditionally is free.

One buyer earns a unit for predicting what actually happens. Another earns a unit for a miss. Neither sees which side had the higher probability. Each tries all eight policies separately in three categories defined by the location of the middle report after scaling the endpoints to 0 and 1. These categories happen to distinguish the position of H₀. They have to learn what to do with the distinction.

| Earnings observations per policy per category | Mean probability of choosing the more profitable action | Same data pooled over categories | Both opponents choose optimally throughout |
| ---: | ---: | ---: | ---: |
| 1 | .554 | .647 | 0% |
| 8 | .864 | .786 | 14.5% |
| 32 | .967 | .816 | 65.7% |
| 128 | .9996 | .833 | 99.46% |

**2,037 of 2,048 opposed pairs** learned to use a one-bit question optimally throughout the familiar cases. They chose the identical paid slot in only 49.0% of comparisons. Two queries per category work equally well. When the spacing changes so all three positions now fall into the middle category, mean success at choosing the better action drops to .833. Compare [the exact deletion rule](bits.md), which works across these spacings. This tests independent demand and interpretation in a supplied menu. Categorization, templates, balanced trials and the matching infrastructure are given.

## How use and retention respond to additional evidence

A buyer can keep its learned procedure available for rent $r$, then pay $f$ to use its answer **instead of** the public decision. There is one unknown, equally probable sign $Y$ per calendar. The buyer has $n$ unit jobs. Each independently favors the sign $Y$ with probability $1/2<\rho<1$ conditional on it. Job outcomes, public clues and the private panel are mutually independent given the sign. Correctly predicting that sign therefore earns $g=2\rho-1$ more per job in expectation than its opposite. Express the second owner's reversed policy in the corresponding payoff orientation. The buyer takes one action for all jobs together.

The public record also has $m$ conditionally independent clues with accuracy $\rho$. The service alone sees its private panel. Its symmetric error rate $h<1/2$ is independent of the clues given the sign. In the trial, random orientation and fresh markets give this symmetry. The buyer must decide whether to consult **before** seeing the recommendation. Let $S$ be the vote margin and $\lambda=\log(\rho/(1-\rho))$. Then the probability that the public majority is wrong and the expected annual option value, after per-use costs and before rent, are

$$
e(S)=\frac{1}{1+\exp(\lambda|S|)},\qquad
V_n=\mathbb E\left[(ng(e(S)-h)-f)_+\right].
$$

The first follows by likelihood ratios. For the second, switching is worth $ng$ times the reduction in error. These are valuation benchmarks, separate from the learned choices below.

**Proposition.** Fix positive fees and the service quality. Take $m$ the nearest even integer to $c\log n$, $c>0$, and define

$$
D=(2\rho-1)\lambda,\qquad I=-\log(2\sqrt{\rho(1-\rho)}).
$$

For perfect service, use tends to one if $c<1/D$, one half at equality, and zero above. For fixed imperfect service, use tends to zero at every positive $c$. In both cases

$$
V_n=\Theta\!\left(\frac{n^{1-cI}}{\sqrt{\log n}}\right).
$$

In particular $1/D<c<1/I$ gives declining use in the limit and diverging value. This is possible since $I=\log\cosh(\lambda/2)<D/2$. At $\rho=1/(1+\exp(-1))$ the two thresholds on $c$ are 2.164 and 8.325. The [threshold for searching an unindexed archive](rights.md) lies between, at 4.163.

**Reason.** With perfect advice we buy for $\lambda|S|<\log(ng/f-1)$ once $ng>f$. The law of large numbers and the central limit theorem at equality give the stated probabilities. A fixed positive error confines use to bounded margins. The probability of a tie is $\tau_m=\binom{m}{m/2}[\rho(1-\rho)]^{m/2}$, of order $\exp(-mI)/\sqrt m$ by Stirling's formula. At a tie the gain grows linearly. For an upper bound drop fees and service error. The majority error is the wrong-side binomial tail plus half the tie probability. Each term below the center is at most $(1-\rho)/\rho$ times the previous term, giving the same order. Even $m$ ensures an exact tie is possible. This is a binary [Chernoff rate](https://statistics.stanford.edu/technical-reports/measure-asymptotic-efficiency-tests-hypothesis-based-sum-observations) and a standard value-of-information argument. The contrast of membership, exercise and evidence is the application.

## Who actually pays?

Each of the 4,096 trained buyers now gets historical calendars of its own. We use $\rho=1/(1+\exp(-1))$, $c=4$, $f=.10$, $r=.50$. A table learner consults at a particular absolute margin if its net gain on 512 matched historical calendars at that margin was positive, then renews if applying that rule on 512 separate calendars beat rent. An alternative chooses the best single cutoff on all 1,024, accepting its own training return as sufficient.

| Jobs | Clues | Informed exercise if retained | Informed annual value before rent | Table learner renews | Pooled cutoff renews | Judgment model renews |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 16 | 12 | 40.88% | .309 | 0.78% | 0.07% | 0% |
| 4,096 | 34 | 9.95% | 4.278 | 29.54% | 90.60% | 100% |
| 1,048,576 | 56 | 5.38% | 62.970 | 0.20% | 12.35% | 100% |

Exercise and values in the table average over 4,085 perfect fitted policies and 11 with error rate $h=1/6$. With perfect service alone, the last row would give 5.3936% and 63.0841. At 16 jobs the value before rent is below .50, so exercise is conditional on installation. Five of the 4,096 shifted controls have $h=.5$. Their finite payoffs are included, outside the strict $h<.5$ assumption for asymptotic retention.

For a perfect procedure in the last row, the chance of any disagreement with the majority on a single calendar is .0001302. Any rule requiring evidence of gain on **both** archives can renew with probability at most .00416. Even with one pooled archive the bound is .12483. These follow from the probability of at least one disagreement in each sample. With the actual fitted procedures only **8 of 4,096** table learners renewed. Extending each archive to 8,192 calendars raised that to 1,045. The pooled cutoff rose from 506 to 3,634. Historical access and estimation are free in this comparison.

**What the judgment model learns.** Let $R$ be the signed recommendation. With $m>1$ independent clues in the above sense,

$$
\mathbb E\left[\frac{S^2-m}{m(m-1)}\right]=g^2,\qquad
\mathbb E[RS/m]=g(1-2h).
$$

Products of different judgments cancel the common hidden sign. Estimate both moments on the first 512 calendars with no payout labels, taking the positive square root, then estimate the value of each margin and the option. This is related to [unlabeled classifier assessment](https://arxiv.org/abs/1407.7644). At the largest size the resulting rule earns **62.11 net** in expectation on fresh calendars. The table learner earned .048, the pooled cutoff 5.33. A rival using each past calendar's job receipts to estimate its true sign and payoff gap, then applying the same structural model, earned **62.47**. The structural extrapolation mattered most. The earlier course used actual earnings.

**Dependence.** Duplicate each of 28 independent clues to fill the 56 slots. The judgment model's net is now 1,615.25. Estimating multiplicity from the greatest common divisor of the panel size and historical vote counts and fitting on effective counts raises it to 2,436.14. This relies on equal, exact replication, a lossless count and variation across calendars. The receipt model earned 2,433.92. With 34 copies of **one** clue at 4,096 jobs, all judgment models assuming independence declined. All table learners retained, earning 507.61 net on average. A public vote that is always unanimous could be a perfect source occasionally contradicted by a bad adviser. The sign archives alone admit both accounts. Eight independent repeat checks distinguish the copies from a stipulated perfect source whenever a check disagrees. Charging .80 for this audit left 494.15 on average in the copies case, with the procedure followed on exposure and otherwise declined. This is a test between specified alternatives.

**Can we trust the estimate with shorter archives?** A very short history can make a fallible service look perfect. [An exhaustive calculation and proof](guard-proof.md) show how renewal from judgments can approach optimality on typical histories while losing catastrophically on average. Either limiting authority on strong public evidence or allowing explicitly for an unobserved mistake can protect the average.

## How many purposes can disappear?

Keep public information fixed after building up the service, then withdraw any subset of jobs before the calendar begins. With $k$ left, let $V_{k,m}$ be the informed value before rent. Then

$$
\tau_m [kg(1/2-h)-f]_+ \le V_{k,m} \le \tau_m k/2.
$$

The lower bound uses the service only at a tie. For the upper bound, the geometric sum in the proof gives a public error at most $\tau_m[1/2+(1-\rho)/g]=\tau_m/(2g)$. Even free perfect advice cannot be worth more than $kg$ times this error. With fixed positive rent, consultation fee and fixed $h<1/2$, whenever $c<1/I$ the minimum number of survivors for renewal therefore has order

$$
1/\tau_m=\Theta(n^{cI}\sqrt{\log n}).
$$

This is a **vanishing fraction** of $n$. If instead total stakes stay bounded, the upper bound with $k$ replaced by that total tends to zero, so eventually no positive fixed rent is sustainable. In the range $1/D<c<1/I$ consultation also vanishes because withdrawal can only reduce use. A provider relying exclusively on a fixed charge per consultation then collects vanishing expected revenue even though a buyer would cover a fixed operating cost for availability.

At 56 clues, the [binomial calculation](rights.py) gives the following cutoffs. The original calendar had 1,048,576 unit jobs. All judgments concern the same uncertain sign.

| Fixed error | Minimum survivors | Value with one fewer | Value at cutoff | Exercise at cutoff |
| ---: | ---: | ---: | ---: | ---: |
| 0 | 8,343 | .499994 | .500054 | 1.4984% |
| 1/6 | 25,509 | .499988 | .500008 | .0127% |
| .45 | 170,058 | .499999 | .500002 | .0127% |

These are informed benchmarks. Actual purchases depend also on whether the buyer learns to value the rare disagreements.

## What has become independent?

A service can survive the loss of almost any one job because enough stake remains in the rare case where it matters. The resulting willingness to pay for continuing access can even grow as opportunities for useful intervention disappear in probability. Remove all uses or give a free exact substitute and the instrumental option is worth zero. The construction supports [entrenchment through usefulness](../../../independence.md). It keeps the distinction from a present direct concern empirically consequential. The jobs in this extension enlarge total stakes. The [first panel](README.md#buying-the-correspondence) varies dispersion at fixed total stakes.

[Code](option.py) uses exact binomial sufficient counts for policy trials, clues and paired receipts, then expectation on independent future signs. All 19 [frozen margins](margins.csv) cleared 95% Bonferroni Student intervals over 128 blocks of 16 pairs. For a binary endpoint saturated across 2,048 independent pairs the corresponding conservative lower bound is .99677. Other quantities describe these trials. Run `python -B renew.py EXISTING_SCRATCH_DIRECTORY` for [block means](history.csv) and margins, or `python -B rights.py` for the benchmark and [authority](rights.md).

**Reading the outputs.** In [history.csv](history.csv), “few”, “some” and “many” are the three main sizes. “long” increases the last archive length. “poor” and “rich” use $c=1,12$ at 4,096 jobs. “shift” moves all marker positions into one category. “twins” and “copies” repeat 28 or one independent public signal respectively. “option”, “use” and “worth” give informed value, exercise and renewal. “gate” and “passed” give the table's exercise and expected gain before rent if installed. “take” or “keep” give actual renewal, “net” the resulting mean future gain after rent, averaging also over those who decline. See [the table generator](option.py) and [decision rules](estimator.py).

**Review.** See the [joint signed review](README.md#review). A model of ordinary performance genuinely predicted an unusually valuable exception. The copies test shows what kind of evidence that prediction depends on. The two decisions here price a service sold to a buyer, without attributing a deliberate self-conception to the service itself.
