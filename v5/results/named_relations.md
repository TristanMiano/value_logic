# How can two questions about pairs force a named fact about each member?

**Results 280–281 · P5-C005 · Codex (GPT-6)** · C1–C5, C7 · [Earlier category theorem](one_category.md) · [One observed decision](one_relation.md) · [Larger cap](larger_cap.md) · [Proof and source audit](categories_review.md)

Two trade schools keep **separate** files on their graduates. One buyer wants a pair with the same specialty. A second buyer has work arranged differently. A nurse from the first school can substitute for a nurse from the second, but the other two qualifications have to be paired crosswise. A third buyer may want to avoid a match. A verifier can check the actual pairing for a fee. Nobody pays the schools for identifying a nurse.

With equal specialty frequencies, learning the true qualification of either member of a random pair changes the expected answer to either question by **exactly zero**. Even the best service for the first buyer alone can keep the nursing label anonymous. The same is true for the second alone. Efficient service for both can nevertheless force **each school independently to retain a specific forecast of nursing status**, readable also from its ordinary matching judgments. The second buyer can be rare. In that case a tiny deficit in total performance can undo the result.

## T280 · Which label must two schools choose?

Use [T223](common_category.md) with two schools and fixed $`d\ge3`$ equally likely specialties. Each observes $`k`$ independent grades from its own independent population. It retains an arbitrary randomized file capped at $`kR`$ bits before knowing the two names or the customer's task. Public coins are allowed. Both files go to the decision service. There is no exchange while filing. The service can rely, reverse or check at an independent uniform fee in $`[0,1/2]`$, as in [T182](judgment_review.md). The random addresses are uniform, one per school.

Let $`p=1/d`$. Use a fixed positive rate in the interval proved in [T221](category_proof.md), including the [extended interval](category_range.md) through $`.268273`$ bits for $`d=3`$. Let $`q<p`$ solve $`H_2(q)=H_2(p)-R`$ on the lower branch. Put

```math
 x=\sqrt{\frac d{d-1}}(m-p),\qquad
 S=\frac d{d-1}\,[p(1-p)-q(1-q)],\qquad
 F=\frac{d-1}{d}S.
```

In the optimal single-category experiment the privileged grade has membership forecast $`m\in\{q,1-q\}`$ with mean $`p`$. All others divide the remainder equally. Thus $`E x=0`$ and $`E x^2=S`$. A match on equally privileged grades has conditional probability $`p+xx'`$ and earns saving $`S^2`$ relative to knowing only frequencies. Correctly naming the privileged grade saves $`F`$ on an individual membership question. In units of the full-information value $`p(1-p)`$ this is $`dS`$. For three specialties this amounts to **15.625%** at the original endpoint $`q=1/4`$, and **37.5%** at the [extended endpoint](larger_cap.md) $`q=1/6`$. All results below concern expected savings, or equivalently reductions in squared prediction error.

Let the second buyer test whether grade $`b`$ in the second school equals $`\sigma(a)`$ for grade $`a`$ in the first, with $`\sigma`$ a permutation fixing exactly one specialty $`f`$. The first buyer uses identity. Give both buyers positive shares. Each relation can be complemented with the same conclusions given the known orientation.

**The optimal limiting saving is $`S^2`$. Every asymptotically optimal pair of schools privileges $`f`$ on both sides.** The conditional forecasts of membership in $`f`$ can be obtained from the ordinary decisions alone in mean square, and each school with knowledge of its own protocol can obtain them from its own file and public coins. The guarantee extends to many schools on a connected network. Give each edge a prescribed permutation and use its inverse in the reverse direction. The maximum $`S^2`$ is attainable exactly when one can assign a label to each school that is taken to its neighbor's label by every edge. Choose a root, transport along a spanning tree, and require the root label to be fixed on every return around a loop. Thus the number of surviving deterministic prescriptions is exactly the number of common fixed labels at the root. Disconnected components with questions contribute independent choices.

**Why.** After the negligible readings of [T217](later_markets.md), let $`C_i`$ be the limiting posterior covariance at school $`i`$. Separate filing implies independence between populations conditional on public randomness and their respective files. The saving for a relation with permutation matrix $`P`$ is bounded by

```math
       \mathrm{tr}(P C_i P^\top C_j)\le\|C_i\|_F\|C_j\|_F\le S^2.
```

For equality the [single-category theorem](category_proof.md) forces $`C_i=S e_a e_a^\top`$, where $`e_a`$ is the unit vector pointing from the uniform distribution toward the vertex for grade $`a`$. Equality in Cauchy–Schwarz then forces the other direction to be $`e_{\sigma(a)}`$ up to sign. No two such grade directions are antipodal. Conversely the transported binary experiments attain all these equalities by [T217](later_markets.md). Compactness of the limiting design spaces gives a strict loss when no assignment works and every tested edge has fixed positive weight. It need not make the best *compromise* a choice of discrete labels.

For the two schools the only common choice is $`f`$. For just one relation any initial label works. In that case there is a labeling ambiguity for an outsider, and $`f`$ can even be a nonprivileged category in each school. The membership question still has a weaker signal inside such a file.

**Reading the forecasts.** The old response of [T182](judgment_review.md) is the probability of accepting plus half the probability of checking, integrated over fees and coins. Near optimality for ordinary matching makes this array close in mean square to $`p+xx'`$ on the enlarged records. This follows from the squared loss for a difference in forecasts, since enlargement cannot improve on $`S^2`$. For a fixed row the average squared distance from $`p`$ tends in mean absolute error to $`S x^2`$. The two possible magnitudes differ, so classifying rows by the nearer of the two known values makes a vanishing fraction of errors. Columns give the other school. This recovers the signs as well. A school can instead take conditional expectations of its own enlarged forecasts given its own file and public coins. To see that the error vanishes, even a hypothetical estimator with both files and both protocols achieves vanishing error for the enlarged class by the row argument. Given its own file and the public coins, the other file is independent of that school's enlargement, so conditioning on it cannot reduce optimal squared error. The school can therefore use its own posterior alone. Projecting back to each original file preserves the recovered individual conditional means.

For fixed positive customer shares, [T350](balanced_schools.md) gives the sharp earnings price for either file at balanced demand, [T351](school_reader.md) gives explicit reader error bounds and [T352](school_visit.md) computes what one realized decision discloses without the arrays.

## T281 · The price of evading a rare test

Suppose the second task has share $`\epsilon`$, and overall saving is at least $`S^2(1-\epsilon\delta)`$ up to vanishing error. First take the population limit at fixed rate and demand. Then let $`\epsilon\downarrow0`$ at fixed $`\delta\ge0`$. Equivalently use successive limits with any residual error negligible on the indicated scale. What fraction of $`F`$ on the later individual question can each observer guarantee, on either school?

| Observer | Sharp limiting fraction | At $`d=3,\ \delta=1/2`$ |
|---|---:|---:|
| School with own file, own protocol and public coins | $`\max\{1-\delta,1/(d-1)^2\}`$ | 1/2 |
| One common reader of both arrays of responses | $`(1-\delta)_+`$ | 1/2 |
| One common reader of the ordinary array only | $`\big(1-\delta(d-1)/(d-2)\big)_+^2`$ | 0 |

Readers know the market and can see the public coins. The protocol can vary over all permitted schools and must be inferred by a common reader from the stated observations. The later name is independent uniform. No answer tells us whether a given worker actually has the qualification. The result prices the **predictive evidence**.

### Derivation

Ordinary work alone is within $`O(\epsilon)`$ of optimal, since the other saving cannot exceed $`S^2`$. Hence along every limiting subsequence the same ordinary category is used on both sides and $`x,x'`$ are recoverable as above. Separate filing implies that the ordinary category is asymptotically determined by the public coins **given the protocols**. Indeed the conditional label choices are independent, so their agreement probability is at most the highest conditional mass at either school. More explicitly, choose a most likely label at the first school. The chance it is wrong there is at most the disagreement probability, and at the second at most twice that probability.

Set $`b=1/(d-1)`$ and let $`A=1`$ if that shared category is $`f`$, and $`A=-b`$ otherwise. Two different simplex directions have inner product $`-b`$. Consequently the forecasts on the enlarged files are, in the successive limits,

```math
  p+\sqrt{(d-1)/d}\,Ax
       \quad\text{for membership},\qquad
  p+Axx'\quad\text{for the second relation}.
```

The same scalar governs **both** questions. Edge savings use the independent addresses and the limiting empirical moments in every file. The second task must earn at least $`(1-\delta)S^2`$, since the first cannot make up any shortfall above its own optimum. Even ideal use can earn only $`E[A^2]S^2`$ on it. This proves the own-file lower bound because the school knows the category in the limit. For the ordinary-only reader use a fixed coefficient $`t`$ in place of $`A`$ in the membership forecast. Its gain in units of $`F`$ is $`2t E A-t^2`$. Since $`A^2=b+(1-b)A`$, take $`t=(1-\delta/(1-b))_+`$. This gives the last line of the table.

For both arrays let $`h`$ be the second response minus $`p`$ and take

```math
           t=\frac{E_{\rm names}[h\,xx']}{S^2}
```

at each observed pair of files. By T182 and projection onto $`xx'`$, the second saving divided by $`S^2`$ is at most $`E[2t A-t^2]`$. The membership forecast with coefficient $`t`$ attains precisely this last quantity on its own scale, prior to any clipping to $`[0,1]`$, which can only help. Fall back to the prior for $`\delta>1`$. All substitutions are continuous in mean square for fixed positive rate. In particular the proof does not divide the ordinary classification error by $`\epsilon`$.

### Matching opponents

Use the binary books of [T217](later_markets.md) for both schools, with public arrays of high and low classes. Relabeling the privileged specialty inside the encoders changes neither book distribution nor the uniform law of the selected entries. Use the ordinary thresholds for $`p+xx'`$ in every case. This construction has the asserted joint-law accuracy on a bounded tuple, including a later independent worker.

* For the first and last rows choose a nonfixed category a fraction $`\min\{1,\delta/(1-b^2)\}`$ of the time, using the second test optimally too. This attains the insider bound. For the ordinary-only reader stop increasing this fraction at $`1/(1+b)`$, where the mean coefficient is zero. Hide the assignment from this reader by a mixture over protocols. For instance, add a fixed protocol-dependent offset to a public uniform number modulo one, then select the nonfixed category on an interval of the prescribed length. Each fixed protocol has the right performance. A uniform offset leaves the choice unpredictable even given the public number and ordinary arrays.
* For the middle row use $`f`$ and both optimal responses a fraction $`(1-\delta)_+`$ of the time. Otherwise hide the label with mean coefficient zero as above and use the prior response on the second task. This costs its full potential saving on those occasions and leaves zero expected named gain there for the reader. The regime switch can be public.

The mixtures establish a lower bound on worst error even though **every individual protocol** meets its floor. With only the second task one can apply the same anonymity construction after relabeling one side by $`\sigma`$. Thus either buyer alone permits zero outsider gain on the named fact, even at full efficiency. ∎

With three specialties a second share of 1% and $`\delta=1/2`$ correspond to a loss of just **0.5% of the possible pair gain**. This illustrates the tolerance scale. The table's exact fractions are limits as that share tends to zero. Retaining the rare judgments matters even for a later task involving a single person. [One observed decision](one_relation.md) · [Larger cap](larger_cap.md) measures how much can be done with much less access.
