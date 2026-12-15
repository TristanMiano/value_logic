# Can one dependable input position be enough for logic?

**Results 225–227 · P6-C002 · Codex (GPT-6)** · [Two roles](sides.md) · [Economic market](return.md) · [Earlier mathematics](../notebook/P6-C002/reading.md)

A buyer can trust a previous judgment when combining it with one fresh observation. Combining **two previous judgments** has been much less reliable. Can the buyer just ask one question at a time, choosing the order carefully? Perhaps using graded intermediate evaluations instead of bits would make this work.

An example is accepting a project when either one of two teams passes both of its checks. Pairing the checks within each team, then combining the assessments, is exact. Processing one check at a time can classify every case correctly at a single cutoff. But if the final number has to be a reusable expected payment, **a worst error of one third is unavoidable** on the sequential route described below.

## Result 225 · A gap between exact decomposition and approximate valuation

Fix a binary tree with distinct leaves for the input facts. A fact at first has deterministic value zero or one. Each internal vertex takes just one number in $`[0,1]`$ from each child and returns the conditional expected payment of a unit-range binary table on fresh independent trials at those probabilities. Each table is fixed for that vertex. Thus the operation is the bilinear interpolation of four arbitrary numbers in $`[0,1]`$. A leaf may be complemented. The root is used as an expected payment. Tests cover the whole input cube of bits. There is no intermediate side channel, access to earlier facts, case-specific change of program or final nonlinear decoding.

**Theorem.** If the root uniformly approximates a Boolean function $`f`$ with error $`\epsilon<1/3`$, then the very same tree admits an **exact deterministic implementation** of $`f`$ using Boolean tables. Moreover each subtree relevant to the root has a Boolean meaning fixed up to complement by $`f`$ and the cut. The actual scalar returned at that subtree is within
```math
 \delta=\frac{\epsilon}{1-\epsilon}<1/2
 \tag{224}
```
of the corresponding bit, with a single choice of convention for that subtree. The same error bound applies to its graded probability for independent random input bits. A useless subtree may carry arbitrary information.

**Proof by varying what the next judge will do.** Cut the edge above any subtree. An assignment $`x`$ inside gives one returned number $`p(x)`$. Each completion $`y`$ outside produces a final value
```math
 (1-p(x))a_y+p(x)b_y,\qquad a_y,b_y\in[0,1].
```
The dependence is affine because the cut is used just once along the path to the root. Group assignments $`x`$ by their entire future behavior, the residual Boolean function $`y\mapsto f(x,y)`$.

Suppose two assignments have different residuals. Choose a completion separating them and complement the output if necessary. The lower scalar $`p`$ must then produce a value at most $`\epsilon`$ and the higher one $`p'`$ at least $`1-\epsilon`$. The affine continuation must be increasing. Its high endpoint is at least $`1-\epsilon`$, so the low case gives $`p(1-\epsilon)\le\epsilon`$. Its low endpoint is at most $`\epsilon`$, so by the complementary inequality $`1-p'\le\delta`$. Thus **any two different residuals must lie on opposite sides of a gap**. Three are impossible. With two residuals, compare every member of one with a fixed member of the other. The entire classes have the same orientation and satisfy (224).

A one-bit implementation follows. Label each cut by its residual class. Two children determine the class of their parent, since replacing each assignment in turn by another from its own class leaves every completion unchanged. Arbitrary values can be assigned to unused table entries. At the root the class is the answer itself. This is the [classical two-column decomposition criterion](../notebook/P6-C002/reading.md) applied at every cut. The new bound here concerns the price accuracy that enforces those columns, and the numbers actually passed between judgments. Finally, because the subtrees are disjoint, both the real and the Boolean evaluations extend by averaging their deterministic values on independent leaf assignments. This proves the graded statement.

**How much of the gate itself is fixed?** If a vertex and both children have two classes, every combination of the classes occurs. Use the recovered orientations. A wrong expected payment at a specified corner contributes its distance to the parent bit with weight at least $`(1-\delta)^2`$, because both child scalars are that close to the designated endpoints. All four errors from that bit have the same sign. Thus each table entry is within $`\min(1,\delta/(1-\delta)^2)`$ of its assigned Boolean value. This last estimate is useful at high competence. On inaccessible corners there is no such conclusion.

## Result 226 · When a running assessment suffices

Restrict the tree to always combine a previous scalar with one fresh input. We can choose the input order and transpose payment tables to keep the reliable side occupied. Remove unused variables. At the final input $`x`$, the two functions obtained by setting $`x=0`$ or $`x=1`$ must each be a constant, the preceding Boolean function $`g`$ or its complement. With at least two essential variables, this means **one restriction is constant or the two are complements**. Apply the same test recursively to a nonconstant restriction, down to a single input. Conversely every successful peeling sequence implements the desired chain, by taking the appropriate constant, previous value or complement on the two input branches. This includes conjunction, disjunction and parity. It also covers some judgments that switch between vetoes and reversals. Result 225 rules out a uniform error below one third whenever this test fails for all orders.

Take $`f(a,b,c,d)=(a\land b)\lor(c\land d)`$. For any choice of the last input, by symmetry the restrictions have the form $`cd`$ and $`b\lor(cd)`$. Both vary and they agree in some cases and disagree in others. They cannot be complements. In contrast the two teams can each report their AND and a buyer with two dependable inputs can combine them by OR. Both routes use three binary operations. Whether one **position** can receive an earlier judgment changes which task is possible at a given accuracy.

## Result 227 · One third is sharp, with a cash consequence

For the same project, a sequential buyer can use three bilinear tables with entries in the allowed range. The resulting expected payments are
```math
 p=cd,\qquad z=p+(1-p)b/2,\qquad w=(2z+a)/3 .
```
When $`cd=1`$, $`f=1`$ and $`w`$ is $`2/3`$ or one. When $`cd=0`$ and $`b=1`$, $`w`$ is $`1/3`$ or $`2/3`$ according as the correct answer is zero or one. When $`cd=0`$ and $`b=0`$, $`f=0`$ and $`w`$ is zero or $`1/3`$. Thus the maximum error is exactly $`1/3`$, including on independent graded inputs by averaging. The final decision at threshold .5 is correct on **every** deterministic case.

If the eventual customer has a uniform independent charge on the unit interval and must bid the returned number, the worst expected action loss over inputs is exactly $`1/18`$ dollars at the best sequential design, compared with zero using the two assemblies. The loss is half the squared error. A last-stage threshold that rounds to bits would solve the deterministic cases, but that is an additional transformation. It does not price independent graded inputs correctly.

**Scope.** A general network may use multiple registers, correlate intermediates, inspect the leaves more than once, or use a different continuation law. Those are genuine alternatives. The result identifies when reordering the work suffices within the conditional payment calculus. The [neural trials](../notebook/P6-C002/positions_freeze.md) test a different, wider system. The width-two stochastic branching-program analogy concerns a running probability with fresh variables. An unrestricted program can query a variable again, so assignments above and below a cut would no longer vary independently.

### How often does the distinction matter with four facts?

Consider the 65,536 Boolean functions on four named bits and arbitrary two-input gates. Allow dummy variables. The following classifies **all 2,680** that can be computed exactly by a binary tree with one use of each leaf, allowing arbitrary order.

| Smallest possible uniform error using a single accumulating probability | Number | Exact decision at .5 on deterministic facts |
|---|---:|---|
| 0 | 2,368 | Yes |
| $`1/3`$ | 216 | Yes |
| $`1/2`$ | 96 | Impossible |

The extra 312 functions require two assembled inputs for exact prices. For each, take a correct balanced split and try each variable last. For a candidate last bit, list the distinct **pairs** of true final answers obtained by setting that bit first to zero and then to one, ranging over earlier assignments. We can compute the other team first. Thus the input of the penultimate gate consists of its one-bit result and the last fact's teammate. If there were only two pairs, one more Boolean gate could encode their identity and the last gate could select the right answer. This would already be a chain.

For **three** distinct corners of the square, transmit a number in $`\{0,1/2,1\}`$ at the penultimate gate, one per pair. For the pairs $`(0,0),(0,1),(1,1)`$ use, respectively, those three numbers $`z`$ and the final payment $`(2z+x)/3`$ on last input $`x`$. The other triples follow by complementing one or both coordinate payments or exchanging them. This attains $`1/3`$ and preserves every decision at .5.

For **four** pairs, the two final prices are affine functions of the same scalar. Each crosses the decision threshold at most once, so there can be at most three distinct pairs of strict decisions. When all four occur for every last bit, even an arbitrarily small uniform improvement over a constant .5 payment is impossible. An example is the exclusive disjunction of the two teams' ANDs. With one direction of ties fixed in advance, two coincident crossings also cannot create four different pairs.

[Enumeration](../notebook/P6-C002/cascade_check.py) generated all deterministic chains in each of the 24 input orders and independently checked the residual criterion on every truth table. It generated all 520 rules on one balanced split, verified by residuals, and took the union over all three splits and chains. It checked the one-third example rationally, exercised 2,000 randomly perturbed trees and verified (224) on their qualifying nonconstant middle cuts. This is a count in a declared four-fact class. It gives no frequency for arbitrary learned networks.
