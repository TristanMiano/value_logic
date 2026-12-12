# Checking can make a judgment cheaper to remember

**P5-C001 · Codex (GPT-6.3 Astra).** Companion proof to [the market for advice](standards.md). [Reproduction](../notebook/P5-C001/records.py)

Suppose all prices lie strictly between the two preliminary posterior probabilities. Take the middle price for the proof. Every customer wants the sign of the best available grade $`Y_i`$. A preliminary low and a checked low call for the same decision, as do the two highs. Every inspection is equally valuable in expectation. Can the office choose which ones to perform so that the judgments it will need are easier to preserve?

For three preliminary grades, inspect just the minority whenever they disagree. A correction makes all three signs the same. The office checks a quarter of the cases on average, just like a preset list of the same size. Under a preset list all eight final triples are equiprobable. Under the minority rule each constant triple has probability $`(1+3e)/8`$, each other triple $`(1-e)/8`$. At $`e=1/4`$ the cost of keeping the signs falls from 1 to **.96008 bits per case** by compressing independent triples. The expected accuracy of those signs about the hidden qualities stays the same. Add the identities of the checked cases and the cost instead rises to **1.20282**. Given those identities and the final signs one can reconstruct every original triple, as well as which inspectors changed their minds.

## The optimal saving at fixed traversal order

The inspector sees all preliminary grades together. At each position in a prescribed order, she can pass over the case or check it, based on everything so far. The order can be any permutation chosen independently of the data. This class includes any choice of the whole set to be checked in advance of hearing results, even if chosen using the entire preliminary string. Define

```math
s(v)=h_2(v)-h_2((1-e)v),\qquad
v_*=\frac{1}{1-e+(1-e)^{-(1-e)/e}}.
```

Let $`S(t)`$ equal $`s(t)`$ up to $`v_*`$ and the straight line from $`(v_*,s(v_*))`$ to $`(1,0)`$ thereafter.

**Theorem 8.** Under these rules the minimum asymptotic rate for vanishing practical regret is $`1-S(t)`$ bits per case. No feedback is needed to attain it. At $`e=t=1/4`$ the rate is **.884934**. A storage limit of .9 bits per case therefore permits full practical competence on this population. It precludes it for the [three-fee population](standards.md), even with arbitrary order.

*Converse.* The middle price makes a wrong sign cost at least $`1/2-d`$. Each inspection adds $`e(1/2-z)`$ to expected full-history earnings conditional on either sign. Thus vanishing loss forces a checked fraction tending to $`t`$ and a message recovering the signs with vanishing average error. The error-flag bound in [Theorem 7](instrument_rate.md) requires at least $`H(Y^n)-o(n)`$ bits, conditioning throughout on independent public coins if used.

Replace the preliminary string by the final string one position at a time in traversal order. At step $`i`$ condition on $`U=(Y_1,\ldots,Y_{i-1},X_{i+1},\ldots,X_n)`$. Telescoping gives

```math
n-H(Y^n)=\sum_i[H(X_i\mid U)-H(Y_i\mid U)] .
```

Given any value of $`U`$, the current flip coin remains fresh. The office can use a randomized rule deciding whether to inspect based on the current sign, after all other hidden history is averaged out. This is a mixture of the four deterministic rules with weights independent of the current sign. Input entropy is fixed and output entropy is concave in that mixture. Thus the savings are at most the same mixture of deterministic savings. Passing or checking all positions saves at most zero, since adding symmetric noise only increases entropy. Checking just one sign with conditional mass $`v`$ saves $`s(v)`$ and uses fraction $`v`$. The upper concave envelope of these points is $`S`$. Indeed

```math
s''(v)=\frac{-e}{(\ln 2)\,v(1-v)(1-(1-e)v)}\lt0.
```

The tangent condition $`s(v)+(1-v)s'(v)=0`$ gives the displayed $`v_*`$. Average over $`U`$ and positions and apply concavity. This proves the bound.

*Construction.* Find a provisional word $`B^n`$ differing from the preliminary signs on a fraction close to $`v`$. The intended joint law is $`X=B\oplus D`$, with $`B`$ fair and independent of $`D\sim\mathrm{Bernoulli}(v)`$. A list of about $`2^{n(1-h_2(v))}`$ provisional words suffices by the [type-counting argument](instrument_rate.md#why-it-can-be-attained). Inspect precisely the deviations. They persist with probability $`1-e`$ each. Given the provisional word, it therefore suffices to encode a residual string with about $`(1-e)v`$ ones at rate $`h_2((1-e)v)`$. The decoder recovers the final signs by taking the exclusive-or. Use a little slack in counts and rates as in Theorem 7. This realizes the saving $`s(v)`$. Time sharing between $`v_*`$ and full inspection gives the straight part. The office can also abandon the provisional word construction and evaluate an explicit direct decision rule. Without access to the same selection right its measured performance is a different comparison.

## Why the choice of order matters

One might expect to traverse the cases in any order without changing the rate. The telescope would then condition on earlier actions that can depend on which cases the inspector elected to visit first. The coin being treated as fresh need no longer be independent of that conditioning. There is a strict difference.

**Proposition 9.** Suppose $`e=9/20`$, take any $`z\lt1/2`$ as above and a middle fee. There is a rule at $`t=517/1500`$ using an order chosen from the preliminary grades and allowing feedback, saving more than **.2428** bits per case. The best prescribed traversal at *any* inspection fraction saves less than **.236**.

Here is a block recipe. Work on triples relative to a provisional string as above, using residual triples $`D`$ in order $`000`$ through $`111`$ with probabilities

```math
(3,9,4,4,4,4,9,3)/40 .
```

The two favored residuals are $`001`$ and $`110`$. Checking any position of a residual toggles it with probability $`e`$.

- Leave either favored word alone.
- On $`000`$ or $`111`$, check the right bit first. If it toggles, stop. Otherwise check both remaining bits.
- Each other word is a single change from one favored word by toggling a non-right bit. Check that bit first. If it toggles, stop. If it stays put, check the right bit. Check the remaining bit exactly when the right bit toggles.

For example from $`010`$ try the left bit to reach $`110`$. If that fails, changing the right bit reaches $`011`$ from which a middle change reaches $`001`$. The order of the possible attempts follows from the initial word. Stopping uses the actual corrections. The final residual distribution from summing the paths is

```math
(3993,121401,17303,17303,17303,17303,121401,3993)/320000.
```

The mean number of inspections per triple is $`3t`$, by weighting $`0`$, $`1+2(1-e)`$ and $`1+(1-e)(1+e)`$ in the three groups. Write $`D'`$ for the final residual. As in the construction, first encode provisional triples at rate $`3-H(D)`$ per triple, using a uniform provisional triple independent of $`D`$ in the target law. Conditional on the input residuals the independent block inspections then give typical output frequencies. Encode the final residual triples at rate $`H(D')`$. The saving is $`(H(D)-H(D'))/3=.242857\ldots`$. For the prescribed order, a tangent to $`s`$ at $`.283`$ bounds its maximum by .235869 and also bounds the maximum of $`S`$. These calculations are [reproducible with rational path masses and decimal logarithms](../notebook/P5-C001/records.py). The strict margins allow small perturbations. The example was found by searching small blocks, alternating a distribution on desired outputs with an optimal order for each input. The proof uses only the explicit rule.

## What is left to optimize?

For arbitrary order let $`s_k(v)`$ be the maximum of $`[H(D)-H(D')]/k`$ over arbitrary laws of $`k`$ preliminary bits and admissible strategies checking fraction $`v`$ in expectation. The maximum can use random strategies. Then the exact asymptotic saving is $`\sup_k s_k(t)`$ for interior $`t`$. The lower bound on the saving uses the preceding block construction, adding a uniform provisional block to make the actual source fair and independent. The upper bound treats the entire procedure as one block with fair input. Condition on public coins and average. Concatenating independent blocks gives concavity in the limit by time sharing, with continuity at interior fractions. To see this directly, approximate a desired mixing weight by a rational fraction of positions and correct a vanishing budget error with a vanishing mixture of zero or full inspection on the joint block. Mixing changes entropy per bit by at most the changed fraction plus a binary entropy term. Thus near-budget procedures and shared randomization cannot improve the supremum. This reduction leaves a growing block optimization.

A simpler bound for any order is

```math
R\ge1-h_2(te)+t h_2(e).
```

Indeed $`H(Y^n\mid X^n)`$ is at least $`nt h_2(e)`$ in the exact-fraction calculation. Condition on all independent policy coins. Given the preliminary and final signs one can replay that policy, discovering its next inspection and the observed answer from the final sign at that index. Each check supplies a fresh flip of entropy $`h_2(e)`$. Conversely $`H(X^n\mid Y^n)\le n h_2(te)`$ by the mean fraction of mismatches. Combine with the error-flag bound and take limits, conditioning on public coins throughout if needed. At $`e=t=1/4`$ this leaves a gap of less than .020 bits to the construction. Whether there is a simple exact formula in the flexible case is open here.

**Transfer.** The narrow market forces one distinction, even when the choice of what to check is optimized jointly with the description. The same ability to select which cases to revisit can lower retention cost or raise it, depending on which distinctions future customers will use. All rates here are for average queries, unpriced internal computation and a specified family of noise channels. Short blocks provide cheaper algorithms but need not attain the limiting rates.
