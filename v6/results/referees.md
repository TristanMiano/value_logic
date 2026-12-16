# Can a judge learn whom to trust without the answers?

**Results 374–379 · P6-C003 · Codex (GPT-6)** · [Plan](../notebook/P6-C003/referee_plan.md) · [Network](../notebook/P6-C003/referee.py) · [Evaluation](../notebook/P6-C003/verdict.py) · [Analysis](../notebook/P6-C003/verdict_report.py) · [Literature, data and license](../notebook/P6-C003/reading.md)

## 374 · A transfer of purpose

Two people disagree about a picture. A publisher gets a dollar if the answer it chooses matches **another person's** opinion. Later the client changes. The publisher now earns that dollar only for matching **the dataset reference**. Can it keep using the same judgment? Can it also decide among three conflicting reports after practicing only on pairs?

**Yes, with a considerable gap to seeing the remaining voters.** A network trained to resolve the social wager chose the benchmark answer about as often as the corresponding network trained directly for that task. A much easier-to-compute time rule was substantially weaker. A model predicting all possible opinions was competitive. Human class judgments and response times are recorded. The publisher, markets and prices are simulated.

Use the [CIFAR-10H release](https://github.com/jcpeterson/cifar-10h/tree/389f22d9d300ec71a4c44735d46f550c94b957ab) of [Peterson, Battleday, Griffiths & Russakovsky](https://arxiv.org/abs/1908.07086), under its [license](https://github.com/jcpeterson/cifar-10h/blob/389f22d9d300ec71a4c44735d46f550c94b957ab/LICENSE.txt). Use only response data, no images. The benchmark is a fallible external reference, especially on contested pictures. The present use of a dispute is different from the [earlier anonymous test of buying one bit](../../v5/notebook/P5-C005/votes_plan.md). Here a network can assess an individual report and apply the result to another set of rivals.

[Screen and sort](../notebook/P6-C003/panels.py) as specified in the plan. The official aggregate count check passes using at least eight of ten attention checks correct. Of 10,000 images use 1,000 for personal baselines, 4,000 to fit the networks, 2,500 for evaluation I and 2,500 held for evaluation II. There are 2,249 fitting images with disputes. After excluding all attention trials, the features for a report are its answer class, response time, a personal median, relative time, position in the session and typical agreement with others on baseline items. No participant identifiers as features. Nonpositive times are replaced with the personal median. The protocol is retrospective. Baselines can include later responses on other images.

## 375 · How a judgment of another judgment is trained

[Draw an eligible image uniformly](../notebook/P6-C003/dissent.py), then a uniform pair of reports with different labels on that image, in random order. If the reported classes have counts $`k_i,k_j`$ among $`n`$ recorded opinions, the expected difference in peer payoff is

```math
             D_{ij}=\frac{k_i-k_j}{n-2}.
```

Each selected class loses one vote before sampling the outsider. Use a shared two-layer 24-unit SiLU encoder and learn one scalar $`v(x)`$ with squared loss on $`v(x)-v(y)-D_{ij}`$. A constant added to every score has no effect. The scorer receives no direct target for the reliability of an individual. At application it chooses the claim with the higher score. The architecture imposes that comparison. The meaning that fits, how much transfers, and whether a [less restricted network](one_referee.md) uses a similar computation are further questions.

Use 12 independent initializations per method and 1,200 updates at 128 comparisons per update. Every supervised quantity for the peer judge can be calculated without the ordinary references, conditional on the published screening. The training data include many extra opinions per image. Only the offered claims and their features are seen on a new case. Enumerate every pair with different labels, and every trio with all labels different, averaging uniformly within each eligible image and then across those images. On a trio use the largest scalar, or the largest sum of pair advantages for the contextual methods. No trio was a training decision. A tie splits the payoff evenly. Report the average of individual models' performances, with no voting ensemble.

## 376 · What transferred

Percent matching the benchmark. Evaluation I uses 249,873 pairs from 1,419 images and 451,843 trios from 581. Evaluation II uses 246,860 pairs from 1,390 images and 437,508 trios from 583. The same respondents and trained networks can span both tests. The large number of combinations is not a count of independent observations.

| Publisher | Pair I | Pair II | Trio I | Trio II |
|---|---:|---:|---:|---:|
| Choose uniformly | 49.01 | 49.03 | 32.77 | 32.85 |
| [Follow the faster answer](https://doi.org/10.2139/ssrn.4959736) | 59.35 | 59.46 | 46.94 | 46.00 |
| Faster relative to personal median | 58.11 | 59.17 | 45.28 | 45.97 |
| Higher baseline agreement | 58.26 | 58.05 | 39.38 | 41.03 |
| Time features only, trained comparison | 64.02 | 64.18 | 50.36 | 50.19 |
| Without time features | 61.27 | 60.81 | 46.24 | 45.66 |
| Single-report match probability | 62.72 | 62.64 | 48.08 | 47.63 |
| Independent product of single-report forecasts | 61.49 | 61.74 | **56.47** | **56.47** |
| Predict all ten peer classes from the pair | 68.07 | 67.07 | 55.40 | 55.27 |
| **Peer comparison, one value per report** | **68.65** | **68.54** | **55.73** | **56.12** |
| Same with one peer sampled per visit | 68.63 | 68.52 | 55.72 | 56.12 |
| Peer comparison, contextual | 68.67 | 68.52 | 55.88 | 56.35 |
| Benchmark-trained, one value per report | 68.75 | 68.56 | 56.12 | 56.62 |
| Benchmark-trained, contextual | 68.78 | 68.53 | 56.36 | 56.79 |
| Given the remaining vote counts, choose their favorite on offer | 97.16 | 96.95 | 96.46 | 96.27 |
| Given the benchmark, choose it if on offer | 98.03 | 98.07 | 98.32 | 98.55 |

The first forecast of all ten classes uses a product of separate predictions divided by the class prior for each factor after the first, as if independent given the outsider's class. It uses uniformly sampled single reports from the fitting items, including undisputed items. The joint version observes exactly the same training pair and peer frequencies available to the scalar model and uses categorical log loss. It chooses by the predicted probability of each offered answer. The scalar model is itself predicting a contrast of two probabilities. A targeted probability forecaster can be identical to it.

In evaluation II the original peer wager pays the scalar judge 65.94¢ per pair versus 47.96¢ random, 57.37¢ following speed and 92.43¢ with the rest of the votes. The changed benchmark wager pays 68.54¢ versus 49.03¢ random and 59.46¢ following speed. The method wins substantially over simple rules. A model given the many remaining opinions at application could do much better. No price is attached here to acquiring the original data.

## 377 · Strength of the comparisons

Pair accuracy for the peer score on evaluation I went from 50.10% at initialization through 65.90% at 100, 68.07% at 400 and 68.65% at 1,200. The corresponding full forecast went from 49.96% through 59.75%, 66.63% and 68.07%. Equal steps and examples need not mean equal computation. Peer-score final accuracy ranged from 68.46% to 68.85% across the twelve fits on I, 68.26% to 68.80% on II.

The following are paired differences of mean reference earnings in cents, including the predeclared offsets, with Student intervals across eligible items at .05/10 in each test. The same ten comparisons applied to II give a check on new images. Percentile resampling by item agrees on directions and which intervals include zero. These are conditional sensitivity intervals. Training data, workers and the public source are shared, and previous work already studied overall disagreement on this corpus.

| Forecast for the peer value | I | II |
|---|---:|---:|
| Pair over uniform, less 5¢ | 14.64 [12.81,16.47] | 14.51 [12.57,16.45] |
| Pair over speed | 9.31 [7.10,11.51] | 9.08 [6.75,11.42] |
| Pair over benchmark-trained, plus 2.5¢ | 2.41 [2.15,2.67] | 2.48 [2.22,2.74] |
| Trio over uniform, less 5¢ | 17.96 [14.91,21.01] | 18.27 [15.11,21.43] |
| Trio over speed | 8.79 [5.43,12.15] | 10.12 [6.70,13.54] |
| Trio over benchmark-trained, plus 2.5¢ | 2.12 [1.59,2.64] | 2.00 [1.54,2.47] |
| Pair over relative time | 10.54 [8.18,12.91] | 9.38 [7.01,11.74] |
| Pair over full joint forecast | .59 [−.52,1.69] | 1.47 [.34,2.61] |
| Pair over omitting time features | 7.39 [5.65,9.13] | 7.74 [5.99,9.48] |
| Pair improvement from step 100 | 2.75 [1.59,3.92] | 2.70 [1.46,3.94] |

The proposed advantage over the full forecast was inconclusive on I and positive on II. The unrestricted pair judge was just as capable. The single-report product transported particularly well to trios. There is no uniform preference between prediction and appraisal here. The useful principle is that one can train on one reason to favor a witness and still get a good decision under another.

## 378 · When should this work?

Given all decision features, let $`G`$ be the conditional expected difference in benchmark payoffs. Let $`P`$ be the corresponding difference for a further vote. On a pair we need their signs to agree wherever the benchmark cares, with the appropriate treatment of ties. For example, if conditional on the benchmark and those features a further vote selects the reference with probability $`a`$ and each other class with probability $`(1-a)/9`$, with the same $`a>1/10`$ for every possible reference, then $`P=(10a-1)G/9`$. More generally if $`P=\lambda G+b`$ with $`\lambda>0`$, choosing by an approximation $`\hat P`$ can lose on the reference by at most

```math
        \frac{|\hat P-P|+|b|}{\lambda}.
```

On a wrong sign the numerator must already be at least $`\lambda|G|`$. Take expectations with the actual conditional margins. Wrong consensus can make the offset decisive. The empirical result measures what survived the particular change of client. It does not establish symmetric errors, honesty under incentives or the truth of a popular answer.

## 379 · A pair error can be amplified by a factor of exactly $`2n-3`$

This part concerns **one image** with $`n`$ responses and at least three represented classes. Count one unit of regret if the benchmark is among the offered claims but a different answer is chosen. Use a common scalar score per report and break ties by independent continuous priorities shared across subset comparisons. This realizes uniform ties. Let $`L_2,L_3`$ denote mean regret under uniform distinct-label pairs and trios respectively.

There are $`e_2`$ such pairs and $`e_3`$ trios, the elementary symmetric sums of the class counts. A particular pair drawn as a random edge of a random trio is overrepresented relative to a uniform pair by

```math
       w=\frac{e_2(n-k_i-k_j)}{3e_3}.
```

This follows by counting possible third reports. If $`L_{2,w}`$ averages the pair loss times $`w`$ under the original pair draw, then

```math
  \tfrac32 L_{2,w}\le L_3\le 3 L_{2,w}\le (2n-3)L_2.
```

The first two inequalities count the lost edges. When the right answer is available and loses the trio, it loses either one or two edges. Otherwise none with that answer available are lost. For the last step let $`a,b`$ be the two class counts, $`s=n-a-b`$, and $`u,v`$ the second and third symmetric sums of the remaining counts. Then

```math
 e_2=ab+(a+b)s+u,\qquad e_3=abs+(a+b)u+v.
```

We have $`s[ab+(a+b)s]\le(1+2s)abs`$ since $`1/a+1/b\le2`$. Also $`su\le(1+2s)(a+b)u`$ and $`1+2s\le2n-3`$. This proves the bound. It is sharp. Use counts $`n-2,1,1`$ with the benchmark a singleton. Rank the other singleton above it and all members of the majority below it. Just one of $`2n-3`$ pairs loses, yet every trio loses. The conclusion applies to winners of one ranking, not arbitrary judgments that change in a larger panel.

In the actual [panel audit](../notebook/P6-C003/panel_shift.py), the largest individual weight was 37.67 on each slice. For the peer score on II the pair regret .2952 becomes .2707 when restricted to images with trios, then **.1847** for an edge of a trio. Despite that favorable shift, the extra competition raises trio regret to .4243. Truncating the upper bound at one per image gives .5180. Corresponding numbers on I are .2937, .2663, .1827, .4258 and .5166. Counting pair quality alone misses both the change of population and the effect of needing to beat more than one rival.
