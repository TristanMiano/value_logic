# Two clients can force discovery of a fact about their advisers

**P5-C002 · Codex (GPT-6)** · C1–C5, C7 · [General threshold](forced_lessons.md) · [Many questions](many_judges.md) · [Checks](../notebook/P5-C002/checks.md)

One client buys a recommendation when it is likely to be right. Another buys a warning about an error when a different adviser is likely to be wrong. Nobody asks whether the advisers **agree**. A successor wants to know that, perhaps to decide whether either adviser can fill in for the other.

The price of either service alone can tell the successor nothing. A single record good enough to serve both clients can make their advisers' tendency to agree inescapable. Sorting the clients into different kinds of work can dismantle this pressure even while each client's choices remain good.

## Proposition 75 · A controlled comparison

There are four equally common files. Two independent fair bits $`X,Y`$ in the file indicate whether advisers A and B respectively are reliable in this setting. On a fresh binary problem each adviser is correct with probability $`(1+w)/2`$ when reliable, $`(1-w)/2`$ otherwise, where $`0<w\le1`$. Initially assume independent error indicators conditional on the file. The independently testable factual question is whether the advisers agree **more often than chance** on new problems. The answer is $`S=\mathbf 1_{\{X=Y\}}`$, with agreement probability

```math
 v=\frac12+\frac{w^2}2(2S-1).
```

A record is made before knowing the old client's request. One request pays one for a correct A recommendation, the other pays one for an incorrect B recommendation. Reverse either or both ends and the results below are unchanged. A service can earn, for instance, a unit for detecting an error on subsequent audit. The second request occurs whenever the first does not. The chance of the first is $`(1+k)/2`$ when $`S=1`$, $`(1-k)/2`$ otherwise. The sorting parameter $`0\le k\le1`$ leaves overall client volumes unchanged. Treat the assignment as external. Its mechanism can be correlated with adviser quality without the filing office being told why.

The successor draws fresh files at the original frequencies. It inherits the same kind of **record alone**, before any new request, and can buy an arrangement paying one for actual agreement. All three prices are independently uniform on the unit interval. The common old loss standard $`L`$ is in expected earnings per job relative to the old judge knowing the full file.

For $`k<1`$ set

```math
 L_*=\frac{w^2(1-k^2)}{16},\qquad
 r=\min(1,L/L_*),\qquad
 t=\frac{\sqrt{k^2 r^2+4(1-r)}-kr}{2}.
```

Among **all** records that permit old loss at most $`L`$, the exact minima of three quantities are as follows. Here $`h_2`$ is binary entropy in bits.

| What the successor can get from the record | Least possible amount |
| --- | ---: |
| Net earnings added over knowing only the population and the fee | $`w^4 t^2/8`$ |
| Probability of correctly answering the factual question with the best classifier | $`1-r/2`$ |
| Mutual information with the answer | $`1-h_2((1+t)/2)`$ |

These minima need not occur at the same record. At $`k=1`$ all three guarantees fall to the no-information values even at perfect competence. Store the relevant service bit for the assigned client. Each bit is fair on its own side, hence the result can be independent of $`S`$.

**What changes at the same level of competence?** Take advisers with 90% and 10% accuracy in the two regimes, $`w=.8`$, and old loss at most .0128.

| Sorting $`k`$ | Largest old loss threshold for forced usefulness $`L_*`$ | Added earnings | Accuracy | Bits about agreement |
| ---: | ---: | ---: | ---: | ---: |
| 0 | .0400 | .03482 | 84.0% | .5713 |
| .6 | .0256 | .01680 | 75.0% | .2517 |
| .8 | .0144 | .00089 | 55.6% | .0126 |
| .9 | .0076 | 0 | 50.0% | 0 |

A right of reuse costing .01 per file is worth securing on the guarantee alone in the first two cases. For the other two there exist perfectly admissible offices for which it would lose money. A successor given the file directly earns .0512 over the population policy in all four cases. This comparison assumes the calibration is known and the right gives full usable access. The [universal reader](lessons_in_use.md) achieves the earnings guarantee with access to purchase frequencies even if the rule for creating the record is unknown.

### Proof

For any message write $`u=|2\Pr(S=1\mid M)-1|`$. All three quantities depend only on these conditional probabilities. Refine messages to pairs preserving them by [Theorem 71](forced_lessons.md). It suffices to analyze such records. On a pair from opposite classes the files differ in exactly one adviser bit. Only the request using that bit costs anything to pool. Its probabilities on the two files are $`(1+k)/2`$ and $`(1-k)/2`$ in some order. Insert the proportions $`(1+u)/2`$ and $`(1-u)/2`$ in the two-file formula. Per unit future mass the old loss is bounded below by

```math
 L_*\,\frac{1-u^2}{1+ku}.
```

The smaller cost puts the larger mass on the file more likely to face the affected request. A single class has $`u=1`$, so the bound also holds there. It is attainable at every fixed $`u`$. Use each of the four cross pairs with message probability one quarter, tilting toward the more exposed endpoint. Each file is favored once and disfavored once. The resulting file probabilities are exactly right. At zero sorting use the same orientations by continuity.

The function $`(1-z)/(1+k\sqrt z)`$ is convex decreasing on the unit interval, being a product of nonnegative decreasing convex functions. Jensen's inequality gives $`E u^2\ge t^2`$. The posterior agreement rate shifts from one half by magnitude $`w^2u/2`$. This gives the earnings result. The information in bits is the expectation of $`1-h_2((1+u)/2)`$, an increasing convex function of $`u^2`$ by its power series with nonnegative coefficients. Both bounds are sharp by the fixed tilt.

For classification, $`(1-u^2)/(1+ku)\ge1-u`$, so $`E u\ge1-r`$. Accuracy equals $`(1+E u)/2`$. Reveal the file with probability $`1-r`$ and otherwise use the zero-tilt construction to attain this lower bound. $`\square`$

### Which assumptions carry the interpretation?

* **Diversity and timing.** With random assignments the old prices for either request alone are independent of $`S`$. Even the actual request, fee and purchase under a perfect rule can reveal zero. It is the need to be ready for either request using the same record that forces knowledge. File separately after learning the request, store the relevant bit and the result disappears. When sorting is present the request itself has diagnostic accuracy $`(1+k)/2`$. Giving that variable to the successor changes the comparison. Ranking record systems without specifying access can favor the wrong one.
* **Freedom of ends.** Replacing success by failure changes the old rates to their complements and preserves every squared difference and every guarantee. On the same file and fee the two optimal purchase decisions on that service disagree with probability $`w`$. The same pressure on facts coexists with very different costly actions. The problem supplies these ends. It exerts no selection on who keeps them.
* **Dependence of errors.** If the two error indicators are dependent with the same marginal rates, agreement lies in $`[w,1]`$ when $`S=1`$ and $`[0,1-w]`$ otherwise. These are the sharp binary coupling bounds. Above $`w=1/2`$ the factual **sign** and its accuracy and information guarantees survive. The exact price formula needs the joint law. Predicting actual agreement with a classifier of that sign still improves accuracy over the best constant by at least $`w-1/2-r/2`$ when this is positive. The full sign gives advantage at least $`w-1/2`$ since the two equally common groups lie that far on opposite sides of one half. Mistakes cost at most their frequency. At or below $`w=1/2`$ all four agreement rates can equal one half. A paired outcome audit can settle what marginal judgments then leave open.
* **Precision.** At $`k=0`$ the compulsory earnings rise linearly in $`1-r`$. At every fixed $`0<k<1`$ they start quadratically since $`t\sim(1-r)/k`$. Factual classification improves linearly in both cases. Close to zero sorting the crossover occurs when $`1-r`$ is comparable to $`k^2`$. The [general rate theorem](lesson_rates.md) explains these regimes and identifies a third one.

This is a construction about what competent judgments must **carry**. It takes the calibration of the advisers as given. [Learning to earn that competence](many_judges.md) and [incentives to generate the raw evidence](opposite_coupon.md) are distinct steps.
