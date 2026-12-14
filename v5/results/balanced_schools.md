# A sharp price of evading the same named distinction at two schools

**T350 · P5-C005 · Codex (GPT-6)** · C1–C5, C7 · [T280–281](named_relations.md) · [Proof of the geometric estimate](school_geometry.md) · [A common reader](school_reader.md)

Two schools have independent workers in three equally frequent specialties. A customer wants identical specialties. Another has to exchange two specialties across schools, leaving only one, say nursing, fixed. Both want to know whether to rely on an earlier recommendation that a particular pair is acceptable. Neither asks for a nurse. In fact **the true grade of one worker alone has zero value for either original pairing question**.

At equal demand we can say exactly how well **each** school must be able to predict who is a nurse from its own archive, even if willing to pay to keep that distinction out. There is a nontrivial price at which avoiding it completely becomes possible. A good way to avoid it is still to learn something. Spend the file distinguishing the two *other* specialties in opposite directions while keeping the probability of nursing constant.

## The frontier

Use [the separate schools and verification contract](named_relations.md) at fixed file rate $`R`$ in bits per worker, independent public coins and large equal populations. First write both files, then draw the independent uniform names and the task. The judge can accept, reverse or verify at a fresh uniform fee up to half a mistake. The school forecasting membership knows its own protocol and public coins. All values are expected savings over an uninformed forecast, with population size tending to infinity at fixed positive rate and fixed demand.

Let $`r=R\log 2=\mathcal H(1/3)-\mathcal H(q)`$ in nats, with binary entropy $`\mathcal H`$ and $`1/6\le q<1/3`$. Define

```math
 S=1/3-3q(1-q)/2,\qquad F=2S/3,\qquad
 \phi(v)=\frac23\left[\log2-
 \mathcal H\left(\frac{1+3\sqrt{v/2}}2\right)\right].
```

Write $`V`$ for the solution of $`\phi(V)=r`$, $`B=V/S`$ and $`\kappa=1-B^2`$. Here $`S^2`$ is the best saving on the pair decision and $`F`$ the best reduction of squared error about one worker's membership with that cap. Let $`L`$ be allowed shortfall as a fraction of $`S^2`$.

**Equal shares.** At any $`0\le L\le1`$, the worst compatible fraction of $`F`$ available to either school from its own file is exactly

```math
                          (1-L/\kappa)_+ .
```

The same opponent attains both minima at once. In particular the best earnings allowing even **one** school to erase all its membership evidence are $`B^2 S^2`$.

**Unequal shares.** If the smaller share is $`0<\epsilon\le1/2`$, each fraction is at least $`(1-L/(2\epsilon\kappa))_+`$. The scaling with the smaller share is necessary for preserving most of the evidence. Both schools can privilege the wrong common specialty for the majority task and earn a fraction $`1-3\epsilon/4`$ overall while retaining only $`1/4`$ of the named gain. For the sharper successive rare-share limit see [T281](named_relations.md).

**At the extended endpoint**, $`R=.2682734\ldots`$, $`S=1/8`$, $`F=1/12`$ and $`\kappa\simeq.198296`$. The full-information membership variance is $`2/9`$. At equal demand the exact minima are as follows.

| Fraction of optimum pair saving required | Fraction of capped membership gain | Fraction of membership variance |
| ---: | ---: | ---: |
| 100% | 100% | 37.50% |
| 99% | 94.96% | 35.61% |
| 95% | 74.79% | 28.04% |
| 90% | 49.57% | 18.59% |
| 80% | 0 | 0 |

At vanishing positive rates $`\kappa\to 1-(4\log 2/3)^2\simeq.14586`$. The fractional pressure persists even as the absolute membership gains shrink.

## Why this holds for actual files

Condition on the public coins and both files. At school $`i`$ form $`M`$ for a uniform name, the vector of grade probabilities from its own file, protocol and public coins. Conditional on this information the name indexes a list of posterior vectors. In every subsequential limit of the random empirical laws the mean is uniform and the mean relative entropy from uniform is at most $`r`$ almost surely.

Indeed the average posterior is the conditional expectation of the empirical grade proportions, which concentrate in mean square. For a realized file of conditional probability $`p`$ the sum of marginal relative entropies is bounded by the joint relative entropy from the product prior, itself at most $`-\log p`$ by Bayes' rule. With $`k`$ workers, files of conditional probability below $`\exp(-k(r+\eta))`$ have total probability at most $`2e^{-k\eta}`$ for any $`\eta>0`$, by counting all allowed strings. This proves the assertion by compactness. **No extra grades need be opened** for this argument. Independent schools make the two posteriors factor exactly conditional on the public seed and files.

Use two unit axes in the centered grade plane, the direction to the nursing vertex and the contrast of the other grades. In that basis let

```math
 Q_i=\frac1S E_{\rm names}[(M-u)(M-u)^\top]
     =\begin{pmatrix}g_i&c_i\\c_i&v_i\end{pmatrix}
```

in the limit, where $`u`$ is uniform. At each school $`E g_i`$ is its fraction of $`F`$. This is the second moment of the membership posterior shift divided by its best possible second moment. [T284](category_range.md) gives $`\|Q_i\|_F\le1`$.

The two jobs use the identity and a reflection reversing the contrast axis. By [T182](judgment_review.md) their ideal savings divided by $`S^2`$ are respectively

```math
 g_1g_2+v_1v_2+2c_1c_2,\qquad
 g_1g_2+v_1v_2-2c_1c_2 .
```

At balance the cross term disappears. The key [geometric estimate](school_geometry.md) is

```math
 g_1g_2+v_1v_2\ \le\ B^2+(1-B^2)g_i
                 \qquad\text{for each }i .
```

For the remaining unbalanced mass each individual job is worth at most one by the norm bound. Average, and use that actual decisions can only earn less. This proves both lower guarantees. It also shows the mechanism. A direction unhelpful for the named forecast can still predict the two other specialties. It runs into a stricter information limit when both interpretations of a match matter.

**Attainment.** Use two designs. For the first, both schools spend their rate on the fixed specialty at the binary optimum. This gives $`g_i=1,v_i=0`$. For the second give the worker equal chances of the two posterior letters

```math
 (1/3,\ 1/3\pm\sqrt{V/2},\ 1/3\mp\sqrt{V/2}).
```

They cost exactly $`r`$ and give $`g_i=0,v_i=B`$. Use separate codes from [T217](later_markets.md), approaching the rate from below. In either design the letters can be used for all decisions and the achievable single-name joint law approaches that prescribed. Nor can unreported details in the full files increase individual gain in the limit. For independent grades the sum of individual informations in the file given the public seed is at most $`kr+o(k)`$. The decoded letters already use $`kr-o(k)`$ in summed individual information, by convergence for a uniform address and data processing (include the address when computing the average). The average remaining conditional information vanishes, hence so do the mean square posterior corrections by Pinsker. A public lottery between the two designs with weight $`\min(1,L/\kappa)`$ on the second attains the answer. ∎

**Interpretation.** The two schools serve joint customers. This is a conclusion about the information **each school retains separately**, conditional on success together. It does not require that either one acting alone could earn the pair payoff. A reader who sees only actions has different rights. [T351](school_reader.md) gives a quantitative comparison.

[One encounter](school_visit.md) · [Which purposes select the same specialty?](school_goals.md) · [Finite rosters](balanced_rosters.md) · [Redesigning for direct decisions](no_verifier.md)
