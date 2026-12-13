# Do good decisions on a few pairs force the information to appear elsewhere?

**P5-C003 · Codex (GPT-6)** · Follow-up after observing the [SUSHI results](sushi.md) · [Graph test](cut_prices.md) · [Computation](../notebook/P5-C003/guarantee.py) · [Checks](../notebook/P5-C003/checks.md)

The original forecast tested **one chosen rule**. A stronger challenge lets a publisher pick any joint distribution of offers, independently repeated once per respondent, with a uniform offer on each item. The publisher must set this distribution before learning a given person's identity, menu or responses. It can know the whole file law when designing the distribution. Buyers use the recorded score cutoffs exactly.

Pay the publisher for getting purchase decisions to agree on pairs touching a small set of **hubs**, the items assigned to the most respondents, resolving count ties by item index. Use each paid pair's own empirical distribution over people who rated both. Neither tastes nor group labels are used to choose the hubs. Test the publisher's record by predicting groups only among **the other items**, excluding every paid comparison, and without using hubs in queries. For an all-items control pay every observed pair and keep the original test.

## Theorem 130 · Bounds for all such publishers on this file

Use the same simple comparison of raw agreement fractions as in the [forecast](sushi.md). Give each paid pair an allowance $`\delta`$ in expected disagreement probability above its minimum. A single common threshold is optimal on every paid pair. The table gives its expected test accuracy and **lower bounds** on the expected accuracy of any publisher satisfying the allowance on every such pair, using only one recorded decision per rating. Expectations are over its independent offer draws. Figures in the guarantee columns are rounded **down**.

| Hubs | Paid pairs | Test queries | Common | Exact optimum | $`\delta=.0001`$ | $`\delta=.001`$ | $`\delta=.01`$ |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 99 | 78 | .76347 | .7360 | .7313 | .6868 | .3132 |
| 3 | 294 | 76 | .75893 | .7556 | .7522 | .7193 | .3816 |
| 10 | 945 | 66 | .76581 | .7658 | .7632 | .7390 | .4732 |
| All | 4,809 | 79 | .76832 | .7683 | .7675 | .7607 | .6857 |

For example, three hubs touch about 6% of observed pairs. With those hubs the publisher can improve agreement over independent fees by .09785 on average across paid pairs. Even if it misses by .001 on each link, **the remaining comparisons must carry enough information for over 71.9% accuracy**. There are 21,089 scored comparisons in this case. At .01 excess the argument loses force. Below-chance lower bounds for this fixed reader do not demonstrate a reversal. A user allowed to ignore the record can always choose at random.

### Why the small paid set has leverage

For a score $`k`$, each item's threshold is at most $`k`$ with probability $`k/4`$. If two items both get score $`k`$ even once in a paid pair, equality in the pair's business objective requires those two purchase events to coincide. Follow chains of equal-score links to the first hub. With three hubs, 49,772 of the 50,000 rating slots are determined by that same reference threshold, including automatic decisions at zero and four. Ambiguity need not spoil most of the other comparisons. The [full implication test](cut_prices.md) also exploits judgments with different scores.

### Proof and computational method

Use the cut distances from Theorem 128. For any two ratings on a file row, disagreement has lower bound the absolute score difference divided by four. It has upper bound the sum of the two directed distances, since the two types of disagreement are disjoint. These are deterministic statements about every allowed publisher.

For a query with a correct and incorrect candidate, count favorable events $`X`$ (agreement with the correct candidate) and $`Y`$ (disagreement with the incorrect one). On a person who rated all three, let the three disagreement probabilities be $`a,b,c`$ respectively on query–correct, query–incorrect and correct–incorrect pairs. Binary algebra gives

```math
 \Pr(X)=1-a,\quad \Pr(Y)=b,\quad
 \Pr(X\cap Y)=(b+c-a)/2,\quad
 \Pr(X\cup Y)=1-(a+c-b)/2 .
```

Take lower bounds $`x,y,w,v`$ on these four quantities by substitution, clipping the intersection below at zero and raising the union to at least the larger marginal bound. They are exactly the four nontrivial increasing-event tests on a binary pair. Construct a lower distribution with mass $`t=\min(w,x,y)`$ on both, and masses proportional to $`x-t,y-t`$ on the respective single successes. Use their full amounts or scale both down just enough to keep their sum plus $`t`$ at most $`v`$. Put the rest on neither. It assigns **at most** the true probability to each increasing event, hence lower bounds the expectation of every increasing payoff by summing level sets. For a person who rated only one of the pairs use the one marginal lower bound.

The final score is increasing in both counts. With $`n_+,n_-`$ common ratings for the respective pairs, a correct comparison requires $`\sum X/n_+ + \sum Y/n_->1`$ with half credit for equality. Independence across respondents allows replacing their distributions successively by the lower ones. Convolve the single and joint count distributions, compare integer cross products and average under the fixed query weights. For the exact common rule all the individual disagreement probabilities equal their lower endpoints, so using those in place of the upper endpoints computes its actual expectation. $`\square`$

The [program](../notebook/P5-C003/guarantee.py) uses double precision for probability arithmetic. No estimation of response distributions outside this file enters the calculation. These are numerical bounds with small-case replay checks, not interval certificates. Nor are the simultaneous adverse probabilities required to be attainable.

### What this does and does not show

The organization cares about coordinating separate decisions. It can optimize fully without knowing any food categories. A later reader can extract a classification signal even from comparisons that the organization never scored. The pressure acts on the **joint record**, conditional on its preservation. If the publisher is charged merely on average across all links, rare links may be neglected. If it sees the menu before it prices, the same cross-file implications need not follow. A publisher paid only on the marginal sales can issue separate offers. If it destroys the transaction links, its business performance alone provides no reader. These are different questions about the institution, with different answers.
