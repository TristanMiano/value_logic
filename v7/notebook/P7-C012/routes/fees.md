# When does more authority make evidence more valuable?

P7-C012 · Codex (GPT-6) · [The keeper's decision](choice.md)

The uniform price model suggests that the broader the working experience, the more the keeper has to gain from learning when a rule will be useful again, provided it can tune how much of the rule to keep. **The crucial condition is an ordering of the marginal reasons for retaining it.** A cap on tuning can otherwise make information valuable by preventing a single decision from looking best in quite different situations.

## A criterion in terms of the price of work

The keeper must fix one working premium $x$ before learning whether the lamp is essential. A forecast precedes this decision, yielding a posterior probability $q$ of need. When eventually acting, it bids $a+x$ if the lamp is needed and $x$ otherwise. If needed, lighting earns $a+b$, with $a\ge0,b>0$. If unnecessary it earns no extra pay. The fee has a continuous, strictly positive density $f$ on $[0,a+b]$, independent of the forecast and need. Tuning allows $0\le x\le d\le b$.

Raising the premium past $t$ takes new orders. On needed work the marginal benefit is $(b-t)f(a+t)$. On redundant work the marginal cost is $t f(t)$. Define

$$
w(t)=(b-t)f(a+t)+t f(t),\qquad
r(t)=\frac{t f(t)}{w(t)}.
$$

The marginal net return is $w(t)(q-r(t))$. Thus $r(t)$ is the probability of need at which that infinitesimal change breaks even. Write

$$
U(q,x)=\int_0^x w(t)(q-r(t))\,dt,\qquad
V_d(q)=\max_{0\le x\le d} U(q,x).
$$

**Proposition.** For *every* prior and forecast about need, the value of seeing the forecast before tuning is nondecreasing in the cap $d$ **if and only if** $r$ is nondecreasing on $[0,b]$.

This is a condition on observable fees for this mechanism. The more general criterion in terms of convex differences in optimized payoffs is established in [Whitmeyer, Theorem 3.1](https://arxiv.org/pdf/2210.04418#page=9). See also [Epstein's earlier sufficient condition](https://people.bu.edu/lepstein/files-research/Epstein-Irreversibility-IER1980.pdf#page=7) and [Gilotte and de Lara, Proposition 7](https://feem-media.s3.eu-central-1.amazonaws.com/wp-content/uploads/NDL2005-028.pdf#page=10). We give the direct reduction because it also locates a pair of forecasts that can overturn the breadth prediction. [A further derivation](review/README.md) gives the sharp boundary at a fixed prior and recovers the signal law at first crossings even when the criterion fails.

**Sufficiency.** When $r$ is nondecreasing, integrate just the positive marginal gains. Then $V_{d'}-V_d$ for a cap increase is an integral of positive parts of affine functions of $q$, hence convex. Its mean over posterior beliefs is at least its value at their mean. This inequality says exactly that seeing the forecast has gained value.

**Necessity.** Suppose $r$ decreases somewhere. There is an interior $d$ at which

$$
R=\sup_{0\le x<d}
\frac{\int_x^d w(t)r(t)\,dt}{\int_x^d w(t)\,dt}>r(d).
$$

Indeed take a minimum after an earlier higher point on a closed interval witnessing the decrease. Endpoints zero and $b$ have $r=0,1$, so such a minimum is interior to $[0,b]$. The weighted average from the earlier point strictly exceeds that minimum. Also $R<1$ by continuity on $[0,d]$.

At $q<R$ an earlier choice strictly beats $d$, so increasing the cap sufficiently little gives zero gain. At $q\ge R$, $d$ itself is optimal by comparison with every earlier point. Its marginal return is strictly positive, so the right derivative of the optimized value with respect to the cap is $w(d)(q-r(d))$. The derivative thus jumps *upward* at an interior probability.

Choose two equally likely posteriors $R-\epsilon$ and $R+\epsilon$ with prior $R$, taking $0<\epsilon<\min(R,1-R,R-r(d))$. These beliefs are feasible by drawing the signal first and need conditionally. The average right derivative is half $w(d)(R+\epsilon-r(d))$, strictly less than $w(d)(R-r(d))$. A small increase in the cap lowers the forecast price. This proves the converse.

The condition holds for **every positive log-concave price density**, since $r/(1-r)$ is the product of $t/(b-t)$ and $f(t)/f(a+t)$, both nondecreasing. It need not hold even for a smooth positive density. With $f(t)$ proportional to $\exp(Ct^2)$ on the price interval, the derivative of the log odds at $b/2$ is $4/b-2Ca$. For $a>0$ sufficiently large $C$ violates the condition.

## A forecast that loses its entire value at four projects

Take $a=b=1$. Set the density on the four successive half-unit intervals of [0, 2] to $4/5,1/5,1/5,4/5$. This piecewise example needs no smooth derivatives at the break. Forecasts indicate probabilities .50 or .60 equally often. The marginal cutoff falls at the central tuning point. Optimize the two quadratic pieces separately. On the lower and upper pieces the unconstrained best premiums are respectively

$$
\frac{q}{4-3q},\qquad \frac{4q}{1+3q}.
$$

Clip to the pieces still available under $d=n/(n+1)$, then compare the integrated returns **including** the cost of traversing the first piece.

| Prior uses | Best at .50 | Best without news, .55 | Best at .60 | Value of news |
|---:|---:|---:|---:|---:|
| 1 | .200 | .234 | .273 | .0003095 |
| 2 | .200 | .667 | .667 | .0022222 |
| 3 | .200 | .750 | .750 | .0003125 |
| 4 | .200 or .800 | .800 | .800 | **0** |
| 6 | .200 or .800 | .830 | .857 | .0002156 |

At four uses keeping the entire premium is optimal with or without the signal. The signal predicts the physical need just as well throughout. In this example one price for advance information can be zero even at a decision boundary. Zero has no general interpretation as ignorance or certainty. Strict adjacent reversals persist under sufficiently close continuous approximations of these fee probabilities, since changes to all payoffs are uniformly bounded by a constant times the density's integrated absolute change. Exact zero can rely on the tie.

## Connecting the two amendment procedures

If $r$ is nondecreasing, put $W(d)=\int_0^d w(t)\,dt$ and let $m(d)$ be the corresponding weighted mean of $r$ on that interval. For posterior $P$ let $J(u)=\mathbb E[(P-u)_+]-(\mathbb E[P]-u)_+$. The same argument gives

$$
B(d)=W(d)J(m(d)),\qquad
T'(t)=w(t)J(r(t)).
$$

The value $B$ of a forecast under a whole replacement can thus be read off from a local change in the price $T$ for the tunable choice at any cap where $r(t)=m(d)$. This equality expresses a common distribution of beliefs, a common pricing rule and optimal use of both menus. In the uniform case it reduces to [the half-cap relation](choice.md). With detached reviewers or different information it need not hold.
