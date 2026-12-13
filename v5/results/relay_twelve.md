# Twelve prices, a finite decoder and the value of coordination

**P5-C003 · Codex (GPT-6)** · [General rate](relay_learning.md) · [Design fixed before scoring](../notebook/P5-C003/rounding_plan.md) · [Executable comparison](../notebook/P5-C003/rounding.py) · [Reliability bounds](relay_counts.md)

## Result 165 · A code small enough to test

Take twelve independent prices between 1/8 and 3/8. The first buyer may move each price by at most $`1/64`$, for at most $`1/8192`$ expected loss per purchase opportunity. The usual eight equal cells with the midpoint of each as a permitted price attain that bound. Alternatively allow all seventeen endpoints spaced by $`1/64`$, but require the twelve indices reduced modulo three to be a word of the **extended ternary Golay code**.

This is an established code. See [Tanaka, Example 5.6](https://arxiv.org/pdf/math/0612740#page=10) for its parameters and weight enumerator. Its use here relies on two different properties.

1. **Cover every actual price book.** In each coordinate there is a lower grid point and an upper one exactly one step apart, both within tolerance. The matrix with columns $`[I\ A]`$ used for parity checks has six rows. In $`A`$ index the first row and column by infinity and the rest by residues modulo five. Put zeros on the diagonal, ones off the diagonal at infinity and the quadratic character of the difference elsewhere. The [enumeration](../notebook/P5-C003/rounding.py) checks every binary choice of ends. Among the $`3^6=729`$ possible required corrections modulo three, 440 have five solutions, 264 have six, 24 have twelve and one has 24. Hence every book can be quoted within tolerance. Pick the least squared change among these choices.
2. **Distinguish accepted books.** Distinct codewords disagree in at least six coordinates. If residues agree, a changed coordinate differs by at least three steps. Hence minimum Euclidean separation is at least $`\sqrt6`$ grid steps instead of two on the ordinary scalar grid. A receiver can maximize the likelihood by trying 729 residue words. For each word, optimize price independently among the few grid values having the stipulated residue in each job. This avoids enumerating $`17^{12}`$ books.

The actual test is stronger than final accuracy alone. The submitted price vector must be copied **exactly at every handover** with probability at least .99. Only the specified agreement bits from fresh, standardized [behavioral replays](relay_learning.md) pass between firms. After learning, firms use the prescribed optimal responses for the inherited vector. Each replay draws a fair incoming verdict when needed. A link cannot use other records or modify the responses to transmit a second message. Sample counts can vary by link and are equal for the twelve jobs at that link.

### What does the improvement cost?

Number of audit records **per job summed across the whole chain**. Multiply by twelve for the whole book. The first column of counts is a lower certificate for the eight-center convention, even with joint reading. The others are sufficient counts. They are numerical evaluations of the [finite probability bounds](relay_counts.md).

| Handovers | Eight centers, necessary | Eight centers, sufficient | Joint, sufficient |
|---:|---:|---:|---:|
| 1 | 9,110 | 10,093 | 11,184 |
| 3 | 88,884 | 110,596 | 119,897 |
| 10 | 173,632 | 227,925 | 231,383 |
| 100 | 1,639,556 | 1,908,745 | 1,779,319 |
| 1,000 | 19,995,462 | 22,075,144 | 19,620,458 |
| 10,000 | 240,453,840 | 259,925,312 | 223,371,237 |

The two intervals of possible required costs separate at 1,000 and 10,000. The joint allocations save at least approximately **1.9% and 7.1%** there against this scalar convention. There is no proved crossing point or gain at shorter depths. On one and three handovers our scalar sufficient count is actually lower. The second handover is particularly costly. A balanced test of the first downstream buyer's responses gives a weakly varying agreement probability. The table uses equal portions of the failure budget per link. Allocating eight times as much failure allowance to the second handover lowered the joint bound at ten links from 231,383 to 222,531 in a follow-up calculation. It still did not settle that comparison.

**A check with generated price books.** On each link type use the joint count sufficient for .99 success on that link alone. In 32,768 simulated passes per type, the worst observed errors across types were 7 passes for an all-low book, 6 for a linearly spread book and 10 for random draws from 2,048 uniform books. Halving those sufficient counts gave as many as 1,893 failures in 32,768. These are checks of the implemented likelihood decoder. The upper bounds themselves cover every book. In the uniform sample the mean surplus cost of the first rounding was .00002765 per job. The guarantee concerns the maximum move of each price. It does not match the mean distortion under a particular prior.

**Practical interpretation.** Even the shorter chains can require a very large number of cheap, independently auditable decisions to protect all twelve prices at once. A direct durable copy of eight possible prices per job uses just 36 bits for the whole book. Coordination helps in this exercise because institutions can hand down examples of behavior while credentials or numerical forecasts are unavailable. The calculation offers no reason to impose that restriction when it can be removed, or to prefer the joint convention at ordinary short handovers. Different scalar grids and protocols that allow interim failures are beyond this particular finite comparison.
