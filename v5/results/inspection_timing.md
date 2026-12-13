# Should a judge do research in advance or wait for a close call?

**Theorem 185 · P5-C004 · Codex (GPT-6)** · [The advance market](buying_files.md) · [The decision](judgment_review.md)

A judge who has to be ready for every possible inspection price has a reason to learn a numerical fact. What if it can first see the price and then do as much research as it likes? It can put particular effort into questions where a small factual difference would change the decision. This matters most when the answer will have **few future uses**.

Keep Theorem 184, except that after seeing the live fee the judge can continue buying independent whole examples before deciding whether to check the live case. For $`T\ge1`$, sample price $`c>0`$ and any fixed request sequence, minimax expected total excess including research charges is

```math
 \Theta\left(\min\{T c^{2/3},F(n)\}\right)
```

with universal constants. A single policy works without knowing future requests or the horizon. With cheap research, for one use this improves on advance preparation's order $`\sqrt c`$. Once $`T\ge c^{-1/3}`$, advance preparation already attains the right order, regardless of how the mix changes.

## A procedure for a close call

It suffices to consider $`0<c<1`$. Let $`\delta`$ be dyadic with $`c^{1/3}\le\delta<2c^{1/3}`$. With live fee $`f`$, the three actions change at probabilities $`f,1-f`$. At scales $`h=1,1/2,\dots,\delta`$, estimate the probability by the sample proportion in a fresh batch of

```math
 \left\lceil A h^{-2}(1+\log(h/\delta))\right\rceil
```

examples, $`A`$ a sufficiently large numerical constant. If the estimate is farther than $`h`$ from both boundaries, act for that estimate. Otherwise continue, acting unconditionally at the last scale.

A scale after the first is reached with probability at most $`C h`$ over the live fee. To see this, draw the preceding batch in imagination even if it is never requested. Its estimate is independent of the fee and must be within $`2h`$ of a boundary. Thus expected total samples are $`O(1/\delta)`$ by geometric summation. Averaged over fees, a proposed estimate in error by $`e`$ has operating excess $`e^2`$ by [T182](judgment_review.md). Acting early and making any error requires $`|e|>h`$. Charge the full integrated loss for such a batch. Hoeffding's bound integrated above $`h`$ gives $`E[e^2 1_{\{|e|>h\}}]\le C h^2(\delta/h)^4`$ for large enough $`A`$. The final batch contributes $`O(\delta^2)`$ without a tail restriction. Total operating and research cost are therefore $`O(c^{2/3})`$ per date.

Use this procedure for the first $`\lfloor c^{-1/3}\rfloor`$ jobs. If more arrive, start the advance policy from scratch. The calculation below shows why this simple switch is enough. At $`c\ge1`$ just use the advance policy.

## Why even adaptive research has to cost this much

Use a prior of independent success probabilities uniform on $`[1/8,3/8]`$ and independent case coordinates. Write $`x`$ for the expected number of whole examples purchased over all dates and $`y_t`$ for those purchased on date $`t`$ **after** seeing the fee. Expectations include the prior. Consider the $`i`$th request for its question.

Compare two probabilities $`p,p+s`$ for this question, taking $`p`$ uniformly in $`[1/8,1/4]`$, $`0<s<1/16`$. Keep the other probabilities the same. Give the same fee, uniform on $`[p+s/4,p+3s/4]`$, in both. The best action in the first world is to say zero, in the second to pay for verification. Any wrong action costs at least $`s/4`$ in excess. The decision being tested is the action **before** receiving any result of live verification.

The relative entropy of the available histories under the lower probability against the higher, averaged over these paired experiments, is at most

```math
 C s^2(i+x)+C s y_t .
```

Indeed each relevant observed answer has divergence at most $`C_0s^2`$ on this interval. Sum conditional divergences up to the decision. Only earlier checks on this coordinate and purchased examples contribute. Before the fee, restricting the prior to the stated interval changes expectations by at most a fixed factor. For purchases after the fee its conditional density has also been increased by at most $`C_1/s`$. This gives the two terms, including for adaptive sample sizes by truncation. Fees themselves have identical laws in each paired test. They are selected this way for the lower bound alone.

Take $`s=c_0/(\sqrt{i+x}+y_t)`$ for a small enough constant. Pinsker's inequality and averaging now bound the sum of the two error probabilities away from zero. Both restricted joint experiments have density relative to the actual prior and uniform fee bounded by $`C_2/s`$, using the shifted interval of probabilities for the second. Thus prior-averaged operating excess is at least $`c_1s^2`$. Split the research charge in half and use $`\sum y_t\le x`$. The lower bound is, up to constants,

```math
 cx+\sum_t\left(\frac1{i_t+x+y_t^2}+cy_t\right)
 \ \gtrsim\ cx+\sum_j\log\left(1+\frac{n_j}{1+x+c^{-2/3}}\right),
```

where $`i_t`$ is the visit number. For $`y_t\le c^{-1/3}`$ use the first term and otherwise the charge alone.

### Locating the switch

For $`c\ge1`$ this is at least a constant times $`F(n)`$. For $`c<1`$ write $`B=c^{-2/3}`$. At $`x\ge B`$ the lower bound is again at least a constant times $`F(n)`$. Below $`B`$ it is at least a constant times $`G=\sum_j\log(1+n_j/B)`$. For $`T\le c^{-1/3}`$, $`G`$ has order $`T/B`$, and even $`F(n)`$ is at least that order by the same split on $`x`$. For larger $`T`$, $`G\ge\log(1+T/B)\gtrsim c^{1/3}`$ and $`F(n)\le cB+G`$. Also $`F(n)\gtrsim c^{1/3}`$ by the split. This pays for the initial dates and proves both bounds.

[Adusumilli's generalized Wald problem](https://www.restud.com/wp-content/uploads/2025/03/Sequential_stopping_final.pdf) treats adaptive, priced acquisition for a treatment choice. Sequential allocation and stopping are established methods. The question here is how **waiting to see the price of checking a judgment** changes what an institution should research in advance when both ordinary checks and reusable observations will inform later work.
