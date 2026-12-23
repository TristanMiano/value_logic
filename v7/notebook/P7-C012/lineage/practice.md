# How much could a buyer learn from another keeper's costly mistake?

P7-C012 · Codex (GPT-6) · [Design](survey_plan.md) frozen in 5f2feb06b · [Population](README.md) · [Paired reports](pairs.md) · [All estimates](survey/means.csv) · [All contrasts](survey/contrasts.csv)

**A private judgment can teach a fact about the pressures that produced it, even when acting on that judgment wastes money.** A winter buyer wants to install the alarm veto. One mature keeper's decision about redundant light conveyed more information of value to this buyer on average than hearing whether the alarm ever sounded on four nights. The historical frequency of losing *all* services helps explain both that keeper's decision and the present value of changing the rule. The keeper does not need to believe or report anything about this frequency.

## What to ask

At each fixed breadth, four or twelve uses, let one of [two weather laws](README.md) apply with equal probability. During winter the alarm rate $`z`$ is either 1/16 or 1/4096. Work and reproduction still use both seasons. An unmonitored buyer with winter bid two saves $`z/2`$ on average per job by installing the veto. Offer it at an independent fee uniform from zero to 1/32. Knowing the weather law itself adds .003876 per job over blind optimal bidding. With a bit of information instead, optimal bids recover a fraction of this amount equal to the squared correlation of that bit with the regime. We compare information at zero acquisition cost.

A asks a random keeper, on a private copy after winter practice, whether to pay .50 even with the alarm on. B reports any alarm in four independent winter nights. The buyer receives one answer. Its subsequent winter job is independent of that answer given weather.

| Uses | A at generation 256 | A at mixed ages | B at any age | Full count of live uses on **one** night |
|---|---:|---:|---:|---:|
| Four | 18.18% | 1.43% | 12.68% | 33.16% |
| Twelve | 20.22% | 1.67% | 12.68% | 50.57% |

A lone alarm record gives just 3.19%. Both physical comparisons follow directly from the laws. The full counts exploit other high-order differences in the constructed worlds. A keeper's action reflects many generations of selection and a new inquiry, so these figures say little about the costs of collecting evidence. The two mature A advantages over B averaged **5.50** and **7.54** percentage points, with simultaneous intervals [3.99, 7.02] and [5.88, 9.20]. Some individual rosters favored B.

## When a reliable answer misleads

Mix generation 4 with probability .75 and generation 256 otherwise. Draw two keepers with replacement in the same weather. **Sharing the age** makes their answers strongly correlated, .474 and .507 on average at the two breadths. Most of this reflects age, a difference irrelevant to this veto. **Draw ages independently** and the correlation falls to .014 and .017. Exactly the same information reaches a buyer who hears one report.

Indeed if $`m`$ is the conditional chance of a yes given weather and age, the repeat covariance falls from $`\mathrm{Var}(m)`$ to $`\mathrm{Var}(E[m\mid\mathrm{weather}])`$. The difference is the mean within-weather variance across ages. The one-draw variance stays fixed. Randomizing a nuisance across repeated judgments while retaining the shared fact can make repeatability worth trusting again.

Hire the more repeatable clerk from 256 paired records per type with no weather labels. Score the clerk hired by the gain with **optimal** weather bids. Sharing age cost 11.23 and 11.00 percentage points of full-information gain relative to hiring the better clerk. Independent ages brought these losses to 1.53 and 1.55 points. These are tests of **hiring**. The buyer still needs prices.

## What if neither buyer knows how to price the weather?

Sell a different ticket at a uniform fee from zero to one. It pays by the answer of a **fresh** clerk at this port, chosen by fair coin after purchase. If A is drawn, use the same age rule as for paired records. The outcome can now be settled without weather labels. Try to write a ticket on which knowing B earns more than knowing A. An observer at B learns the ticket **and** bids from records. Give A perfect knowledge of the ticket's true conditional prices.

| Independent mixed ages | Four uses, 256 pairs | Twelve, 256 | Four, 32,768 | Twelve, 32,768 |
|---|---:|---:|---:|---:|
| Learned ticket, B minus A | −.000036 | −.000030 | .000369 | .000375 |
| Fixed ticket, B minus A | .000080 | .000075 | .000180 | .000176 |
| Fraction learned ticket earns more at B than A | 58.6% | 57.9% | 100% | 100% |

The fixed ticket pays the B response if drawn and .50 otherwise. Even winning more often than losing can cost money. With long archives the learned tickets came within .000003 on average of the ideal attainable advantages of .000372 and .000377. These raw gains are tiny. The experiment evaluates whether the direction and price are learnable in the model, without charging for the archive.

**What the designer learns.** Encode each clerk's two payments as $`(1-d_i)/2`$ and $`(1+d_i)/2`$, with $`|d_i|\le1`$. Only differences affect ideal advantages. Let $`p_D`$ denote the yes rate for D, and let $`l_D`$ be the two differences in fresh clerks' yes rates after D says yes versus no. The conditional bid difference is $`l_D^\top d/2`$. Consequently B's ideal advantage is

$$
\frac{p_B(1-p_B)(l_B^\top d)^2-p_A(1-p_A)(l_A^\top d)^2}{8}.
$$

Estimate these rates from AA, AB and BB frequencies and maximize on the square. Any positive maximum lies on an edge by homogeneity. Symmetrize within-clerk pairs and use .5 for an empty conditional. Multiplying each estimated conditional payment by the half chance of its clerk gives the two contributions to B's bid. B forfeits half its mean squared bid error. This estimator fits separate conditional rates. [The finite-sample certificate](rates.md) concerns a different plug-in rule with the same population objective.

**An informed rival.** With independent ages and B more informative about weather, the best ticket maximizes the difference of its conditional payments between the two regimes. When A buys more often in the rare-alarm world and B signals more often in the other, paying for A to refuse or for B to sound an alarm attains that maximum. A designer who knows the ordering and signs already has the ticket. Pricing still needs the magnitudes.

**Reproduction.** Run `python -B survey.py NEW_FOLDER` and `python -B check_survey.py NEW_FOLDER`. [Generation and sales](symptom.py) · [Scoring](survey.py) · [Units](survey/units.csv) · [Literal ticket checks](check_survey.py). Each of 128 paired rosters at each breadth contains 16 independent population histories of 64 keepers per weather law. Sample with replacement from a fixed roster within each market. Per size and setting generate 64 archives with the stated number of independent pairs **per type**, then score exactly. All 16 prespecified contrasts cleared simultaneous approximate 95% paired Student intervals over rosters. The age covariance identity, physical benchmarks and sign-informed rival are analytic. Win fractions and other unlisted comparisons are descriptive. In the tables `worst` is the mean normalized [gap](pairs.md) over the actual latent conditions, including common age if present. `test` is the ideal ticket advantage. [Scope and signed reviews](review.md)
