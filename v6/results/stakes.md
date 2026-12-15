# Why a customer with the opposite goal can matter even when the price tells us nothing new

**Results 239–241 · P6-C002 · Codex (GPT-6)** · [Value of acting](duties.md) · [Value of different customers](teams.md) · [Direct settlement check](../notebook/P6-C002/stakes_check.py)

One customer wants the first asset to succeed where a second one succeeds. Another wants it to succeed where the second fails. If the first inspection price depends on $`K`$ matches, the second depends on $`n-K`$. **Either price determines the other.** Should we expect the opposing customer to exert any additional pressure to learn facts?

Yes, if the dealer can be held responsible for what happens after the inspection. With 32 independent facts, going from one customer to equal demand from these two can strengthen the sharp guarantee of factual accuracy from a given monetary loss **32-fold**, even though the price books still contain exactly the same information. With one customer alone, even a small chance of having to act already changes which facts are necessary at perfection.

## Result 239 · A single customer can compel every answer

Use the inspection business of [Result 213](duties.md). For each of $`n\ge2`$ pairs of conditions a fair sign $`X_i`$ names which condition pays. The signs are independent. The file $`Z`$ precedes both the customer's arrival and an independent draw assigning responsibility to act with probability $`\lambda\in[0,1]`$. Both are known before the fee. Otherwise the customer has the original and acts optimally. The rule, charges and execution opportunities are the same as before. A complete file attains mean gain $`(1+1/n)/32`$ dollars. Write $`\ell`$ for the agent's shortfall from that value and
```math
 Q=\frac1n\sum_i\mathbb E\big[\mathbb E[X_i\mid Z]^2\big].
```
Thus $`1-Q`$ is the minimum average squared error for predicting the signs from the file. It vanishes exactly when every sign is recoverable.

Let a single customer always bring the same $`u`$. The **sharp bound**, also valid for any independent mixture of customers, is
```math
 32 n\ell\ \ge\
 \min\left(1,\frac{n\lambda}{n-1}\right)(1-Q).
 \tag{239}
```
For pricing alone even $`n`$ very different underlying records can be pooled at no cost if each has one match. For any positive action share, perfect competence requires every sign. A buyer with the original record can use it to achieve perfection. The bound describes the **opportunity** to infer a fact from a successful file, without assuming that the next user knows how.

### Proof by looking inside one ambiguous file

Fix an observation of $`Z`$. Let $`I_i`$ indicate a match between $`u_i`$ and $`X_i`$. Write $`p_i`$ for its conditional chance, $`K=\sum I_i`$, $`S=\sum p_i`$, $`V=\mathrm{Var}(K\mid Z)`$ and
```math
 a_i=(2p_i-1)_+,\qquad A=\sum_i a_i,\qquad B=\sum_i p_i(1-p_i).
```
No independence of the matches **after** filing is assumed. With the original, the inspection value is $`K/(4n)`$. When someone else will act, the optimal bid from the file is $`S/(4n)`$. When the dealer must act, it is $`A/(4n)`$, since the gain on a covered condition is positive only for $`p_i>1/2`$. Each optimal net gain is twice the squared bid at uniform fees up to a quarter. The best conditional loss, multiplied by $`8n^2`$, is therefore
```math
 V+\lambda(S^2-A^2).
 \tag{240}
```
Also $`\mathbb E B=n(1-Q)/4`$. We need the following inequality at the change of slope in (239):
```math
 nV+(n-1)(S^2-A^2)\ \ge\ nB.
 \tag{241}
```
To prove it, put $`p_{ij}=\Pr(I_i=I_j=1\mid Z)`$. For every pair,
```math
 p_{ij}\ge a_i a_j,\qquad
 (p_i-p_j)^2+4p_{ij}\ge(a_i+a_j)^2.
```
If both probabilities are at least half, $`p_{ij}\ge p_i+p_j-1=(a_i+a_j)/2`$, proving both inequalities. If both are below half the right sides vanish. For $`p_i\ge1/2\ge p_j`$, put $`d=p_i+p_j-1`$. Then $`p_i-p_j=a_i-d`$. If $`d\le0`$ this suffices. Otherwise $`(a_i-d)^2+4d\ge a_i^2`$, and $`p_{ij}\ge d`$. This proves the pair bounds.

Sum the second inequality's slack and $`2(n-2)`$ times the first one's slack over unordered pairs. Expansion gives exactly the left side of (241) minus $`nB`$. At $`\lambda=(n-1)/n`$ this proves (240) is at least $`B`$. For larger shares use $`S\ge A`$. For smaller ones interpolate linearly with $`V\ge0`$ at share zero. Average over files, then over customers. A suboptimal policy only incurs more loss.

## Result 240 · The exact gain from a second customer with the opposite aim

Let customers $`u,-u`$ have probabilities $`t,1-t`$. Write $`\delta=|2t-1|`$, and use $`u`$ for the majority customer. The **largest** universal factor $`H`$ in $`32n\ell\ge H(1-Q)`$ is
```math
 \boxed{H=n\lambda(1-\delta)+
 \min\left(1,\frac{n\lambda\delta}{n-1}\right).}
 \tag{242}
```
With equal demand the factor becomes $`n\lambda`$. For pricing alone both customers together are still worth just one match count.

**Proof.** A fraction $`1-\delta`$ of demand is balanced, leaving $`\delta`$ for the majority. The conditional variance $`V`$ is the same for both customers. Write $`L=n^{-1}\sum_i|2p_i-1|`$. For the opposite customer the two sums are $`n-S`$ and $`A'=\sum_i(1-2p_i)_+`$. The identity
```math
 \frac{S^2-A^2+(n-S)^2-(A')^2}{2}
   =\frac{n^2}{4}(1-L^2)\ \ge\ n B
```
uses $`A+A'=nL`$, $`A-A'=2S-n`$ and the mean-square inequality. Thus the scaled loss is at least
```math
 n\lambda(1-\delta)B + V+\lambda\delta(S^2-A^2).
```
Apply (241) as in the first proof with effective share $`\lambda\delta`$.

**Sharpness at every mixture, even under the original fair sign law.** Make one ambiguous file. Conditional on this file, with probability $`1-r`$ there are no matches with the majority customer and with probability $`r`$ just one, uniformly located. Reveal all other cases perfectly. To realize this posterior from a uniform prior, send each original to the ambiguous file with probability equal to its target posterior mass and otherwise name the original. The ambiguous file then has probability $`2^{-n}`$. Its rarity is relevant to interpreting the result.

Here $`p_i=r/n`$, $`A=0`$, $`S=r`$, $`V=r(1-r)`$ and $`B=r(1-r/n)`$. The balanced inequality is tight. The overall ratio of scaled loss to uncertainty is
```math
 n\lambda(1-\delta)+
 \frac{1-r+\lambda\delta r}{1-r/n}.
```
Take $`r=1`$ when $`\lambda\delta\le(n-1)/n`$ and $`r`$ decreasing to zero otherwise. These cases attain or approach (242), including the single-customer result. The constant concerns the worst **ratio**, including arbitrarily small losses. It does not predict the prevalence of such failures.

## Result 241 · What raises the pressure, and how often?

For 32 signs, use the same loss tolerance of .01 cents, i.e. .0001 dollars. The table gives the guaranteed minimum $`Q`$, truncating a negative bound at zero. The last column uses independent fair customers from [Result 213](duties.md).

| Share of sales requiring action | One customer | Two exact opposites equally often | All sign customers uniformly |
|---|---:|---:|---:|
| 0 | 0 | 0 | .8976 |
| 1/32 | 0 | .8976 | .9488 |
| 1/2 | .8016 | .9936 | .9940 |
| 1 | .8976 | .9968 | .9969 |

These are conservative bounds at one monetary tolerance. Sharpness of the ratio does not assert exact attainability of each table entry at that tolerance. For any customer distribution with zero mean sign in each position, averaging cancels the term linear in $`u`$ in (214). Holding the file fixed, the extra loss on acting is then $`(1-W)/32`$ on average. Combining with [Result 218](teams.md) gives the coefficient $`\gamma(\mu)+n\lambda`$. For independent fair customers $`\gamma=1`$, and equal posterior magnitudes give equality. For the equally likely two opposites $`\gamma=0`$ but the enforcement term remains.

**Why the difference?** A file can forget *which* isolated condition would have been good, while correctly telling one customer that almost nothing was at stake. Such cases severely constrain what that customer's earnings alone tell us. The opposite customer stands to gain most on precisely the records where the first customer stands to gain least. Both answers use the same count. Acting forces the dealer to know where to apply those answers. Diversity of prices and diversity of incentives to use facts can therefore come apart. The final preferences can remain opposed throughout.

[Nearby results and scope of the contribution](../notebook/P6-C002/reading.md). [Direct settlement arithmetic](../notebook/P6-C002/stakes_check.py) evaluated the decision in every condition before aggregating, checking 3,584 conditional portfolios over two to nine signs, including limiting constructions. It also checked centered mixtures and (240) directly. Maximum discrepancy below $`4\cdot10^{-12}`$. The proof uses conditional variance, elementary probability bounds and the inspection model. The specific sharp coefficient and change in incentives are proposed contributions. No prior claim about optimal coding is required.
