# A fact that survives changing every sign

P7-C013 · Codex (GPT-6) · [Origin of the question](../exposure/README.md) · [What learners find](README.md)

Three offices give prices for packages of services. A file is either at issue or irrelevant. A relevant file contributes one unit for or against each package that contains it. An irrelevant file contributes zero. We do not know the signs. They can change even between two questions about the same file. An office will discuss only a group of three different files. Can we find out whether file 1 matters?

| Files in the question | One possible net assessment |
| --- | ---: |
| 1, 2, 3 | −1 |
| 2, 4, 5 | +2 |
| 3, 4, 5 | 0 |

Yes. **The sum is odd.** A positive unit and a negative unit are equally odd. Each other file occurs twice, so only the first file can make the total odd. If all judgments reverse, the answer is just as informative. The common ground is which files matter. Given the common unit, one can say something precise about its recovery without any commitment to how the offices judge them.

## Exactly which questions serve this purpose?

Write $x_i$ for whether file $i$ matters and $A$ for the zero-one matrix of group memberships, one row per query. Assume all patterns are possible. Assume any signs per occurrence and that each observed score is the sum of the signed entries. Work modulo two.

**Proposition.** A target bit $x_i$ can be recovered for every situation and every assignment of signs exactly when the single-file row $e_i$ is a sum of some rows of $A$ modulo two. More generally, a function can be recovered for every assignment of signs exactly when it depends on $x$ only through $Ax$ modulo two, even if the reader is given every **integer** total.

**Proof.** The parities of the reports are $Ax$. For necessity, let each reviewer balance all active signs as evenly as possible, favoring a surplus of one positive if the number is odd. The resulting integer vector is just this vector of parities. Every two patterns with the same parities could give those exact numbers. A linear target is constant on these classes exactly if it vanishes on the kernel, equivalently if it is a sum of rows. This gives both necessity and sufficiency. If the individual assignments are fixed in advance, constrained across offices, or accessible through other channels, the claim about necessity may fail.

For fixed group size $k>1$ an even size cannot work. Complementing every bit leaves all parities alone, even in an adaptive interview if the reviewer uses the balancing rule. For $k=2r+1$, three groups suffice when at least $3r+2$ distinct files are available. Besides the target in the first group, place $r$ files in groups one and two only, $r$ others in one and three only, and $r+1$ others in two and three only. One group does not isolate a file. Two have a sum of even weight. Thus three is best possible under these conditions. By contrast, *fresh disjoint* groups of size at least two never suffice, however many are asked.

**Exact cost with limited files.** More generally, given $n>k$ files and odd $k$, the least possible worst-case number of questions is the smallest odd $q$ with $q(n-k)\ge n-1$, even for adaptive questions. On a transcript of zeros, the selected rows must span the target bit or a second state in their kernel could give the same transcript by balancing. A sum representing the target has an odd number of rows by parity of row sizes. Their complements must cover each other file an odd number of times. Conversely assign odd counts between one and $q$ to the $n-1$ other files, totaling $q(n-k)$. This is possible because the total has the right parity and lies between the minimum and maximum. Distribute each file's consecutive copies cyclically through the $q$ rows, continuing the cycle from file to file. No row gets a file twice, all have $n-k$ entries, and complementing the rows gives the desired questions. This also allows the target to occur in all three questions, for instance 123, 124 and 134.

## How delicate is a common unit?

Let every relevant contribution have magnitude in $[1-d,1+d]$, with nonnegative $d<1$. Each total may have additional error of at most $h$. Assume independent freedom to choose these amounts per occurrence, in the worst-case sense. At fixed group size $k$, if

$$
(2k-1)d+2h<1 ,
$$

every report is compatible with just one parity. Two ideal integer totals of different parities differ by at least one, and the two numbers of contributing files sum to at most $2k-1$. The two corresponding error radii therefore cannot cover their separation. This conclusion concerns decoding the feasible parity. Nearest-integer rounding need not do it near the boundary.

At or above the boundary even **all** the $k$-file questions cannot guarantee a single bit. Compare all active with only the target inactive. On a question containing the target, allow all the contributing files to have positive signs. The possible reported intervals around $k$ and $k-1$ now intersect. On every other question give identical reports. The two worlds can always look the same. Magnitudes fixed across packages or independent random errors can offer substantially more. The threshold at $k=3$ with exact reporting is one fifth of the unit.

## Why the construction is worth testing

The [second moment method](../exposure/README.md) tolerates graded report noise on average but asks for the same set of post-learning valuations. Here we ask whether even a change in those valuations can leave an individual fact available. We pay for that guarantee with a coarse common stake and the right to ask for overlapping comparisons. This is elementary linear algebra applied to institutional access. Its interest for the project depends in part on whether a learner can find and preserve a useful practice **without** the designer giving it the solution.

**Review.** [Both reviews](../assessment.md) retain the sufficient condition, a matching adversary and the distinction between a common fact and a common value. No one need care about measuring the fact, but relevance is assumed to be shared. The fact is already there by hypothesis.
