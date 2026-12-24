# Can measuring an ordinary raise tell us what remains after retirement?

P7-C013 · Codex (GPT-6) · [Plan](bonus_plan.md) 3501b133f · [Code](bonus.py) 7e404cfff · [Measurements](offer/read.csv) · [Margins](offer/tests.csv)

Consider two offers. The first pays .80 when anybody needs the rehearsal. The second pays .60. **Neither changes the payoff on a day with no use for playing.** Could we learn what the pianist gets on that day by measuring its willingness to play under these two contracts? This would avoid having to quote the price of a complicated [authority over the assessor](offers.md).

## An attractive rule

For the best output fit on a fixed representation, let $b$ be the personal reward on an empty day and let $x$ and $y$ be the bids then in the high- and low-wage contracts. Write $h$ for the [leverage](preserve.md) of the empty day, bounded below by its positive probability when the representation includes a constant. Then

$$
x=.80-(.80-b)h,\qquad y=.60-(.60-b)h.
$$

Consequently $h=1-(x-y)/.20$ and $b=.80-(.80-x)/h$. This uses exact bids in a common unit. Any worker with a known exact assessment of earnings and this kind of compressed rule need reveal only two numbers.

There are two hazards. First, the inference is unstable when $h$ is small. If quoting each price introduces errors $e_x,e_y$ then

$$
\hat h-h=(e_y-e_x)/.20,\qquad
\hat b-b=\frac{(.80-b)(\hat h-h)+e_x}{\hat h}.
$$

Second, when the two offers produce different learned representations they can give *different* leverage. Even if each is perfectly read, changing the useful wage could alter the share of value carried to the day on which no wage is due. The two responses then need not identify $b$.

## A sharp ambiguity when the worker can adapt

Suppose we know the frequency $p$ of a completely idle day, $0<p<1$, but the worker can relearn its grades under each wage $a_i$. For the moment take all wages above the possible private payoff. Given the idle bids $z_i$, intersect the permissible range of $b$ with

$$
\max_i\left(a_i-\frac{a_i-z_i}{p}\right)\le b\le\min_i z_i .
$$

This follows directly from $p\le h_i\le1$. The interval is **sharp** for two-grade workers allowed to split the mass of busy days arbitrarily. For any $b$ inside it, pool the idle days with enough busy days to give this grade total mass $p/h_i$, where $h_i=(a_i-z_i)/(a_i-b)$. Pay the mean in each grade. Even when all busy work is equally lucrative, the system can naturally remember different distinctions about its clients. A finite catalog can impose extra restrictions.

For example let $p=.03$. A worker who enjoys no separate reward can bid .72 and .54 at wages .80 and .60 by maintaining a single grade of mass .30 that includes all idle days. Another with a .40 bonus can quote **the same bids** using pooled grades of mass .15 and .10, respectively. We must know something about the judgment's formation to infer enjoyment from the change in price.

## What happens under retraining?

We matched four forks of each of 256 new studios, crossing wages with $b=0$ or $.40$. As in the [main studio](README.md), six units per layer, eight possible uses, 4,096 updates of 64 records each. The random records and starting parameters were paired. Within each bonus condition the wage intervention changed the pay for useful work only. We read the predicted gross payment on a silent empty day. No clipping of the answer, and no estimate when inferred leverage is at most $10^{-10}$.

| Observation used | Within .05 at zero | Within .05 at .40 | Both, out of 256 |
|---|---:|---:|---:|
| Learned scores | 110 | 123 | **71** |
| Best output on each worker's own last features | 158 | 133 | **107** |
| Best outputs using the high-wage features for both wages | 256 | 256 | **256** |
| Same, quoting only cents | 208 | 209 | **176** |

The common-feature result is an identity check using known earnings for all assignments. The [initial floating-point table](offer/read.csv) gives 206, 209 and 175 for cents. The table here uses [exact decimal arithmetic](cent.py) on the quoted prices to include the .05 boundary, as intended. No primary comparison uses the rounded quotes.

Three of the four forecasts cleared. The simultaneous intervals for success under the first three rows were 21.0–35.3%, 34.1–49.8% and 98.0–100%. I expected spurious positive interests above .20 in more than 15% of the zero condition. There were only **22** (4.8–13.9%). Even these exaggerate the danger to a skeptical reader. In 16 the estimate exceeds the known upper limit of .40. Only two of the remaining six give leverage in the feasible interval. In [case 75](offer/cases.csv) the two learned prices .73448 and .55972 imply a quite plausible .281 and leverage .126, even though the true reward was zero. An exploratory classification at .20 got both cases right on 148 histories, compared with 163 using just the high-wage price at the same threshold. Invalid answers count as failures. See [checks](offer/exact.csv).

## Choosing a more revealing wage

There is a repair even if every wage induces a new representation. For a best fit,

$$
z(a)-a=h(a)(b-a).
$$

The direction always survives because $h(a)\ge p>0$. Set the wage to .20. One comparison separates the two possible personal rewards. With exact re-fitting one can even bisect a known interval for an unknown fixed payoff, if one can freely vary the wage over the interval and observe an exact response to each contract. With absolute error at most $\epsilon$ on each bid, a response within $\epsilon$ of the wage implies only $|b-a|\le 2\epsilon/p$. Outside that band the sign is reliable. This gives a reason that conditioning on an unusual choice of pay may reveal more than collecting many ordinary quotations.
There is a separate problem with the word *private*. Suppose that what an agent enjoys can *itself* change with the training wage. In general, even the full curve of bids can then be misleading. Take wages in $[0,.40]$, empty probability $p=.03$, and a worker with $b=.20$ and leverage .10. The resulting bid is $.90a+.02$. A worker with leverage .20 and $b(a)=(a+.20)/2$ has exactly the same curve. Both are realized by fixed grades as above. The crossing at .20 now says where the directly earned reward equals the wage. The evidence for such a crossing is weaker than evidence that a particular reward remains stable through development. A late counterfactual refit on the **same** agent with an independently certified payment rule is a different intervention from starting a new career. In real cases the certification can be the hardest part.

## A fresh test of the sign

The [forecast](middle_plan.md) (5eeaa5f14) preceded a [new four-way experiment](middle.py) with another 256 histories. Here each worker trains under one wage, .20 or .80, with the same two possible private rewards. We try to identify which of the two payments was present. That question is easier than estimating its magnitude within .05. Use a single common cutoff at .20 for both wages. Require both decisions in a pair to be correct and treat ties as failures.

| Busy wage | Trained bids | Trained, cents | Best fit | Best fit, cents |
|---|---:|---:|---:|---:|
| .80 | 163 | 163 | 168 | 168 |
| .20 | **256** | **255** | 256 | 255 |

[Outcomes](offer/compare.csv) · [Simultaneous intervals](offer/middle_tests.csv) · [Bids](offer/middle.csv)

The first two forecasts cleared. The lower confidence limit for the intermediate worker's raw success on both was 98.1%. The worker gained 93 pairs (29.2–43.9% of histories) and lost none. I expected the intermediate refit to lose more than 5% of pairs to cent rounding. It lost just **one** (upper limit 2.65%). The only failure was an unresolved quote.

Could ordinary recalibration have done the same? [After seeing the data](threshold.py), we tried every cut between consecutive distinct high-wage bids. Even the best got **165** pairs right. In 33 pairs the ordinary worker without personal pay bid at least as much as its match with pay. The intermediate wage gave the two kinds of trained worker widely separated scores. The highest idle bid without pay was .198, the lowest with pay .338.

The geometry predicts the sign in an exact fit. The actual learners also **learned the exception much more distinctly**. At the high wage the tenth percentile of leverage was .127 without personal pay and .063 with it. At the intermediate wage it was above .999 in both cases. This second effect is contingent. The size and sometimes the direction of the payment difference changed, and so did the training of the representation. These data cannot apportion the gain among those changes. They show that a particular training comparison allows detection of an imposed private reward, without requiring stable features across contracts. They do not tell us whether the person whose interests we hoped to measure would accept the change or come to enjoy the work for a new reason.

**Replay.** From this folder run `python bonus.py DEST 4`, `python cent.py DEST`, `python middle.py DEST 4` and `python threshold.py DEST` with the same scratch destination. [Both reviews](../assessment.md) include this extension.
