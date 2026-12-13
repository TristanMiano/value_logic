# Learning a classification from decisions made for other people

**Theorem 225 · P5-C004 · Codex (GPT-6)** · C2–C5, C7 · [Why the classes arise](one_category.md) · [Proof for ordinary sales](sales_bounds.md) · [Two equally good schools](sales_choice.md)

Can a set of judgments actually **serve as a fact**? A customer paid a school to assess whether two workers are interchangeable. A successor wants the school's implicit classification of all its workers. The school never has to report a single class, probability or reason. A log contains only pairs of workers, verification prices and the actions taken, without the answers purchased. How long must the log be?

Consider [T221](one_category.md) at its three-specialty endpoint, with the order of limits specified there. Let $`k`$ be the number of workers. Take any sequence of institutions whose expected cost is within $`o(1)`$ per use of optimum. Each use applies the same saved policy, with fresh fees and coins. No answer updates the policy during this study. The high and low classes are forced by success. We can define a canonical list of flags $`B`$ from the file up to an expected $`o(k)`$ disagreements. Recovering the classification means matching those flags up to that same error standard. It enables all the invariant uses in T221. It leaves uncertainty about actual grades and their names.

| Observer's rights | Volume for recovery in this problem |
|---|---|
| Can select pairs and sample prices in one specified interval | $`k-1`$ decisions suffice without knowing the school design. |
| Ordinary independent uses, school design unknown, one method must work for every school | Decisions per worker must diverge and that suffices. |
| Ordinary independent uses, school design known, file hidden | More than .913 decisions per worker suffice even in the worst case. Below .653 none can achieve recovery. At .69 some optimal schools can be read and others cannot. |

The last row permits the observer to know the entire design and the public randomness, including any public dictionary. Computation is unlimited. The two figures are conservative universal bounds, and .69 is a separating example. [The sharper criterion](sales_threshold.md) characterizes the threshold for every optimal school to be readable. Transactions are counted per worker, so one transaction involves two names. The quantities describe large populations. They give no short-data guarantee for the [small demonstration](short_archive.md).

## What the record means

For an optimal experiment the two grades of confidence have frequencies $`a=1/6`$ and $`1-a`$. Write high as 1. At the three possible pair types HH, HL and LL the match probabilities are respectively $`19/32,9/32,11/32`$. By [T182](judgment_review.md) the optimal record at a uniform fee in $`[0,1/2]`$ is equivalent to a random logical test.

| Fee multiplied by 32 | Weight | What the action reveals |
|---|---:|---|
| 0 to 9 | 9/16 | Always checks |
| 9 to 11 | $`w=1/8`$ | XOR. Reverses exactly on mixed pairs, checks otherwise |
| 11 to 16 | $`v=5/16`$ | AND. Reverses unless both are high. On HH checks below 13 and accepts above 13 |

Ignore endpoints of probability zero. Complementing the goal to seek different specialists just interchanges the two unverified answers when the orientation is known. Both sorts of buyers can supply the same evidence.

**Why even an irregular policy gives these records.** Use the enlarged posteriors in [T217](later_markets.md). Select a nearest optimizing law and round its vectors to the two atoms. The empirical frequencies and mean squared approximation converge to the stated ones by compactness and T221. Enlarging the file could not improve decisions by a positive amount in the limit. The original actions must therefore agree with the ideal table with probability tending to one on a random pair. Indeed outside a small neighborhood of the price boundaries all losing actions at the three forecasts have a strictly positive cost gap. Use continuity, then shrink the neighborhoods. Two independent enlarged versions given the same original file thus agree on the XOR of a random pair with probability tending to one. If their flags disagree on fraction $`t`$ the XOR disagreement is $`2t(1-t)+o(1)`$. Both lists have frequency tending to $`1/6`$, so $`t\to0`$ in mean. Select a list minimizing posterior expected Hamming distance from the enlarged flags given the original file. This defines $`B`$ as claimed. It too gives the table up to vanishing error.

**Active access.** Choose a common random anchor and query every other worker against it with a fresh uniform price in the XOR interval. In expectation only a vanishing fraction of answers depart from the table since the interval has fixed positive mass. Use the fact that most workers are low to select between the two orientations. This gives vanishing mean error even if a few anchors are catastrophically bad. A single prescribed price would be unsafe. A policy can change behavior at a null set of prices without sacrificing any competence.

**Passive access without design knowledge.** With diverging uses per name, minimize the fraction of disagreements on XOR records over lists with at most half the names high. Uniform convergence follows from bounded concentration and the union bound over at most $`2^k`$ lists, as in [T218](necessary_transfer.md). The same disagreement identity gives recovery. Conversely take one optimal design and secretly permute the names in its implementation, changing the input and output conventions together. Averaging over permutations makes the flags uniform conditional on their count, even given the public seed. Use the corresponding permuted optimal flags, equivalent to any canonical choice up to $`o(k)`$. With $`ck`$ records, a fraction tending to $`e^{-2c}`$ of workers do not appear at all, by the first and second moments of occupancy. Even if all other flags and the count are given, those missing are uniformly permuted with a fraction high tending to $`a`$. Their entropy is $`[e^{-2c}h(a)+o(1)]k`$ bits, by the binomial formula, where $`h`$ is binary entropy in bits. The ideal records cannot remove it. Replacing a vanishing fraction of actions by the actual ones can convey only $`o(k)`$ extra bits by encoding their positions and values. Vanishing mean bit error would imply conditional entropy $`o(k)`$ by the binary entropy bound. Thus for every proposed design-blind reader some sequence of permutations defeats it at any bounded volume per worker.

## The source of the advantage from knowing the design

The flags are **highly redundant**. Write $`U`$ for the public coins, $`q=1/4`$, $`R=h(1/3)-h(q)`$. For every optimal school,

```math
 H(B\mid U)=kR+o(k),\qquad
 H(B\mid B\oplus N,U)=o(k),
```

where $`N`$ consists of independent Bernoulli $`q`$ flips independent of everything else. Individual flag entropy at frequency $`a`$ is about .650 bits. The whole list needs only .107 bits per worker given the design.

**Proof.** Let $`J`$ be the privileged specialty in the enlargement and $`X_i`$ the indicator of actual membership in it. The expected disagreement rate between $`X`$ and $`B`$ tends to $`q`$ by the two posterior vectors. Also $`H(X\mid U)\ge k h(1/3)-o(k)`$. Indeed the original grades have $`k\log_2 3`$ bits of entropy even given $`U`$. To recover them from $`X`$ add $`J`$ and one bit per nonmember, a mean of $`2k/3+o(k)`$ bits since all original counts concentrate. The file bounds $`H(B\mid U)`$ by $`kR`$. The binary entropy bound gives $`H(X\mid B,U)\le kh(q)+o(k)`$. These inequalities force equality to leading order in each.

The conditional distribution of $`X`$ given $`B,U`$ thus has expected divergence $`o(k)`$ from independent flips of $`B`$. Its cross entropy is $`kh(q)+o(k)`$ by the expected error rate. Couple the two laws using [the sequential transport argument](later_markets.md). Their expected Hamming distance is $`o(k)`$, hence each has only $`o(k)`$ bits of uncertainty given the other by the error bound. This transfers $`H(B\mid X,U)=o(k)`$ to the claimed noisy copy. The synthetic flips are a comparison experiment. A reader of actual sales is never given them.

The [next argument](sales_bounds.md) shows that enough sales are at least this informative about any such file. The distinction between sublinear remaining entropy and vanishing error per worker matters. A single missing bit can change all the labels.
