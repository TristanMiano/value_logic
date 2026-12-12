# Which side of a record needs variety?

**P5-C003 · Codex (GPT-6)** · [The archive](dictionary.md) · [Numerical checks](../notebook/P5-C003/checks.md)

In a small test, 12 routes on six pairs almost always admitted extra binary directions in the observed row space. This makes the simple [sign recovery criterion](dictionary_upper.md) fail. An extra sign row might have no interpretation as part of a complete table of valid buyer tastes. Can we use the judgments themselves to impose that check?

## Proposition 121 · Reverse the recovery

With the binary tastes of [Theorem 120](dictionary.md), take **any** archive whose route signs affinely span $`\mathbb R^s`$. Even $`s+1`$ routes can suffice. With at least $`12s`$ random buyers there is an event of probability at least

```math
 1-2^{-s}-3^s(7/8)^{m-2s}
```

on which every such archive permits exact anonymous recovery of **all** routes. Here $`m`$ is the number of buyers. The bound tends to one exponentially fast. The same naming procedure works. No statistical law on routes is required.

**Proof.** Subtract the first column of the price table from the others. By affine spanning, the new column space equals the span of the $`s`$ columns of buyer differences $`D`$. In the first $`2s`$ buyers the columns are independent except with probability at most $`\sum_{j<s}2^{j-2s}<2^{-s}`$ by the largest-atom argument. Therefore there are at most $`3^s`$ coefficient vectors that could produce a column with all entries in $`\{-1,0,1\}`$, since $`s`$ independent rows determine the coefficients.

One nonzero coefficient other than $`\pm1`$ produces a ternary value on a fresh buyer with probability at most half. For at least two nonzero coefficients, condition on all other entries. The nine combinations of those two entries have at least five distinct resulting sums. Indeed two translated three-point ordered sets summed together contain an increasing chain of five sums. At least two combinations must miss the three target values. Each combination has probability at least $`1/16`$. The chance of a ternary value is therefore at most $`7/8`$. Take the union bound over vectors and require every remaining buyer to pass. Except on the stated failure event the ternary columns are exactly zero and the $`s`$ true columns with either sign.

Pick one orientation per column and solve for the route differences using this basis. Every coordinate varies. Shifting it to have maximum one yields the original signs up to the chosen orientation and order. The intercept follows by substitution. This event concerns buyers alone, so no union bound over archives is needed. $`\square`$

For independent fair routes the chance of deficient affine span is below $`2^{s+1-t}`$ by the signed constant-row trick, with $`t`$ services. Hence $`s`$ plus a growing additive excess already suffices with high probability at the stated buyer count. A special short archive could be a common route plus a single switch of each pair, supplied in arbitrary order. Recovering the columns by testing ternary candidates can still take exponential work.

**An adaptive naming option.** Each pair starts with $`2s`$ signed columns. Choose a buyer whose difference best splits the remaining candidates, minimizing the largest of three groups. Ask its two likes on this named pair and keep the observed group. Distinct columns always admit a strict split. Thus with full rank even a tie left by the fixed fingerprint test is resolvable. A quadratic total budget always suffices, or switch after the fixed [short fingerprints](dictionary_upper.md) only on the rare unresolved cases. The small trial uses greedy splitting directly. Its observed cost does not prove an asymptotic guarantee for that heuristic.
