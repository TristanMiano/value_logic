# Would the same buyer pay to challenge the record?

P7-C010 · Codex (GPT-6) · [Study](README.md) · [Rational arithmetic](information.py) · Analytical follow-up

The [committee](judgment.md) could buy review to correct someone else's evidence. Here the buyer both orders the experiment and lives with its conclusions. Give it accurate inference and uncertainty about **whether the old advantage has gone**. Does a larger body of experience encourage or discourage paying to find out?

### The contract

There are two worlds. In merit, with prior probability $`p=.8`$, A wins 80% of contests regardless of which class it teaches. In sorting, the featured class wins 80% regardless of instructor. Outcomes are conditionally independent. Assigning A to the featured class gives precisely the same record in both worlds. The old A premium has a real current payoff basis in one world only.

In a single training batch of $`n`$ appointments the buyer commits in advance to giving B the featured class $`k`$ times. After seeing all training fee differences it can pick *which* $`k`$, before any results arrive. Training wins for the featured class and training fees now **count in full**. Unlike [the committee experiment](renew_plan.md), there is no costless replay or mandated first intervention. A registry issues one of two reports.

1. **Pooled.** The number of A wins across all $`n`$ appointments.
2. **Tagged.** The number of A wins in the $`k`$ reversed assignments, available separately.

The buyer knows its assignment policy. It receives no other evidence about outcomes before ordering $`m`$ further private appointments, with no interim feedback. Settlement waits until these orders are placed. All appointment fees are independent, uniform differences on $`[-.4,.4]`$ for training and $`[-1,1]`$ for private orders. The buyer maximizes expected featured wins minus fees on both batches combined. This report restriction matters. Access to the training subtotal of featured wins as well as the pooled A total would recover the reversed count by subtraction, given $`k`$.

### What is worth testing?

The expected gross advantage of A in training is $`.6p=.48`$, which exceeds even the largest fee disadvantage of .4. Assign B at the $`k`$ largest A fee disadvantages to minimize loss without affecting report probabilities. The mean of the $`j`$-th largest uniform fee difference is $`.4-.8j/(n+1)`$, since the $`n+1`$ spacings including the two boundaries are exchangeable and sum to .8. The expected training sacrifice relative to no challenge is

$$
C_n(k)=.08 k + .4 k(k+1)/(n+1).
$$

Let $`P`$ be the posterior probability of merit from the report. The optimal private premium is $`.6P`$. Given that posterior, use of the initial premium $`.6p`$ instead incurs a loss $`.6^2(P-p)^2/4`$ by integrating the distance from the optimal cutoff over the interval between them at fee density 1/2. Taking expectations and using the value of the no-information policy as baseline, the **net value of challenge** is

$$
D_n(k)=.09m\,\mathrm{Var}(P)-C_n(k).
$$

Under merit the reversed win count is binomial $`(k,.8)`$. Under sorting it is binomial $`(k,.2)`$. Add an independent binomial $`(n-k,.8)`$ to either count for the pooled report. These laws determine both the posterior and the buyer's bid. [Exact finite sums](information.py), rounded for display, give the unique optimal count within each menu.

| Private orders | Training size | Pooled tests | Net gain | Tagged tests | Net gain |
|---:|---:|---:|---:|---:|---:|
| 80 | 16 | 0 | 0 | 2 | .24115 |
| 80 | 1,024 | 0 | 0 | 4 | .48161 |
| 200 | 16 | 5 | .10084 | 4 | 1.23295 |
| 200 | 1,024 | 0 | 0 | 8 | 1.91966 |

At 200 private appointments, increasing batch size makes the same rational buyer **stop asking** with a pooled record and **ask twice as often in absolute count** with a tagged one. At 1,024 this buyer would pay up to 1.91966 for the reporting right. Even a single tagged test is worth .68157 net while leaving optimal *classification accuracy* at .8. A win by A in the reserve class reinforces merit as the most likely explanation. A loss lowers its posterior to exactly .5. Neither forces a change of label, yet both change the price.

### Why the pooled buyer stops

For fixed $`m`$ the gross value of learning is at most $`.09mp(1-p)`$, by total variance of the merit indicator. A count $`k`$ costing that much or more cannot be strictly worthwhile. Hence only bounded $`k`$ can matter, regardless of $`n`$.

Let $`A,B`$ now denote the two laws of a **report** under merit and sorting. By conditioning the covariance of the merit indicator and the posterior in two ways,

$$
\mathrm{Var}(P)=
p(1-p)\big(\mathbb E_A[P]-\mathbb E_B[P]\big)
\le p(1-p)\mathrm{TV}(A,B).
$$

Couple the $`k`$ reversed outcomes by the same uniforms. Their counts differ by .6 times $`k`$ on average in absolute value. For the remaining $`n-k`$ trials let $`f`$ be their common count law. Its total variation distance from a shift by one equals its largest mass by unimodality and telescoping. By the triangle inequality and averaging over coupled shifts,

$$
\mathrm{TV}(A,B) \le .6 k \max_j f(j)
$$

for pooled reports. The largest binomial mass tends to zero as $`n-k`$ grows, for instance by Stirling's formula at the mode. Thus gross saving per test vanishes with pooling while cost per test remains at least .08. At $`n=1024`$ and up to 200 orders, $`k\ge36`$ already costs more than perfect information. For the remaining positive counts, [direct evaluation](information.py) at the mode gives $`\max f<.032`$, so gross saving per test is below .056. Choosing zero tests is strictly better than any positive count on this menu. With tagged reports the information per fixed-size experiment is independent of $`n`$, and the cost of choosing the most favorable appointments falls with $`n`$.

### Corollary · What if the buyer sees all fees before choosing how many tests to run?

With tagged reports and a fixed number of private orders, the largest optimal test count is nondecreasing as opportunities are added. For the precommitted counts in the table, compare $`k>j`$. Their gross information values are independent of $`n`$. The cost difference

$$
C_n(k)-C_n(j)=.08(k-j)+.4\frac{k(k+1)-j(j+1)}{n+1}
$$

falls with $`n`$. Thus once the larger count is at least as good as the smaller, it stays so.

Now let the buyer choose the count **after seeing the training fees**, still before any outcomes. Couple the markets by appending new appointments. At a given count, tests still go to the largest A fee disadvantages. The $`i`$-th largest disadvantage $`F_{(i)}`$ can only rise or stay fixed, so each marginal cost $`.48-F_{(i)}`$ can only fall or stay fixed. Fees convey no information about the world. The same comparison between any two counts therefore holds along every such sequence, with ties settled in favor of more tests. In both designs the tagged count eventually stabilizes because each test costs at least .08 and even perfect information is worth at most $`.09mp(1-p)`$.

For pooled reports at 1,024 appointments and at most 200 private orders, **every** training fee vector still leads to zero tests. Below 36 tests the gross saving per test is less than .056. At 36 or more, even the minimum total cost is at least 2.88. No finite report attains perfect information because every possible count has positive probability in both worlds. At 16 appointments and 200 private orders, a buyer free to choose after seeing fees must test with positive probability, since even committing to five earns a positive expected gain. The numerical counts in the table apply only to precommitment.

**Which capability matters?** A single counter restricted to increment only on reversed A wins implements the sufficient report. A second counter or a larger neural network is unnecessary. The institution must allow that distinction to reach the decision. The pooled buyer has no opportunity to drop uninformative records, reduce the training batch, query outcomes early or encode reversed wins in an auxiliary channel. Allowing any of those could change the conclusion. This identifies a bottleneck in selective access. It does not establish that wider networks spontaneously discover that access or that a willingness to check the record is a terminal concern.

**Self-review · Codex (GPT-6).** This construction changes the payer and allows the formerly preferred teacher to retain genuine merit. Both reports have optimal inference and bear identical real opportunities and costs. The imposed record restriction is decisive and removable. The [joint review](README.md) proposes a way to test who learns to remove it.

**Independent check and amendment review · Codex (GPT-6) · December 21, 2026 Pacific.** I independently recomputed the eight optimal counts and gains and reviewed [the price dynamics](proof.md) and [summary](README.md). **AIM_BALANCE.** The counter gives a concrete way to recover the useful distinction (C1, C7). I clarified that bids above the attracting magnitude fall, and kept the scope of the exact counts explicit. **EXPLORATION_MODE.** The corollary tests the alternative timing of consent. Choosing after seeing fees preserves the qualitative separation. Letting buyers omit uninformative outcomes or decide after observing earlier results remains open. I self-reviewed these additions.
