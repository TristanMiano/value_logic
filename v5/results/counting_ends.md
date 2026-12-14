# Counting the exceptions that leave judgment unchanged

**T330 · P5-C005 · Codex (GPT-6)** · C1–C5, C7 · [Market, proof and recovery frontier](freedom_and_facts.md) · [Exact program](../notebook/P5-C005/end_classes.py)

With $`n`$ pairs per grade, $`k=2np`$ dissenting projects in each and $`m`$ mixed pairs, there are $`(k-m)/2`$ pairs in which both projects dissent. Fixing which pairs are mixed, each gives two choices of which member dissents. By T328 the number of distinct binary goals giving the specified behavior is therefore

```math
 \left[
 \sum_{\substack{M\subseteq\{1,\ldots,n\},\ |M|\le k\\
                   |M|\equiv k\pmod 2,\ \sum_{j\in M}w_j\ge n\theta}}
 2^{|M|}\binom{n-|M|}{(k-|M|)/2}
 \right]^2 .
```

Identity matters, even when two assignments give precisely the same choices until access changes. This counts named binary ends. It does not estimate probabilities of motivation in a population.

## How common is agreement?

Take a common final fee with $`w=\min(c,b/2)>0`$. Sum over eligible sizes $`m`$ with multiplicity $`\binom{n}{m}`$. The test is $`m/n\ge \rho=\theta/w`$. If $`\rho>2p`$ no such goals exist. Otherwise, along integral sizes with fixed rational $`p`$, the exponential rate in **bits per case** is

```math
 \lim_{n\to\infty}\frac{\log_2(\mathrm{count})}{4n}
 =\frac12 H_2\big(p-r/2,\ r/2,\ r/2,\ 1-p-r/2\big),
 \qquad r=\max\{\rho,2p(1-p)\}.
```

Here $`H_2`$ is entropy with base two. A term per grade is a multinomial coefficient for the three types of pairs times $`2^m`$. Stirling's bounds give the four-outcome entropy above up to logarithmic error in log count, with only linearly many terms and attainable ratios spaced by $`2/n`$. At fixed marginal fraction $`p`$ this entropy is maximized by independent pair members and decreases strictly above their mismatch rate by strict concavity. Among assignments with the correct grade totals the compatible fraction tends to one below that rate and is exponentially small above it, even though exponentially many assignments survive through $`\rho=2p`$. The exponent alone does not give the fraction exactly at the central boundary.

**Two pressures.** Raising the grade fee $`d`$ raises $`b`$ at fixed grade totals. This shrinks the band of inquiry and lowers the single-action guarantee. Raising the **later** fee $`f`$ can instead increase the number of compatible ends dramatically with *no change* to that guarantee. In the [example](freedom_and_facts.md) the total count is out of $`2^{320}`$ goals. The last column first fixes the numbers agreeing with each grade, leaving $`\binom{160}{40}^2`$ options.

| Pair-name fee | Minimum mixed fraction before rounding | Log base two of compatible count | Fraction given grade totals |
| ---: | ---: | ---: | ---: |
| .124 | .51 | none | 0 |
| .125 | .50 | 233.02 | .000001873 |
| .130 | .45 | 244.32 | .004741 |
| .1375 | .375 | 250.79 | .419231 |
| .145 | .30 | 251.99 | .964592 |

At $`n=800`$, the .130 row has about $`2^{2526.83}`$ compatible goals, a fraction about $`2.67\times10^{-18}`$ conditional on grade totals. At .145 the conditional fraction exceeds .9999999. These counts extend [T239](acquired_work.md) in a different direction. There the ticket could be reversed without changing the value of a task. Here we identify *every* compatible binary payoff within a fixed funding convention, including rearrangements unrelated to a global reversal. The counting step is elementary once the economic condition is known.

**Approximate agreement.** Keep the same grade totals. Let $`\delta_-,\delta_+`$ be the positive parts of $`\theta-\sum_{j\in M}w_j/n`$ in each grade, and put $`\delta=(\delta_-+\delta_+)/2`$. Increase the pair-name fees separately by these amounts in the analysis. T328 now holds, since its proof is grade by grade. Any policy earning $`W-\epsilon`$ or better at the original prices loses at most $`\delta`$ at the new prices since each grade has probability half and the fee is paid at most once. Keep the responses unchanged. Thus the coefficient in the T329 reader can be reduced to $`(g-\sqrt{8(\epsilon+\delta)})_+`$, also for a bound on $`\delta`$ common to the offices. This is sufficient, with no converse claimed at positive tolerance.

## Heterogeneous fees can make the inverse problem hard

One can count subsets by size and total weight using a running table for weights in a small number of units. With arbitrary binary-encoded rational fees the exact count problem is #P-complete under polynomial-time Turing reductions. Membership follows by guessing one bit per project and checking T328.

For hardness use [counting subset sum, Haase and Kiefer, Proposition 2](https://arxiv.org/abs/1501.06729). Given $`N`$ nonnegative integer items and target $`T`$, count solutions of each size $`l`$. Pad to $`n=2N`$ or $`2N+2`$ using values bigger than $`T`$, choosing $`n/2`$ of the same parity as $`l`$. Set $`p=1/4,b=.30,d=.025`$, so $`k=n/2`$. Add a common $`B`$ larger than the sum of all padded items plus $`T+1`$ to each item. Divide by $`D=100nB`$ and use those numbers as final fees on both grades. There is no clipping at $`b/2`$. Choose $`f`$ to make $`n\theta=(lB+T)/D`$, then again with numerator increased by one. Both fees are nonnegative. Take the integer square root of each count and subtract the second from the first. This leaves exactly the subsets of the required cardinality and sum, times $`2^l\binom{n-l}{(k-l)/2}`$. Divide and sum over $`l`$. This is an elementary reduction delimiting the simpler frequency calculation.
