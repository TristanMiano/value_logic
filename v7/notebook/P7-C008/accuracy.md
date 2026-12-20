# Does the parent want to be right?

P7-C008 · Codex (GPT-6) · [Honest reviews](motive.md) · [Supply and prediction](wire.md)

Paying to help a hatchling when a reviewer thinks it will do well could express a desire to make the prediction **accurate**. A judge that pays just as much to have its own pessimism vindicated presents quite a different case from one that pays for the rescue whatever the prognosis.

There is a useful interpretation in between assuming that correctness is the only thing at stake and ignoring it altogether. Combine three concerns.

$$
W(x,q) = u_x + b(q) + S(q,x).
$$

Here $`x`$ is what happens, $`q`$ is a probability report, $`u`$ is a stake in the result itself, and $`b`$ a completely unrestricted valuation of the state of opinion. The owner can care about optimism, certainty, suspense or any mixture. The last term gives credit for being right. Require it to be **proper** and normalized:

$$
p\cdot S(p)\ge p\cdot S(q) \quad\text{for all }p,q,\qquad
S(e_x,x)=0.
$$

In other words, a report equal to the probabilities gives at least as good an expected accuracy score as any other report. At certainty, correct reports of either outcome are equally good. A score of zero for both perfect reports is a choice of origin. **Equality between them is a substantive convention about what counts as accuracy**. One can also test whether the criterion prefers good outcomes *as* predictions, apart from their correctness. All scores here are finite. This is not a requirement that the owner as a whole always prefer truthful beliefs.

## Proposition 145 · The direct stake as an integral of private prices

Suppose we know the private allocation prices at each opinion, as in [Proposition 143](motive.md) with pool chosen to equal the opinion. For $`0<t<1`$ let

$$
q(t)=(1-t)e_y+t e_x,\qquad
d_{xy}(t)= W(x,q(t))-W(y,q(t)).
$$

If the three-part model is valid, $`d_{xy}`$ is nondecreasing and

$$
u_x-u_y=\int_0^1 d_{xy}(t)\,dt .
$$

With just two outcomes, bounded nondecreasing $`d`$ is also **sufficient** for the model on all observable entries. In particular, with no stake in the actual result, the signed area of the price curve must vanish. Varying willingness to pay is entirely compatible with a fixed concern about success.

**Proof.** Set $`G(p)=p\cdot S(p)`$. Propriety says that $`G`$ is the supremum of the affine maps $`p\mapsto p\cdot S(q)`$ with equality at $`q`$. On the indicated edge it is convex, with supporting slope $`S(q(t),x)-S(q(t),y)`$. Its endpoints have value zero and admit finite supporting slopes too. Thus the slopes are bounded and nondecreasing and integrate to the endpoint difference, zero. The belief-only term cancels, proving the formula.

Conversely in the binary case put $`u_x-u_y=\int d`$. Take $`G(t)=\int_0^t[d(s)-(u_x-u_y)]\,ds`$. Both endpoints are zero and $`d(t)-(u_x-u_y)`$ is a supporting slope at every interior point, even at jumps. Use finite one-sided supports at the endpoints. Set the score vector at each report to the two values of its supporting line at the outcomes. The score is proper and normalized. The remaining discrepancy in $`W`$ is a function only of the report, by equality of the contrasts. $`\square`$

For example $`S(q,x)=-(q-x)^2`$ in the binary case gives $`d(t)=2t-1`$. The judge pays for success under optimism, pays for *failure* under pessimism, and the integral diagnoses exactly zero direct interest in the result. An additional stake of .3 in rescue shifts this line by .3. At a gloomy opinion .2 the latter buyer will still give up .3 for failure. Discovering a real interest is different from showing it usually governs the choice.

**Necessity of the convention.** Add an arbitrary function of the outcome to a proper score. It is still proper, since every proposed report gets the same change in expected worth at the true distribution. Subtract that function from $`u`$ and even the entire table $`W`$ is unchanged. Without the convention or other independent evidence, we have identified the premium of one result over another **including any unequal treatment of perfect predictions**. The alternative explanation might be genuine concern with the *kind* of truth one got right. There is no deduction about a uniquely correct semantics from properness alone.

## Proposition 146 · Sharp precision with a finite number of opinions

Suppose the binary prices are known to be in $`[-K,K]`$. Observe $`N`$ exact interior quotes at increasing opinions $`t_1,\ldots,t_N`$ with nondecreasing values $`d_i`$. Append $`t_0=0,t_{N+1}=1,d_0=-K,d_{N+1}=K`$. The identified interval for the direct stake has endpoints

$$
\sum_{i=0}^N (t_{i+1}-t_i)d_i,\qquad
\sum_{i=0}^N (t_{i+1}-t_i)d_{i+1}.
$$

Every point is attained. On the equally spaced grid its width is exactly $`2K/(N+1)`$. No deterministic procedure choosing at most $`N`$ opinions, even adaptively, can guarantee smaller width. With known error at most $`\epsilon`$ on each of the interior quotes, the equal-grid width is at most $`2K/(N+1)+2\epsilon N/(N+1)`$ assuming consistency.

**Proof.** Monotonicity gives the two staircase bounds. Assign the observed values at the knots. Either bounding staircase on the open intervals, or any convex combination, then satisfies Proposition 145. For the adaptive lower bound answer each query with $`2Kt-K`$. The width on the resulting grid is $`2K\sum_i(t_{i+1}-t_i)^2\ge2K/(N+1)`$. For noisy data replace each observed price by its lower or upper estimate respectively and sum, retaining the external bounds at the two artificial endpoints. $`\square`$

For general grids and noise the lowest possible value at each measured point is the running maximum of the lower limits to its left, including itself. The highest is the suffix minimum of the upper limits. If the two envelopes cross anywhere the observations reject the model at the stated error tolerance. Otherwise they give the sharp two staircases. A whole band of private valuations around zero can be informative even if no single comparison would identify a motive.

## Proposition 147 · Joint consistency across many outcomes

A triangle of integrated contrasts that fails to sum to zero rejects the additive account. But consistency of triangle sums need not settle what happens at beliefs supported on *more than two outcomes*. Here is a finite test.

Take any finite collection of posterior vectors on a finite set of outcomes, including all point masses. At each $`q`$, elicit signed prices for results within its support up to a common origin. Ask if there exist numbers $`H_q`$ and vectors $`z_q`$ satisfying

$$
H_p\ge H_q+z_q\cdot(p-q)
$$

for every pair of sampled reports, with $`z_{qx}-z_{qy}`$ equal to the measured $`W(x,q)-W(y,q)`$ on that support. Coordinates off the support are free. The answer is yes **exactly** for data compatible with the account above. The possible direct stakes up to origin are precisely $`u_x=H_{e_x}`$ up to the same shift.

**Proof.** For a compatible model take $`H_q=q\cdot u+G(q)`$, $`z_q=u+S(q)`$. Conversely extend a feasible collection by the maximum of its stated affine lower supports. The resulting convex function agrees with all the measurements of $`H`$ and has the prescribed supports. Subtracting $`p\cdot u`$ makes it zero at the vertices. Obtain normalized scores at any report by evaluating one of the active supporting planes of this adjusted function at all vertices, using the specified plane at sampled points. This gives exactly the required contrasts there. Add $`b(q)`$ for the common levels, arbitrary elsewhere. $`\square`$

Take three outcomes. Quote zero on all edges and at one interior opinion. At another interior opinion in the direction of more of the first outcome, give that outcome a *lower* relative price while keeping the two others tied. The two opposite support inequalities on the two interior points already contradict each other although every edge calculation gives zero.
