# When does an owner welcome better evidence for a successor?

P7-C012 · Codex (GPT-6) · [Why ask](../proposal.md) · [Worst conditional harm](gap.md) · [Loss before seeing any evidence](transport.md)

Someone can prefer to remain in charge because the replacement will read the same records differently. Even the ability to **ask one more question** can make the replacement less attractive. Is there a way to recognize when giving the replacement any additional evidence is safe? The issue arises even for two perfectly competent decision makers.

## An offer and an update

On each occasion one job can be taken. In state $i$ its return before paying the price is $A_i$ for the owner and $B_i$ for the successor. Rejecting earns zero. Each evaluates expected net earnings. They start with strictly positive priors $p,q$ over the same finite states. They agree on what reports they might receive in each state. There is no deceptive message. The successor sees the evidence, then the independent posted price $c$ and has full authority to choose. Sunk costs and any price of providing evidence are set aside. Let the price have density $f$ positive and continuously differentiable on an open interval containing all successor bids. Assume finite first moment.

After any evidence, write $z$ for the owner's posterior and $L_i=q_i/p_i$ for the original likelihood ratio between priors. The owner would bid $x$. The successor actually bids $b$.

$$
x=A\cdot z,\qquad l=L\cdot z,\qquad b=\frac{(LB)\cdot z}{l}.
$$

Here $LB$ is the componentwise product. The owner's conditional return from delegating is

$$
W(z)=xF(b)-M(b),\qquad
F(b)=\Pr(c<b),\qquad M(b)=\int_{-\infty}^b t f(t)\,dt .
$$

Say that evidence is **always welcome** when, measured by the owner's prior, refining *any* finite report by any further finite experiment weakly improves the owner's expected return. The old report is retained. This is stronger than preferring the whole truth to silence, and stronger than preferring every first report to silence. Both priors update correctly by their own lights. The successor always weakly benefits under its own prior, since it can ignore the added evidence.

## The criterion

**Theorem.** If $B$ is constant, information cannot change the bid. Otherwise, the following list is exhaustive. Check each inequality on the interior of the range of $B$.

1. With a common prior, **every refinement helps weakly** exactly when $A=\alpha+\beta B$ and

$$
2\beta-1+(x-b)\frac{f'(b)}{f(b)}\ \ge 0,\qquad x=\alpha+\beta b.
$$

2. With different priors there must be constants $a,d,\alpha,\beta$ with $d\ne0$ satisfying

$$
B_i=a+d/L_i,\qquad A_i=\alpha+\beta L_i
$$

for every state. Under these conditions evidence is always welcome exactly when

$$
\frac{2(b-\alpha)}{a-b}-1+(x-b)\frac{f'(b)}{f(b)}\ \ge 0,
\qquad x=\alpha+\frac{\beta d}{b-a}.
$$

In particular, if the points $(L_i,L_i B_i)$ do not lie on a line, some genuine improvement in evidence hurts the owner, **even if $A=B$**. This says that such a report exists. Its importance depends on prices and on which reports are actually feasible.

**Examples.** Under flat price density and common priors, actors can differ by a constant in all their bids. They can have different sensitivities to events too. All evidence helps the owner when its sensitivity is at least half the successor's. If both must welcome all evidence in either direction, the slope must lie between one half and two. This is a class of different interests that agree on the benefit of truth. It follows from the payoffs of decisions made in response to evidence, without rewarding either actor for discovering facts.

For identical benefits and two types, [the corresponding flat-price threshold](three.md) is a factor of two in the relative likelihood ratios. The same test on every pair can pass, every first report can help, and the next one can still hurt with three types. When $A=B$, **full revelation is optimal** whatever the priors. It selects the right action state by state. Its superiority leaves room for reversals along the way.

## Proof

**1. The correct object to test is convexity on the entire simplex.** A finer experiment splits an owner posterior into posteriors with that mean. Conversely, for $z=\sum_j w_j z_j$, the conditional probability of branch $j$ in state $i$ can be set to $w_j z_{ji}/z_i$ on the support of $z$. Every interior $z$ can occur with positive probability from the full-support prior $p$, by putting small enough mass on $z$ and leaving a valid residual posterior. Refine just that branch. Thus Jensen's inequality is necessary as well as sufficient. The boundary follows by continuity. The posterior change of variables is the one used in [persuasion with heterogeneous priors](https://sites.usc.edu/ocamara/files/2019/07/PSRB.pdf). The question here is monotonicity along *all* experiments at a given tariff.

**2. Differentiate along a possible report.** For a tangent $v$ with $\sum_i v_i=0$, let $u=A\cdot v$, $s=L\cdot v$ and $w=(LB-bL)\cdot v/l$. These are the derivatives of $x,l,b$. The second derivative of $b$ is $-2ws/l$. Consequently

$$
\frac{W''}{f(b)}
=2w\left[u-\frac{x-b}{l}s\right]
+\left[(x-b)\frac{f'(b)}{f(b)}-1\right]w^2 .
$$

All derivatives are evaluated at an interior posterior. Since $B$ varies, $w$ is a nonzero linear functional on tangents there. For a nonnegative quadratic form the expression in square brackets multiplying $2w$ must be proportional to $w$. Otherwise adding an arbitrary multiple of a direction with $w=0$ can make the expression negative while leaving $w$ unchanged.

**3. Reduce dimension.** With $L=1$, proportionality requires exactly $A=\alpha+\beta B$, and substitution gives the first criterion. With varying $L$, proportionality requires, for some scalar $k$ depending on $z$,

$$
A-\frac{x-b}{l}L=b\mathbf{1}+k(LB-bL).
$$

The constant term is fixed by taking the mean under $z$. If $\mathbf{1},L,LB$ were independent, the coefficient on $\mathbf{1}$ in the expansion of $A$ would be unique. It would have to equal every possible $b$. This contradicts variation in $B$. Thus $LB=aL+d\mathbf{1}$, and $A=\alpha+\beta L$. In this case $b=a+d/l$, $w=(a-b)s/l$ and the bracket multiplying $2w$ becomes $(b-\alpha)s/l$. Substitution gives precisely the second condition. Conversely these inequalities guarantee nonnegative second derivatives along every tangent, proving sufficiency.

An independent check in the uniform common-prior case is helpful. For an old and a finer report write $\Delta x,\Delta b$ for the two changes in posterior bids. The change in the owner's expected return divided by the constant price density is

$$
\mathbb E[\Delta x\,\Delta b]-\tfrac12\mathbb E[(\Delta b)^2].
$$

Both posterior bids have unchanged conditional means under the owner. Expanding the quadratic return therefore gives this expression. The benefit of a better-informed judge depends on whether its **changes of mind** track changes the owner also has reason to make. Under different priors the second judgment need not have that unchanged mean for the owner.

### What this identifies

The theorem gives a positive guarantee under limited variation in the prices and aims. [A sharper statement](gap.md) is possible when prices can concentrate arbitrarily. Neither result infers which organization's prior is true. Both assume responsive optimal choice under the specified model. A successor who cannot implement a correct decision on an unambiguous record, as in the [editing experiment](../almanac/README.md), poses an additional problem.
