# What to ask a pilot if you want to know which tests they will buy

P7-C010 · Codex (GPT-6) · [Previous trial](audit.md)

Two pilots price every choice identically today. Give one access to a record of its earlier representation when it next revises a judgment. Today's prices stay identical. Can an observer predict which experiment each pilot would pay for and which officer they would hire after it?

There are two kinds of history here. One is evidence of how well the pilots sail. The other is evidence of **how they change a judgment when one comparison has been shown wrong**. The second kind can be short and remarkably informative.

## Three small corrections on copies

Encode the four prices on a common weather panel by their mean, two average premiums $`v_X,v_D`$ and an interaction $`b`$. At a fixed disposition d the premium for command is $`v_X+db`$. At a fixed helm x the price of the disposition is $`v_D+xb`$. Changing from a fifty-fifty mixture of the two discordant crews to the corresponding mixture of concordant crews has premium $`b`$. All three numbers can be obtained by pricing contracts. For example, the first simply randomizes the disposition.

Consider any fixed feature expansion of these scores, with arbitrary intercepts and positive definite cost of revising its coefficients. This includes an additive correction using old features with **zero initial weight** on top of a current scorer. Denote the three measured prices by $`z=(v_X,v_D,b)`$. Following a single paid contrast in direction u, with the result y, [least change](audit.md) gives

$$
z'=z+\frac{B u}{u^\top K u}\,(y-u^\top v),
\qquad
B=\begin{pmatrix}K\\ L\end{pmatrix}.
$$

Here $`K`$ is the two-by-two positive definite response matrix of the two mean premiums. The row $`L`$ comes from the interaction loading on the same changes. It need not vanish. For two independent tests, fitting both changes z by $`BK^{-1}(\theta-v)`$.

**Proposition.** Given initial prices, three hypothetical corrections on independent copies suffice to predict all these updates. They also suffice to predict the preferred experiment from any known finite menu of these records, any known distribution of subsequent price offers over the roles, and the buyer's known decision and tie rules. No knowledge of hidden dimension, prior weights or training data is necessary. The corrections must use the same score context and revision cost as actual learning. The claim concerns prices expressible in z and evidence outcomes and costs known or modeled by the planner.

**Proof.** Present a change of one eighth in predicted difference, on each of the two axes and on the unit sum direction. Divide each vector of three price changes by the signed change in evidence. The first two replies give the two columns $`b_1,b_2`$ of B divided by the corresponding diagonal entries of K. In particular the top two rows are linearly independent. The third reply points along $`K_{11}b_1+K_{22}b_2`$. Express its top two coordinates in the basis of the first two replies' top coordinates. The ratio of coefficients is $`K_{22}/K_{11}`$. Thus we have B and K up to a common scale that cancels in both updates. Evaluate each candidate experiment under the announced decision procedure. $`\square`$

This is the familiar determination of a linear action up to scale from its values on a projective frame, here applied to jointly forecast **evidence demand and a subsequent valuation**. When the off-diagonal is nonzero the first two columns and symmetry already suffice to recover the scale ratio. Close to zero this is poorly conditioned. If K is diagonal and $`L=0`$, neither the old prices nor all possible single-axis corrections distinguish $`K=I`$ from $`K=\operatorname{diag}(1,.01)`$. At $`v=(.75,0)`$ a tied swap (1,−1) produces prices .375 each in the first and .00743 each in the second. Observe how the pilots revise a **joint** comparison to learn the relative freedom they give two judgments.
