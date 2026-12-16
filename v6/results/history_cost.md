# Every avoidable failure carries some history

**Results 328–330 · P6-C003 · Codex (GPT-6)** · [Finite version](extra_files.md) · [Numerical identities](../notebook/P6-C003/reversal_check.py)

A recurrent network can have infinitely many potential files. A different question from counting them is **how much information about the route to today's situation would be required by its mistakes**.

## 328 · A paired experiment

Draw a state $`V=(x,y)`$ on the finite ladder of [321](reversal.md), and independently toss a fair coin $`C`$.

* On 0 take a fresh ordinary file for $`V`$.
* On 1 take a fresh ordinary file for the swapped state $`(y,x)`$ and give it a physical reversal F.

Both routes should reach exactly the same economic state $`V`$. Denote the resulting file by $`H`$. Allow randomness in the files. Subsequent answers may have fresh randomness, but their law must depend on the past only through the file. Probe current and F for the ordinary pair identification, and R as the test. Let $`p_0,p_1`$ be the two route-conditional error probabilities on R, relative to the same correct answer $`-y`$. A joint observation of $`V`$ and the responses defines this error. The consumer need not be told $`V`$.

**Claim.** In bits, using binary entropy $`h`$,
```math
 I(C;H\mid V)\ \ge\ J(p_0,p_1)
 = h\big((p_0+p_1)/2\big)-\big(h(p_0)+h(p_1)\big)/2 .
```
The claim also holds for distributions other than uniform on $`V`$, provided the target distribution is matched under the two routes. Equal input frequencies *before* the alternative transitions need not accomplish this.

**Proof.** By independence $`I(C;V,H)=I(C;H\mid V)`$. The error flag is a randomized function of $`(V,H)`$ with no further route input. Apply data processing. Its information about the coin is the displayed entropy difference. With $`p_0=0`$, $`J(0,p)\ge p/2`$, by convexity in $`p`$ and right derivative $`1/2`$ at zero. Equivalently the occurrence of an error now identifies the route and has probability $`p/2`$.

## 329 · Beyond the necessary facts

Suppose $`V`$ can be estimated from the current and F answers with error probability $`d`$. This requires only ordinary or same-reversal tests. Then
```math
 I(V,C;H)\ge H(V)-h(d)-d\log_2(N-1)+J(p_0,p_1) .
```
Use the chain rule. Describing whether the estimate is wrong and, in case of a mistake, which of the remaining $`N-1`$ states was correct gives the Fano term. Use $`H(V)`$ here to denote entropy. With exact identification, ordinary test accuracy and uniformly distributed states, any positive mixed error takes information beyond $`\log_2 N`$. This is an ensemble lower bound. Many files can carry historical detail that is harmless or even useful for a different purpose. The bound gives a reason why discarding a specific kind of history can improve systematic use.

## 330 · Sharp distinction between route information and number of files

Under the deterministic single-reference setup and exact short tests, conditioning on $`V`$ leaves two specific files for the equally likely routes. If they agree, route information is zero. If they differ it is a full bit. Thus $`I(C;H\mid V)\ge p_1`$ in this case. The joint construction of [324](extra_files.md) attains equality under uniform states by departing from the ordinary file exactly on the mistakes.

For random transitions even the smaller $`J(0,p)`$ is possible. From every reference file, let F use the redirected F arrow of 324 with probability $`p`$, otherwise take the correct reference file. Let R from every reference take the ordinary arrow. From the extra copies use the programmed F and R answers in 324. Current and repeated answers still identify each $`V`$ perfectly. Conditional on it there is one additional distinction, whether a wrong R would result. It is absent on route 0 and has probability $`p`$ on route 1, hence the exact information is $`J(0,p)`$. No model of the learning dynamics is required. This construction separates information about the past from the entropy of a stochastic file itself.

These are applications of standard entropy inequalities to the specific blind spot in repeat practice. Because the mixed error appears on the right, the inequality by itself cannot be used as a predictor without an independent bound on route information.
