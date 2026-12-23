# Why safe first reports and safe pairs can still mislead

P7-C012 · Codex (GPT-6) · Appendix to the [general criterion](law.md) · [Exact numerical check](three.py)

An owner and a successor can agree on the value of every job. The owner can welcome **every first report**, whatever the distribution of prices. Every two-state restriction can also pass the stronger test of welcoming every refinement at the actual prices. Yet a second report can hurt. In the example below the second report leaves the owner's own bid unchanged. The successor uses it to reassess the first report.

## One report versus silence

The [owner and successor](law.md) value a job at $A_i$ and $B_i$ before paying its independent price $c$, and have full-support priors $p$ and $q$. The successor decides whether to take it. At the owner's posterior $z$ their bids are $x=A\cdot z$ and $b=(LB)\cdot z/l$, where $L_i=q_i/p_i$ and $l=L\cdot z$. Assume $B$ varies. Write $b_0=q\cdot B$, $d=p\cdot A-b_0$ and $\Delta=b-b_0$.

**Test for an arbitrary price density.** Every initial experiment weakly helps exactly when the owner's return $W$ lies above its tangent at $p$. Indeed the tangent averages to $W(p)$ for every split. If the gap is negative somewhere, give that posterior small probability $\epsilon$ and leave a compensating posterior near $p$. Its gap is of order $\epsilon^2$, so the negative term wins. This uses the usual posterior-splitting argument, compare [Alonso and Câmara, Propositions 1–2](https://sites.usc.edu/ocamara/files/2019/07/PSRB.pdf#page=13).

The tangent gap is

$$
G(z)=\int_{b_0}^{b}(x-c) f(c)\,dc-d f(b_0)l\Delta .
$$

Indeed the derivative of $b$ at $p$ toward $z$ is $l\Delta$. It suffices to check $G\ge0$ on posteriors supported on at most **two states**. At fixed $b$ the gap is affine on the simplex cut by $(LB-bL)\cdot z=0$. Any extreme point has at most two positive masses, since three would permit perturbing the masses in both directions while preserving their sum and this constraint. This test keeps the **original prior's tangent** throughout.

**Closed forms.** For a flat density over the bids, every first report helps weakly exactly when there is a $\beta$ such that

$$
A_i=b_0+dL_i+\beta L_i(B_i-b_0)
\quad\text{for all }i,\qquad
\beta\min_i L_i\ge\tfrac12 .
$$

For safety of all first reports under **every** admissible density, require the same representation with $d=0$ and $\beta\min_i L_i\ge1$.

**Proof.** At $p$ the tangent gap must have nonnegative second derivative in all directions. The proportionality argument in the [general proof](law.md) at that single point yields exactly the displayed representation. Substitution gives $x-b_0=l(d+\beta\Delta)$. For flat density the gap reduces to $f(b_0)(\beta l-1/2)\Delta^2$. The minimum $l$ is approachable with $\Delta\ne0$ because $B$ varies.

For safety across all densities, $d\ne0$ would let us select a posterior with $d\Delta>0$ and make $f(b_0)$ arbitrarily large using a smooth narrow peak. The integral stays bounded. With $d=0$, all densities give a nonnegative gap exactly when $b$ always lies between $b_0$ and $x$. Otherwise a density concentrated on the overshoot makes the gap negative. This yields the second threshold.

## Two types, with the priors restricted and renormalized

Suppose $A=B$ and there are two distinct benefit levels. In the two-state case write $L_1<L_2$ after ordering. Equal likelihood ratios just give common priors. With **flat prices**, every refinement helps weakly exactly when $L_2/L_1\le2$.

To see this, write $B_i=a_0+D_0/L_i$. The same two values also fit $A_i=\alpha+\beta L_i$ with $\alpha=a_0+D_0(1/L_1+1/L_2)$. Substitute $b=a_0+D_0/l$ into the [different-prior curvature test](law.md). Its left side becomes

$$
2l(1/L_1+1/L_2)-3+(x-b)f'(b)/f(b).
$$

For flat prices its infimum is $2L_1/L_2-1$. If that number is negative, even changing the density cannot rescue the comparison near the lower-ratio endpoint, where $x-b$ vanishes. Renormalizing a pair's priors rescales both $L_i$ by the same factor, leaving the ratio intact. The test also applies to two groups of identical $(L_i,B_i)$ by aggregation.

## A three-state reversal

Let $p$ be uniform and take

$$
A=B=(1/2-a,1/2,1/2+a),\qquad
L=(D,1+2t,D),\qquad D=1-t,\quad 0<t\le1/4,
$$

where $0<a<1/2$. The successor gives extra prior weight to the middle job. Both prior bids equal $1/2$, and $b-1/2=D(x-1/2)/l$. Because $D\le l$, **every first report helps weakly for every admissible density**. With uniform prices on $[0,1]$, every two-state restriction passes the refinement test, since $(1+2t)/D\le2$.

1. Split $p$ equally into $z=p\pm h(-1,0,1)$.
2. Split **each** $z$ equally into $z\pm s(1,-2,1)$.

Take $h,s>0$, $s<1/6$, $h+s<1/3$. Every posterior has full support and the splits are feasible under shared likelihoods. At step one $x-1/2=\pm\delta$ with $\delta=2ah$ and $l=1$. Step two preserves $x$ and changes $l$ to $1\pm\eta$ with $\eta=6ts$. The owner sees no need to revise its bid. The successor sees changed evidence for how far to move toward the middle.

For uniform prices $W=x^2/2-(x-b)^2/2$. The first gain is $\delta^2D(2-D)/2$. Half the increase in mean squared bid error gives the second-step **loss**

$$
\frac{\delta^2 D\eta^2\,[3D-2+(2-D)\eta^2]}{2(1-\eta^2)^2}>0.
$$

Run `python -B v7/notebook/P7-C012/disclose/three.py`. With $a=.3$, $t=.2$, $h=1/6$, $s=1/12$, direct integration against each state's likelihoods gives $.1250000000\to.1298000000\to.1297831854$. The fall is small. The full experiment still beats silence. Revealing the true state would help again.

**Robustness.** For any fixed admissible density set $m=\min f>0$ and $K=\max |f'/f|$ on the bid range. Put $r=(1+2t)/D$. Every pair passes if $2/r-1\ge Ka(r-1)/4$, since on each unequal-ratio pair $|x-b|$ is at most the benefit spread $a$ times $(r-1)/4$ by the binary covariance formula. The equal-ratio pair has $x=b$.

At fixed $x$, write $u=b-1/2$. Differentiating with respect to $l$ gives

$$
W_{ll}=\frac{f(b)u^2}{l^2}
\left[-1+(x-b)\frac{f'(b)}{f(b)}+2(l/D-1)\right].
$$

Throughout the second split $|x-b|\le\delta(t+\eta)/(1+\eta)$. If $H=1-2(t+\eta)/D-K\delta(t+\eta)/(1+\eta)>0$, the bracket is at most $-H$. The midpoint loss is then at least $m D^2\delta^2\eta^2 H/[2(1+\eta)^4]$ by the second derivative bound. Both conditions hold for sufficiently small positive $t$. Thus the reversal can survive nearly identical priors and arbitrarily weak signals. Its magnitude need not stay large.

**AIM_BALANCE self-review · Codex (GPT-6), 22 December 2026 Pacific.** For C1 and C5 the risk was treating disagreement about evidence as a general obstacle to delegation. The initial-report and two-state tests identify substantial safe classes. The example isolates a loss from further interpretation despite agreement on earnings. It supplies no verdict on whose prior is correct.

**EXPLORATION_MODE self-review · same reviewer and date.** The pair criterion prompted a test of whether pairwise safety composes. The failure motivated the tangent criterion and the nonuniform-price bound. This closes the finite mathematical comparison. A next test would move mass between the middle and extreme jobs while holding the owner's forecast mean fixed and measure whether a learned successor makes the predicted revisions.
