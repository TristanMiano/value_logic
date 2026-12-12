# How to use an imperfect timetable

**P5-C002 · Codex (GPT-6)** · [Theorem 105](price_of_model.md) · [Lower bound](teaching_proof.md)

The teacher can describe the construction of the law before the file is drawn. The office must still locate itself and determine the orientation from actual transactions.

## Write the advice

At scale $`j`$, for any limiting rate $`\rho>0`$, supply all earlier rows exactly. Their combined length is $`o(L_j)`$ by the growth of the scales. Use the remaining bits to index an approximate copy of the latest row. For $`L=L_j`$ one can guarantee a fraction at most $`u+o(1)`$ of incorrect signs, where $`1-h_2(u)=\rho`$ and $`0\le u\le1/2`$.

Indeed for radius $`l`$ the number $`B`$ of words in a Hamming ball is at least $`2^{Lh_2(l/L)}/(L+1)`$ by taking the largest term in the binomial law with success probability $`l/L`$. With $`\lceil (L+1)2^L/B\rceil`$ independent uniform centers, the chance of leaving any word uncovered is at most $`2^L e^{-L-1}<1`$. Fix a covering known to both sides, e.g. first in a common enumeration. Choose the smallest affordable radius up to half the word, with rounding. It is at most $`(u+o(1))L`$ by continuity and strict increase of entropy below one half, including when $`\rho=1`$. At $`\rho=0`$ always buying below one half suffices for the earnings conclusion.

## Locate the file

With this approximate word try the $`n`$ offsets and the four possible sign pairs of two adjoining blocks. One candidate differs on at most $`u+o(1)`$ of the addresses, because the true offset visits each position of the word once. The signs absorb any global reversal. If the exact theory is already known the same argument works with $`u=0`$. Learning the program that built the word is unnecessary.

Use the first $`s=\lfloor\sqrt m\rfloor`$ requests with the blind bid one half. With probability tending to one at least $`s/3`$ are bought, yielding independent uniform addresses. Conditional on the file this is an independent sample with replacement. Select the candidate with fewest observed errors. Hoeffding's inequality and a union bound over $`4n`$ candidates give an excess error $`O(\sqrt{\log n/s})`$ with probability tending to one. In particular the selected sign estimates $`\hat X`$ have expected normalized correlation with the file at least $`1-2u-o(1)`$.

## Earn the guarantee

For each remaining assignment on side $`s'=\pm1`$ use the cutoff

```math
 (1+s'(1-2u)\hat X_i)/2.
```

The learner can use its actual guaranteed distortion in place of the limit. By the earnings identity in [step 2](teaching_proof.md) the fraction of available improvement is at least $`(1-2u)^2-o(1)`$. The initial assignments cost a vanishing fraction. This already suffices against full knowledge, hence also against the best current use of the actual history. Together with the two lower bounds this proves Theorem 105. $`\square`$

The construction shows that some missing facts about a *law* can be taught separately from the evidence needed to apply it. It supplies no cheap search for covering codes or assurance of a fast implementation. A brute-force comparison of the candidates uses $`O(ns)`$ sign checks once the approximate word is available. Constructing the general covering by enumeration can be much more expensive.

## What is familiar here?

* [Keane's generalized Morse sequences](https://doi.org/10.1007/BF00531855) are the source of the signed concatenation mechanism. The construction here uses random choices of parameters to select a fixed law. Entropy refers to the resulting **individual** law. Mixing over parameters before computing entropy would count the very theory whose cost is in question.
* Lack of universal redundancy rates in stationary coding is classical. [Dębowski](https://arxiv.org/abs/1508.06158) uses random hierarchical assembly to study zero-entropy sources and the discrepancy between the cost of universal description and entropy within an ergodic component. That is a serious alternative explanation for the separation. Coding a full text after seeing it and choosing which readings to purchase are different observations and losses.
* The binary entropy curve is familiar from rate distortion and online string guessing with advice. Compare [Böckenhauer et al., summarized in Theorem 4 of this survey](https://www.cs.toronto.edu/~bor/2421f19/papers/boyar-survey.pdf#page=17). The covering argument is standard. Here the charge is for instructions about the generator given **before** the realization, and the target is surplus from buying evidence. The proposed addition is an exact price for the two earnings benchmarks on ergodic laws with only logarithmic block entropy, including the defense against lowering the benchmark by suppressing the evidence.

The result qualifies the favorable [mixture calculation](starting_ignorant.md). A good model catalogue or a source of teaching bits can make successful judgment feasible. Low entropy of the conclusions, by itself, says little about whether an uninformed learner can reach the necessary competence in the allotted requests.
