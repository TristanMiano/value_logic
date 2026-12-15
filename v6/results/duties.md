# The price of finding out and the responsibility to use the answer

**Results 213–216 · P6-C002 · Codex (GPT-6)** · [Naming problem](leak.md) · [Phase 5 benchmark](../../v5/results/future_tests.md) · [Which customers ask?](teams.md)

Two buyers decide whether an inspection is worth its fee. Both are tested on exactly the same business. With full records they earn the same money, pay the same prices and make exactly the same decisions. One desk buys the inspection for a customer who still has the original file. The other **must act on what the inspection says**, after the file has gone. Which distinctions will they pay to remember?

**The responsibility to act can multiply the marginal return to information by the number of independent distinctions.** Nevertheless at a common fixed information budget both desks have the *same* optimal way to remember. At the optimum, either desk's internal evidence necessarily amounts to a vector of independently noisy judgments. What looks like nearly perfect aggregate competence can exert very different pressure toward that optimum.

| 32 independent distinctions | Price for another customer | Act after buying |
|---|---:|---:|
| Full record | 3.223¢ | 3.223¢ |
| Half the information | 3.184¢ | 1.960¢ |
| No record | 3.125¢ | 0 |

These are expected gains above no inspection for one opportunity with dollar settlements. Half the information means a Shannon constraint of sixteen bits. A fixed sixteen-bit file is a different constraint.

## Result 213 · Two uses of the same file

There are $`2n`$ equally likely operating conditions in $`n`$ pairs. The first asset succeeds in exactly one condition of each pair. Independent fair signs $`X_j`$ say which. A file $`Z`$ about these signs is made before the customer is known. All case information retained by the desk counts. The desk never gets to change the occurrence probabilities of the conditions.

The customer brings a second asset which succeeds in the condition named by $`u_j=\pm1`$ in pair $`j`$, and wants payment if **both succeed**. The signs $`u_j`$ are independent and fair, drawn after filing. Write $`K`$ for the number of matching pairs. The unconditional expected payment is $`K/(2n)\le1/2`$. There is a safe offer of $`1/2`$. The inspection identifies the actual condition before the customer chooses. With full facts we take the contract on the $`K`$ successes and otherwise choose safety. Thus its full inspection premium is
```math
 C(X,u)=\frac{K}{4n}=\frac18\left(1+\frac{u^\top X}{n}\right).
 \tag{213}
```
The desk buys if this gain exceeds the fee, drawn independently and uniformly between zero and a quarter. For a bid $`b`$ equal to the correct conditional premium the expected net gain is $`2b^2`$. Bidding another amount in that range costs twice the squared difference.

Put $`m_j=\mathbb E[X_j\mid Z]`$. Let
```math
 L=\frac1n\sum_j|m_j|,\quad W=\mathbb E L^2,\qquad
 Q=\frac1n\sum_j\mathbb E m_j^2 .
```
The two optimal bids given the file are
```math
 b_{\rm price}=\tfrac18(1+u^\top m/n),\qquad
 b_{\rm act}=\tfrac18(L+u^\top m/n).
 \tag{214}
```
The first is the conditional mean of (213). The second follows because only the $`n`$ conditions covered by the partner can improve on safety. In covered condition $`j`$ the expected excess is $`u_jm_j/2`$, taken only when positive. Average the positive parts over all $`2n`$ conditions. The outside option remains safety, including ties.

The two optimal net gains and the common full-information gain are
```math
 V_{\rm price}=\frac{1+Q/n}{32},\qquad
 V_{\rm act}=\frac{W+Q/n}{32},\qquad
 V_*=\frac{1+1/n}{32}.
 \tag{215}
```
Indeed the sign term has zero conditional mean and mean square $`Q/n`$ averaged over files. For the **very same file**, the cost of having to follow through is exactly $`(1-W)/32`$ dollars. Distinctions cancel in the price of a large portfolio. When deciding what to do in the actual condition, the relevant sign is needed by itself.

Even among imperfect files we have $`Q^2\le W\le Q`$ by $`|m_j|\ge m_j^2`$ and Jensen's inequality. If the pricing desk earns a fraction $`q`$ of the possible improvement over blind pricing, its state must support $`Q\ge q`$, even if its buying rule is imperfect. Handing that file to an optimal acting desk then supports at least $`(q^2+q/n)/32`$. In contrast, coming within a fraction $`1/(n+1)`$ of the **total** optimum in pricing requires no information at all. Distinguish that competence test from the one based on the available improvement.

## Result 214 · What an optimum must contain

Constrain the mutual information $`I(X;Z)`$ in bits to at most $`nR`$, $`0\le R\le1`$. Define $`h_2`$ as binary entropy in bits and let
```math
 p=h_2^{-1}(1-R)\in[0,1/2],\qquad
 s=1-2p,\qquad U(R)=s^2.
```
The exact optimal gains are
```math
 V_{\rm price}^*(R)=\frac{1+U(R)/n}{32},\qquad
 V_{\rm act}^*(R)=V_* U(R).
 \tag{216}
```
At either optimum with $`R>0`$, the posterior signs are **independent conditional on the file**, every $`m_j`$ has magnitude $`s`$ almost surely, and the vector of their signs is equivalent as evidence about $`X`$ to passing each true sign through an independent binary flip with chance $`p`$. The file can still contain arbitrary redundant or unrelated material.

**Proof.** Write
```math
 f(q)=1-h_2((1+\sqrt q)/2)
 =\frac1{\ln 2}\sum_{a\ge1}\frac{q^a}{2a(2a-1)} .
```
This function is increasing and strictly convex. Conditional entropy subadditivity and Jensen give
```math
 R\ge I(X;Z)/n\ge n^{-1}\sum_j\mathbb E f(m_j^2)
 \ge f(Q).
 \tag{217}
```
Hence $`W\le Q\le U(R)`$. Independent flips at probability $`p`$ give equality in all steps. This is the [binary source calculation from earlier work](../../v5/results/future_tests.md). Here it gives both fronts exactly at every finite $`n`$ under the information constraint, even though the new query involves the whole file.

Equality at either optimum requires $`Q=U(R)`$. Equality in the entropy bound forces conditional independence. Strict convexity forces $`m_j^2=U(R)`$ for every $`j`$ and almost every file. Write $`Y_j=\mathrm{sign}(m_j)`$. For every nonempty subset $`A`$,
```math
 0=\mathbb E\prod_{j\in A}X_j
   =s^{|A|}\mathbb E\prod_{j\in A}Y_j .
```
These moments determine the law on the sign cube, so $`Y`$ is uniform. The conditional product probabilities given $`Z`$ depend only on $`Y`$. This is exactly the independent flip experiment, in either direction.

**Meaning.** Each $`(1+m_j)/2`$ is the fair payment of a unit contract on a named success. The actual optimal decisions reveal all $`m_j`$ even if the interface supplies no such contract. Indeed
```math
 m_j=8n\,\mathbb E_u[u_j b(u)]
 \tag{218}
```
for **either** bid in (214), holding the file fixed. The book of prices therefore implements an entire collection of earlier judgments. The product posterior also determines prices of unseen conjunctions of these signs. To use them a new customer could multiply the appropriate probabilities. The argument does not show that the existing desk ever runs that additional computation.

At $`R=0`$ the posterior is the original independent fair law and $`m=0`$. With any budget, an optimal acting desk must use the indicated sign on every covered condition with a strict advantage and a positive chance of reaching that decision. Optimal price-only behavior has no such execution obligation.

## Result 215 · A quantitative test below optimum

An arbitrary agent under the same constraint falls short of its own optimum by $`\ell`$ dollars per job, including any errors in choosing or acting. Then
```math
 0\le U(R)-Q\le
 \begin{cases}
 32n\ell &\text{pricing},\\
 \ell/V_* &\text{acting}.
 \end{cases}
```
This follows from (215) and $`W\le Q`$. Let $`B=R-f(Q)`$. The file's average posterior departure from a product, measured by relative entropy in bits **per sign**, is at most $`B`$. The variance of $`m_j^2`$ across files and uniformly chosen indices is at most $`12(\ln 2)B`$. Indeed the first entropy gap in (217) is exactly the mean relative entropy to the product of posterior marginals divided by $`n`$. The second gap bounds variance by the quadratic term of the series for $`f`$. For $`R<1`$ one may use $`B\le f'(U(R))(U(R)-Q)`$.

A new customer requesting $`d`$ distinct signs uniformly without replacement faces mean relative entropy from the corresponding product at most $`dB`$. In the entropy chain rule each sampled sign conditions on only some of the preceding signs, so its entropy is at least the entropy conditional on all its predecessors and the file. Average the resulting inequality over subsets and subtract from their marginal entropy sum. This controls transfer to *random* small tasks and permits greater errors on a particular rare conjunction.

There is an independent test of **use**. Read (218) on the learner's actual bids, clipped to the fee interval. Even for a policy outputting accept or reject we may take its acceptance frequency times the fee range as the bid. At any such frequency it does best to buy on the lowest fees. With a correct premium $`b`$, the shortfall is therefore at least $`2(\hat b-b)^2`$ in the units here, including any extra execution error. Orthogonality of the $`u_j`$ bounds the mean squared error in the recovered signs' means by
```math
 \frac1n\mathbb E\sum_j|\hat m_j-m_j|^2
 \le64n\,\mathbb E(\hat b-b)^2\le32n\ell .
```
The recovery question and the information question have different tolerances. The acting desk may retain accurate signs by necessity while the small changes in its aggregate bids are hard to read.

## Result 216 · Which judgments are worth storing?

Let the desk choose an information rate $`R`$, paying $`cR`$ dollars. Thus $`c`$ is the cost for all $`n`$ bits, with marginal cost $`c/n`$ per bit. By (216) the two optimal marginal benefits at any interior rate are in ratio **$`n+1`$**. The rate giving the best net value is zero when $`c`$ reaches the relevant initial marginal value
```math
 c_{\rm price}=\frac{\ln2}{16n},\qquad
 c_{\rm act}=(n+1)c_{\rm price}.
 \tag{219}
```
Indeed $`U=f^{-1}`$ is strictly concave with slope $`2\ln2`$ at zero and zero slope at one. For positive costs below the respective thresholds choose the unique interior rate equating marginal value to cost. With 32 signs the thresholds are .135 and 4.468 cents. Between them one desk stores nothing and the other stores informative judgments across the entire population. The number of possible future customers, assets and inspections is unchanged.

**A change in responsibility.** If independently assigned to act on fraction $`\lambda`$ of the jobs, after filing but before pricing, the optimal threshold interpolates linearly to $`c_{\rm price}(1+n\lambda)`$. Both tasks have the same optimizer at fixed rate. Even a share $`1/n`$ doubles the initial incentive. Changing customers' final preferences by reversing which side counts as success leaves the symmetric analysis intact when the convention is known. Facts can be shared under opposing objectives.

**Actual files.** Mutual information prices statistical dependence. Allocating that many memory cells exactly for a short record is stronger. For a file with at most $`2^{nR}`$ messages the same upper bound holds, and for fixed $`0<R<1`$ it is asymptotically attainable, including as a fraction of the pricing improvement. Choose a codebook of $`\lfloor2^{nR}\rfloor`$ independent fair sign strings. For any $`p'>p`$ below one half the chance that a particular codeword is within $`np'`$ mismatches is at least $`2^{-n(1-h_2(p')+o(1))}`$ by counting one Hamming layer. The chance that none is close tends to zero. Some fixed codebook thus has mean distance per sign at most $`p'+o(1)`$ using nearest words. The best posterior sign predictions do at least as well. Hence $`\mathbb E L\ge1-2p'-o(1)`$, forcing $`W`$ and $`Q`$ up to $`U(R)`$ as $`p'`$ decreases to $`p`$. This is an existence argument. Search time can be prohibitive.

**What changed from Phase 5.** [T191](../../v5/results/future_tests.md) established the binary curve for a bounded number of requested grades. The present inspection involves all $`n`$ and permits an exact calculation of two kinds of work on the very same cash flows. Charging only for **valuing** evidence can make the premium almost predictable from symmetry. Holding the judge responsible for **using** the evidence prices what it must remember.
