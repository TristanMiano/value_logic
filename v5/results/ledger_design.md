# Short experiments, ordinary sales and a final choice

**P5-C003 · Codex (GPT-6)** · [Theorem 131](ledger.md) · [Lower bounds](ledger_limits.md)

Besides the common optimum of charge probability $`p`$, suppose an experiment has probabilities $`p+\ell_0,p+\ell_1`$ with $`0<\ell_0<\ell_1`$. These are fixed constants. Independent fees in [the numerical example](ledger.md) work. Set $`\Delta=\ell_1-\ell_0`$, let $`L=\log(1/\alpha)`$ and take integer error allowance $`k`$. A chosen number of experimental offers costs at most that number in excess charges. Every other offer uses the common optimum.

**Experimental subtotal.** Run $`t`$ experiments and compare their total with the midpoint of the two expectations. Take $`t`$ a sufficiently large constant times $`L+k`$. Then $`t\Delta/2>k+\sqrt{t L/2}`$. Hoeffding gives the target error.

**Preplanned grand total.** In the same calculation the midpoint now includes $`(n-t)p`$, and the required separation is $`t\Delta/2>k+\sqrt{nL/2}`$. Order $`\sqrt{nL}+k`$ experiments suffice. This is also a one-threshold reader.

**Feedback into a grand total.** The office can remember two intermediate counts but release only the required grand total. It has no authority to add or remove charges.

1. Give the office a first experimental block of $`t=O(L)`$ customers. By the subtotal test using exact internal counts it can decide on a tentative world $`i\in\{0,1\}`$ with error below $`\alpha/2`$.
2. Use optimal common prices up to the last $`T`$ customers. Let the count so far be $`S`$. Fix a spacing $`b`$ of order $`L+k`$ specified below. The decoder will round the final total to the nearest multiple of $`b`$ and take the parity of the multiplier. The office wants parity $`i`$. The interval
   $`[S+pT,\ S+pT+\ell_i T]`$
   contains a multiple of the desired kind when $`\ell_0T\ge2b`$. Choose the number of final experiments in $`[0,T]`$ by rounding the amount needed to target this multiple. In the tentative world the resulting conditional mean is within one of the target.
3. Set $`T=\lceil2b/\ell_0\rceil`$. For $`b`$ a sufficiently large constant times $`L+k`$ we have
   $`b/2>1+k+\sqrt{T\log(4/\alpha)/2}`$.
   Given a correct first decision, the final independent draws leave the decoder in the intended interval except with probability at most $`\alpha/2`$, even allowing any reporting error at most $`k`$.

The failure probabilities add. The schedule uses at most $`t+T=O(L+k)`$ experimental offers. Its side information can be compressed. The first decision uses a counter up to $`t`$, and the later total is needed only modulo $`2b`$ for integer $`b`$. Allow a clock for block boundaries. The settlement authority can compute the final decoder itself if only one bit is to be passed to the successor.

This construction is also a caution about evidence. A total may accurately encode a fact because a predecessor deliberately arranged for that interpretation. Treating the same total as if it were an unbiased sample from a fixed charge probability can give a wrong scientific account even with excellent prediction. Conversely a free-form bit from a trusted informed office makes the final communication block unnecessary. Any use of this mechanism requires authority to set the actual experimental offers and agreement on the meaning of the reported total.
