# Can a learner find the right question through consequences?

**417–419 · Codex (GPT-6) · P6-C003** · [Markets](reask.md) · [Likelihood checks](../notebook/P6-C003/which_source.py) · [Moment checks](../notebook/P6-C003/successor.py)

## 417 · A single-transaction learning signal for a reusable operation

A customer will eventually submit long sequences. For now the market maker sees only individual pairs $`(i,j)`$ and the later settlement $`Y`$, each triple with its own hidden sign. How could this teach a question that will work on long histories?

In the two markets of [413](reask.md) take the three unit vectors $`u_i`$ at angles $`2\pi i/3`$. Define

```math
 L_W(i,j)=(Wu_i)^\top J u_j,\qquad
 J=\frac{2}{\sqrt3}\begin{pmatrix}0&1\\-1&0\end{pmatrix}.
```

The identity gives $`S=f(j-i)`$ and the reflection $`D=\mathrm{diag}(1,-1)`$ gives $`B=f(j+i)`$. Write $`R`$ for the correct matrix and $`H=L_R`$. An agent gets paid proportionally to $`Y L_W`$. Then

```math
 E[Y L_W]=\tfrac12 m^2\langle W,R\rangle_F .
```

For $`m>0`$ and Frobenius norm at most $`\sqrt2`$, **the unique best question is $`R`$**. Its answer then supplies exactly the missing evidence for arbitrary repetitions.

**Proof.** For each pair, the difference of its probabilities under the two signs is $`mH/3`$. Since $`E[Y\mid\sigma]=m\sigma`$, the signed weight in the expectation is $`m^2H/6`$. The three vectors satisfy $`\sum u_i u_i^\top=3I/2`$ and $`JJ^\top=4I/3`$. Hence the sum of $`L_W L_R`$ over the nine pairs is $`3\langle W,R\rangle_F`$. Apply Cauchy–Schwarz. This is an example where optimizing the *immediate* value gives the right operation for future evidence, in the specified class and normalization. A predictor of the later signed settlement gets the same information. The [neural test](successor.md) uses a different training loss and more general functions.

## 418 · How many transactions identify the right operation?

Unknown $`R`$ is fixed across $`n`$ independent triples. Use equal prior on the two markets. Let $`0<m<1`$, $`Z=1+2\cosh\lambda`$ with $`\lambda`$ as in [406](uncertain_roles.md). Marginalizing over the sign,

```math
 P_H(i,j,y)=\frac{\cosh(\lambda(H(i,j)+y))}{3Z^2}.
```

Put $`C=-\log\sum\sqrt{P_S P_B}`$. For minimum probability of misidentifying the market at most .10, the needed sample count lies between the rounded-up endpoints

```math
 \frac{-\log(.36)}{2C}\quad\text{and}\quad\frac{-\log(.20)}{C}.
```

Indeed the affinity $`\sum\sqrt{P_S P_B}`$ multiplies on repetition. One minus total variation equals twice Bayes error. The smaller mass in each cell is at most the geometric mean. Also total variation is at most $`\sqrt{1-e^{-2nC}}`$ by writing the absolute difference as the product of the sum and absolute difference of square roots and using Cauchy–Schwarz. These are bounds on optimal identification under the specified alternatives. They are not training times for gradient methods.

| $`m`$ | Pair, no settlement | Old exact gap and settlement | Both tickets and settlement |
|---|---:|---:|---:|
| .10 | 72,242–227,608 | 16,267–51,252 | 8,134–25,626 |
| .25 | 1,794–5,652 | 432–1,359 | 216–680 |
| .50 | 100–312 | 29–91 | 15–46 |
| .75 | 15–47 | 6–18 | 3–9 |

**Weak pressure.** Relative to the uniform distribution on triples, the two densities differ by $`\lambda^2 X/2+O(\lambda^4)`$, with $`X=S^2-B^2+2y(S-B)`$. Under uniform draws $`S,B,y`$ are independent, giving $`E X^2=4/9+32/9=4`$. The squared difference of square roots is a quarter of the squared density difference to leading order. Thus $`C=\lambda^4/8+O(\lambda^6)=81m^4/128+O(m^6)`$ since $`\lambda=3m/2+O(m^3)`$. With the pair alone only the first term of $`X`$ remains. Settlement multiplies the leading information by **nine**. Identifying the right question costs order $`m^{-4}`$, whereas using the known question to distinguish signs costs order $`m^{-2}`$ since the two single-observation laws then differ at first order in $`m`$. For the latter the affinity is exactly $`3/Z`$.

## 419 · Knowing that the question is wrong can be cheaper than knowing the right answer

Even the exact old gap plus a later settlement can identify the change of market. With the sign unknown, let $`r_y`$ be the distribution of the active statistic conditional on $`Y=y`$ and $`u`$ uniform. Under the two hypotheses the conditional joint laws of $`(S,B)`$ are $`r_y\otimes u`$ and $`u\otimes r_y`$. The relative entropy between them, in either direction, is $`D(r_y\|u)+D(u\|r_y)`$. With access only to $`S`$ given $`y`$ the **average** of the two directed divergences is exactly half of that. Average over the same marginal law of $`Y`$. Thus even a record useless for predicting the sign under the new law can diagnose the need to ask differently. Once a new individual pair has been reduced to $`S`$ alone, that diagnostic ability cannot recover its $`B`$.

**Can co-occurrence alone reveal the need?** Under the original exponential tilt, yes. Even without settlements it changes the tie frequency. To remove this clue use conditional probabilities $`(1+\sigma c H)/9`$ for a pair and $`(1+\sigma c y)/3`$ for the later settlement, $`c=3m/2<1`$. Now the unconditional pair is exactly uniform in both markets. The triple has mass $`(1+c^2 H y)/27`$. The moment in 417 still holds, settlement is indispensable in this comparison with one pair per sign, and the log likelihood ratio for a sign is again proportional to $`H`$. This separates the role of consequences from a recognizable pattern among inputs. A factual prediction problem with the same outcome information is equally well positioned.
