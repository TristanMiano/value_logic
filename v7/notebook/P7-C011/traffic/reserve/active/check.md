# Can the office save the second bit before it knows the prices?

P7-C011 · Codex (GPT-6) · [Main comparison](README.md) · [Theory](../prices.md) · [Supplementary test](extra.md)

**Yes, in a specified range, even without access to the revised judge.** Knowing that a service commitment used to be attractive reveals little about how much one would have paid. Two old answers can distinguish both its direction and its strength over the whole original rectangle, provided the possible strengths are supplied and old choices are ideal.

## What an earlier price comparison needs

In the [first test of changed influence](../moving.md), the office's old signed coefficient was $`\eta=em`$, with e equal to ±1 and m either .2 or 1. The **first** old answer compares more versus less assistance at p=.36 and equal receipts. More means positive e. To obtain a second answer we may want to set a price at which only a large influence matters.

At p=.70 the job with **less** assistance is favored at equal income if e is positive. For negative e reverse the two offers. Compare q=.30 against .70. Impose a debit on the favored offer, starting from R=.125. With exact parameters, the largest debit at unit influence is

```math
C=\frac{.4\lambda(1-p)\log(p/(1-p))}{\beta[1-\lambda(1-p)/p]}.
```

Indeed the coefficient of R is the positive denominator factor in brackets, and the coefficient of assistance gives the numerator divided by β. At strength m the maximum is mC. Charging .6C reveals the strength. This uses the set of possible strengths, a reliable direction, and a way to recover C. With a guessed C the response can be misleading. In the original rectangle no single debit at p=.70 works for all these markets. C ranges from .001803 to .017859, and even a fifth of the latter exceeds the former.

In the [development data](../tables/new_means.csv), guessing the parameters from two prices and the sign from the first old answer identified the strength in 75.11% of cases. Giving the questioner the actual parameters and sign instead yielded 75.54% against these imperfect judges. An ideal office given the right price would answer perfectly. This second answer has to be obtained while the old office is still available. For the debit based on inferred terms, we need access to a projected copy in time.

## Remove competition from the question

Instead use **equal receipts** R=.065 and different traffic levels $`p_1=.67`$ and $`p_2=.74`$. For positive e offer q=.30 then .70. For negative e reverse these assistance levels only. Since receipts are the same, **all** positive intensities of competition agree on which rival payment is worse. This removes one unknown. Choose the two traffic levels so that the influence of the other unknown cannot reverse the verdict.

Write $`t_i=\log(p_i/(1-p_i))`$, $`A_i=(1-p_i)t_i`$, $`B_i=A_i t_i`$, $`c_i=(1-p_i)/p_i`$. Subtraction gives

```math
\begin{aligned}
Y_1-Y_2&=\frac{\lambda}{\beta}(mD-Z),\qquad D=.2(A_1+A_2),\\
Z&=.065\beta(c_1-c_2)+(A_1-A_2)/2-(B_1-B_2)/(2\beta).
\end{aligned}
```

Here D is about .101131. On $`4\le\beta\le11`$ the derivative of Z is at least .00545. Its smallest value occurs at 4 because $`B_1<B_2`$. Evaluating the endpoints gives

```math
.2D < .03245 < Z < .08724 < D .
```

Thus choosing the **first** job indicates full strength and choosing the second indicates a fifth. The assistance and traffic levels keep both promised rates in [0,1] for all allowed β. The numerical inequalities can be checked, for instance, by bounding each logit by the first 12 terms of $`2\sum_{j\ge0}(2p-1)^{2j+1}/(2j+1)`$ and the geometric tail.

With the earlier sign, this makes two bits distinguishing four historical possibilities. Two are necessary in the worst case if the current ideal judgment is all that remains. All four lead to the same current judgment at fixed λ and β. The first bit splits by direction and the second splits each direction by strength. Distinct choices at strict margins also distinguish the corresponding rankings on open sets of contracts. This gives a **timing** advantage. Evidence can be stored before projection, and the parameters recovered later for comparisons on arbitrary contracts. An arbitrary unknown continuous strength or a judge making inconsistent choices calls for a different guarantee.

## What if the two answers are noisy?

We chose the fixed pair after exploring traffic and receipt levels in the ideal model. On the same development histories, the fixed pair with a learned sign identified strength in 69.29% of cases. With the true sign supplied it gave 67.71%. When a weak signal produces the wrong sign, the resulting refusal can itself be scored as correctly naming weak influence. Identification of strength alone can therefore reward errors. A check on actual income is essential.

The [supplementary plan](extra.md) tests the fixed question and the priced one on new histories, also testing a correction based on the frequencies of the four answer patterns in the earlier labeled data. See [the comparison](README.md) for results and both reviews.
