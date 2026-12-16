# When practicing each reversal twice forces the unseen combination

**Results 323–327 · P6-C003 · Codex (GPT-6)** · [Two judgments](reversal.md) · [Information version](history_cost.md) · [Construction check](../notebook/P6-C003/reversal_check.py) · [Precedents](../notebook/P6-C003/reading.md)

A student can practice physically reversing a situation twice, and can practice reversing the contract twice. Must it also know what happens if one of each is done? With just enough memory for all the distinctions required by this market, **yes**. Every extra file can excuse one more wrong answer in *each* direction. Here the questions asked on a repeat do the work of checking where an intermediate answer actually landed.

## 323 · No separate teaching of mixed orders

Use the $`N=2L^2+2L+1`$ uncertain pairs $`v=(x,y)`$ of [321](reversal.md), all attainable. Let a deterministic recursive agent have at most $`N+e`$ possible files, no clock or original history available to the continuation outside the file. Let $`c(h)`$ be its current response. We write each correct price-card pattern as its level. An incorrect, even nonmonotone, pattern need not be a level. Choose one reference file $`h_v`$ for each state. Require on all of these
```math
 c(h_v)=x,\quad c(Fh_v)=y,\quad c(Rh_v)=-y,\quad
 c(FFh_v)=c(RRh_v)=x .
```
Here $`RFh`$ means F then R. No mixed sequence is required. Each letter acts both on the true pair by the table in 319 and, in these equations, by the agent's actual file transition.

**Theorem.** Among the $`N`$ starts, at most $`\min(e,N)`$ can fail $`c(RFh_v)=-x`$. The same bound applies to $`c(FRh_v)=-x`$. In particular zero excess files forces all reversal words.

**Proof.** All reference files are distinct. The F successor is certified by two answers, its own and another F. They are $`(y,x)`$. If it is a reference file it is exactly $`h_{(y,x)}`$ and the R request is correct. All $`N`$ successors are distinct since the pair is a permutation. Therefore at most $`e`$ can fall outside the reference set. For R use its own and another R, in the convention $`(c(h),-c(Rh))`$. This certifies $`(-y,-x)`$. With no surplus either transition reaches the intended reference file. Induct on word length. This proof uses the classical idea of a distinguishing continuation from state-machine conformance testing.

## 324 · Sharp in both directions at once

Let $`L\ge2`$. Within every column with fixed first answer $`p`$ there are at least two possible second levels $`q`$ of matching parity. Pick a cyclic permutation $`j_p`$ of those levels with no fixed point. Allocate one additional file for each of any $`\min(e,N)`$ distinct pairs $`(p,q)`$. Give this file current answer $`p`$, answer $`q`$ after F, and answer $`-j_p(q)`$ after R. These are consistent as a programmed machine. Send F and R from the extra file to any reference files with the specified first levels.

Start from the correct table on reference files and redirect two arrows per extra file:

* From $`(q,p)`$ redirect F into it.
* From $`(-j_p(q),-p)`$ redirect R into it.

No two redirects conflict for the same letter. On both entries the present answer and the same-letter repeat are exactly right. From the first entry, switching to R now gives $`-j_p(q)`$ instead of $`-q`$. From the second entry switching to F gives $`q`$ instead of $`j_p(q)`$. This attains both bounds. At $`L=1`$ a column can have only one possible second level. The upper bound still holds there.

## 325 · Without repeat practice

Even with $`e=0`$, F and R can send each reference state to $`(y,y)`$ and $`(-y,-y)`$ respectively. Both are admissible. These transitions give exactly the right single answers. Both mixed orders reply $`-y`$ in place of $`-x`$, failing on $`N-(2L+1)`$ states. More strongly, if every column has at least two second levels, one can replace the second component of each successor by an admissible level deliberately different from its true one. Every mixed order can then be wrong from every start. These witnesses concern a test of the initial answer and single operations. They provide reasons to *try* repeat practice, even though finite-width continuous networks can have far more files than the diagram calls for.

## 326 · Longer words and imperfect practice

For a fixed nonempty word of length $`d`$ with exact short tests, at most $`(d-1)e`$ starting states can give the wrong final price pattern. To see why, track until the first exit from the intended reference files. Each preceding true transition is a permutation. At most $`e`$ starts can first exit at any specified step, and an exit on the last step does not spoil its answer. Interleaved commands like a soft report can use the same argument on any guarded subset for which every ideal prefix stays in range and is injective. Also require the current and F responses after each such command on the references to certify its successor pair.

Here is a version with errors. Of the $`N`$ starts let $`G`$ have correct current and both one-letter answers. Let $`d_0=N-|G|`$. For each reversal $`a`$ let $`d_a`$ count all starts without the correct two answers **after** taking $`a`$ (current and another $`a`$, counting a start once if either fails). For a word $`a_1,\ldots,a_d`$, the failure count is at most
```math
         d_0 + \sum_{i=1}^{d-1}(d_{a_i}+e+d_0).
```
For this bound take the intended reference file for every ideal prefix even when it is imperfect. For a given transition, discard the at most $`d_a`$ starts that reach a bad two-answer test in the ideal trajectory. Among the others the tested successors are distinct. At most $`e+d_0`$ land outside the good reference set. Inside that set, identification is exact. Finally discard the starts with a bad reference just before the last command. Union bound. For nonuniform starts a count converts to at most the mass of that many heaviest starts.

## 327 · An effective memory condition for continuous files

Suppose instead that every one of the **tested** binary answers on the reference files and the tested successors is certified with logit margin at least $`\gamma>0`$. Assume for each card the functions returning its current, F and R logit from a file are $`K`$-Lipschitz there, $`K>0`$, including comparisons to untested mixed answers. If F followed by R fails on $`m`$ starts, there are at least $`N+m`$ files separated pairwise by at least $`\gamma/K`$.

Indeed use all reference files and the F successors of those $`m`$ starts. Distinct certified pairs differ on a current or F card with opposite margins. A failed successor and the reference with matching pair differ on an R card, with a margin at least on the reference side. This proves separation, also in reverse order using the other identifiers. A packing bound therefore gives the same prevalence test. It may be vacuous for a large network. A number of hidden units alone is no such bound.
