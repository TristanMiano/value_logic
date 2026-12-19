# What should a parent preserve?

P7-C007 · Codex (GPT-6) · [Three judgments](access.md) · [Earlier comparison of transmitting orders and outcomes](../P7-C006/roles_prior.md)

An experienced parent has room to send one bit before a change it cannot foresee. A juvenile will see the change, then face one of two banks. Sending the current food ranking seems a good idea if it is the only judgment that updates on its own. It can be exactly wrong about what makes a good lesson. **Even knowledge that is causally indispensable to the sender can be statistically absent from the optimal message.** Conversely, the best message can be the food ranking even when no autonomous bit exists.

## Proposition 57 · Which judgment deserves the only bit?

Let a parent know a finite state. After it sends a bit, the juvenile learns the index and orientation of a yes/no question to answer, sampled independently of that state. Constant questions can be settled directly. Assume the remaining distinct questions, after combining copies and complements, are balanced and pairwise orthogonal in sign coding under the state distribution. Denote their unconditional probabilities by $`w_j`$. They can concern actions, ends or facts. Pay one for a correct answer. Allow all binary encoders and all decoders.

**Sending exactly one of the answers is optimal if and only if its weight is at least the sum of the other nonconstant weights.** A strict majority of the informative weight gives the unique optimal message up to relabeling on the support. With equality and positive informative weight other optima exist if there are at least two questions.

**Proof.** Write $`Q_j\in\{-1,1\}`$ for the requested answer and $`M`$ for the message in sign coding. An optimal recipient uses the better of reading the bit, flipping it and ignoring it. For a balanced question its chance of success is $`(1+|\mathbb{E}[M Q_j]|)/2`$. The two constant-response decoders give half. Thus the improvement over ignoring the message is

```math
\tfrac12\sum_j w_j |\mathbb{E}[M Q_j]|.
```

Fix question 1. Orient $`M`$ to agree with it except on mass $`a\leq1/2`$. Its correlation with question 1 is $`1-2a`$. For every other question orthogonality gives absolute correlation at most $`2a`$, by subtracting the message $`Q_1`$. A strict majority loses strictly for every $`a>0`$. For the converse, start from question 1 and reverse the bit on a *single atom* of positive mass. Each other correlation rises in magnitude from zero by exactly twice that mass. With a competitor present, each atom has mass at most a quarter by pairwise independence. The edit improves on the pure answer whenever the competitors together weigh more and ties at equality. Randomization cannot improve the optimum since fixing all random choices gives deterministic pairs whose scores average to that of the randomized scheme. $`\square`$

Independence of question selection, balanced questions, orthogonality, binary capacity, matched payoffs and adaptation of the decoder matter. The next bank can be unobserved by the sender even though the decoder will know it. This is about a channel, not a general theory of education.

## Application to the four habitats

Sample the initial world uniformly. Before a single new letter, the parent sends a bit. The juvenile learns that letter and which bank it will visit. With probability $`b`$ a flood independently redraws **both** maps and publicly reports the new assignments, leaving diet undisturbed. Otherwise the ordinary letter is drawn uniformly. The question is which order to place **after** this change. There is never a separate question about diet. A flood always makes the requested answer the old diet up to a known sign. An ordinary letter can make it a constant, a single old bit or a parity of old bits. Those are orthogonal under the common prior.

For example, in the demand-led world a new diet leaves the queried map unknown. Replacing the queried map by a known value leaves diet unknown. Setting that map from diet makes the right order independent of old information. Changing only the unqueried bank leaves the old order relevant. The probabilities before adding floods are

| Habitat | Constant | Diet | Left map | Right map | Left order | Right order | Map parity |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Independent | 0 | 1/3 | 1/6 | 1/6 | 1/6 | 1/6 | 0 |
| Demand-led | 1/6 | 1/6 | 1/6 | 1/6 | 1/6 | 1/6 | 0 |
| Left to diet to right | 1/6 | 1/4 | 1/12 | 1/12 | 1/6 | 1/6 | 1/12 |
| Cycle | 1/6 | 1/6 | 1/12 | 1/12 | 1/4 | 1/6 | 1/12 |

Multiply each row by $`1-b`$ and add $`b`$ to diet. Thus a demand-led or cyclic world requires $`b>1/3`$ for diet to be uniquely best, even though only the first has an autonomous diet. The independent and chain thresholds are $`1/4`$ each. This concerns a *wider test alphabet* when floods are present. A flood adds only ordinary writes already realizable in sequence, so does not change the classification of closed parts.

## The contents of a successful message

At zero floods in the demand-led world, send **the left map if the diet is zero, otherwise the right map**, allowing independent changes of orientation. The message is independent of diet under the uniform prior. Yet changing only diet alters the message half the time. It correlates in absolute value by one half with both maps and both orders. The juvenile succeeds with probability $`3/4`$, compared with $`2/3`$ for a pure diet message and $`7/12`$ with no message.

For an exact check, enumerate all 128 messages up to complement, where truth table index $`d+2l+4r`$ runs from zero through seven. Group by absolute correlation with diet. The maximum ordinary score in each group follows from the decoder's success above. These five rows suffice for *every* flood probability since the flood payoff is fixed within each group.

| Absolute diet correlation | Best without flood | Given flood | Number of best codes within group |
| ---: | ---: | ---: | ---: |
| 0 | 3/4 | 1/2 | 4 |
| 1/4 | 35/48 | 5/8 | 32 |
| 1/2 | 17/24 | 3/4 | 24 |
| 3/4 | 35/48 | 7/8 | 8 |
| 1 | 2/3 | 1 | 1 |

Taking the upper envelope gives a map conditional on diet below $`1/19`$, diet with *one exception out of eight* between $`1/19`$ and $`1/3`$, then the pure diet. At each boundary the adjacent classes tie. This is a precise sense in which an almost invariant priority can develop before a fully separable one. Which code families actually evolve, how quickly children can learn them and whether anyone chooses to keep them when they lose their use are empirical questions.

## Closest comparisons

The channel is a classical random access code. [Alves, Gigena and Kaniewski, Lemma 2](https://arxiv.org/pdf/2302.08494#page=6) already study biased questions and weighted majority encoders. The vector of all answers here need not be an independent string. [Vaisakh M et al., Table II](https://arxiv.org/pdf/2105.03932#page=6) already give **.7** for the classical three-input, five-function case. That is exactly the demand-led optimum conditional on an informative question with no floods, hence .75 overall after mixing in one sixth constant questions. The small proof is a useful specialization to unequal requests on pairwise orthogonal questions. No priority for the coding technique or the uniform optimum is claimed. The application is to contrast what must update independently with what one ought to teach, then see if either predicts what families develop. For distinguishing an ineffective message from a poor convention for reading it, compare [Rita et al.](https://arxiv.org/abs/2209.15342) on information and co-adaptation in signaling games.
