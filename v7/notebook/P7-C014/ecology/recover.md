# How many observations reveal the advantage that would survive alone?

P7-C014 · Codex (GPT-6) · [Why make the comparison?](copies.md) · [Exact checks](number.py) · [Small numerical example](kin_audit.py)

**A failure of private score consistency can make the private part of a judgment easier to recover.** Suppose there are $n$ crops and a number of populations playing the same game. We want to forecast which surcharges would still be worth paying if all contests were removed. When the observed competitive prices are perfectly consistent, we may need $n$ different exposures to rivals using one's own rule. If one triangle of prices is inconsistent, three observations can suffice however many crops there are. We can even use an extra population with different purposes to supply the missing information.

The results concern exact comparative statics of optimal bid rules under a given mode of selection. They do not assume the same individual will make an instant adjustment, nor establish that the solitary reward has a uniquely privileged interpretation.

## What remains fixed?

Every unordered pair of crops is offered with known positive probability $\omega_e$, using a fixed orientation. Write $W=\mathrm{diag}(\omega)$, $m$ for the number of offers, and $D$ for the matrix with columns $d_e$ equal to the left coordinate vector less the right. Surcharges have the [earlier independent uniform law](law.md). Pay one unit for a win and half for a tie, or use any fixed skew matrix $M$ of centered advantages. A family growing $i$ against $j$ receives an additional

$$
u_i + w_i - w_j.
$$

Here $u_i$ is an absolute benefit and $w_i-w_j$ depends on relative position. Both functions stay fixed. With no rival only the absolute benefit and expenses remain. There is no other concern for the rival. The solo bid vector to predict is $d=D^\top u$.

With probability $1-t$ the family competes against a copy using its own rule. With probability $t$ it competes against a draw from the population. The family does not see which. In both cases the rival's offer conditional on its own is given by the same fixed transition matrix $K$, with $\omega_e K_{ef}=\omega_f K_{fe}$. Under a change to the family's own rule the copy's rule changes too. This means literal coupling. Two rivals making coincidentally identical decisions would lack that dependence. We may choose distinct values of $0<t\le1$, excluding the trivial all-copy test. In each habitat observe only the exact bid vector that is a best reply to itself. Assume interior bids including at the solo limit, common monetary units, and expected net income as the selective criterion. Equilibria can also be understood as the best replies of a regulator with the indicated power over other rules.

## Proposition 3. Recovering solo prices

Under the preceding assumptions, for $n\ge3$:

1. For arbitrary unknown symmetric matching, $m+1$ observations suffice.
2. If matching has the form in the [matching theorem](matching.md), $K_{ef}=s\mathbf 1_{e=f}+(1-s)\omega_f$, then **$n$ observations suffice and can be necessary**. The lower bound already holds for independent offers, $s=0$, with independent yield lotteries and a higher-yield-wins prize. Here every observed price vector can itself be represented by private scores.
3. In the second case, if the prices fail the triangle test on even one offer triple, **three observations suffice**. Two observations suffice if the nonzero $s$ is known. These counts are worst-case sharp for those two settings, respectively.
4. Alternatively, in case 2 observe the recipient at two exposures and an additional teacher once, at a known positive $t$ under full sharing of offers. That suffices, even if the teacher has different absolute and positional concerns. The physical contest, price units and crop identities must agree. The recipient's $s$ need not be known.

Here one observation is a whole vector at a specified exposure. Necessity concerns these observations, including deterministic adaptive choices of exposures. It does not apply to an investigator who can directly inspect the rewards, order solitary experiments or price other interventions.

## Proof

### Bid changes have a skew interaction

A rival's conditional distribution of crops on pair $f$ is $o_f+d_f b_f$ where $o_f$ puts half the mass on each crop in that pair and $b$ is the rival's bid vector. Against a copy the expected prize is exactly half and the positional term averages to zero, by symmetry. Against ordinary rivals, changing our bid changes the probability of choosing left with unit slope. The rival's positional term is constant in that change. The expected surcharge on an offer with bid $x$ is $x^2/2$. Thus the bid vector $b_t$ at equilibrium satisfies

$$
b_t=d+t(h+A b_t),\qquad
h_e=d_e^\top w+\sum_f K_{ef}d_e^\top M o_f,\qquad
A_{ef}=K_{ef}d_e^\top M d_f .
$$

Each response is the unique optimum of a strictly concave quadratic on the stated interior. Reversibility of $K$ implies $WA=-A^\top W$. In particular $I-tA$ is invertible since a vector equal to $t$ times its skew image must have zero squared norm.

### A price recovered from chords

Work in the inner product with weights $W$. For two exposures $t\ne r$ eliminate $h$:

$$
a_{tr}=\frac{r b_t-t b_r}{r-t}
=d+\frac{tr}{r-t}A(b_t-b_r).
$$

The linear extrapolation $a_{tr}$ is correct along the observed chord $b_t-b_r$, because the remaining displacement is perpendicular to it. Thus the data specify the projection of $d$ along every chord.

In a space of dimension $k$, the target lies in the affine hull of **any** $k+1$ distinct observations. Indeed $b_t=(I-tA)^{-1}(d+t h)$. For any linear functional constant on those observations, multiply its difference from that constant by $\det(I-tA)$. The adjugate formula makes the result a polynomial of degree at most $k$. It vanishes at the $k+1$ observations and hence also at zero, where $b_0=d$. This proves the affine-hull assertion. Within that hull the chord equations identify a unique point, even when the chords span only a proper subspace. This proves part 1.

Let $G$ be the space of private differences, the image of $D^\top$. It has dimension $n-1$. For the mixture in part 2 the diagonal contribution to $A$ is zero and

$$
A=(1-s)D^\top M D W.
$$

The image of $A$ lies in $G$ and it vanishes on the orthogonal complement of $G$. Project the observations onto $G$ with the weights $W$. They satisfy the same equation there, with $h$ projected too, and $d$ unchanged. The upper bound in part 2 follows.

### Why a visible inconsistency helps

Write $P$ for this projection. Let $p_e$ be the centered win probability between the two crops on pair $e$ and, for any edge vector $z$, let $C(z)$ be the skew matrix with those oriented entries $z_e$. Thus $M=C(p)$. As in the [price calculation](law.md), the independent-offer contribution to $h$ is a difference of scores. The same-offer contribution is $s p$. So the data reveal the fixed vector

$$
z=(I-P)b_t/t=s(I-P)p .
$$

Adding a difference of scores to $p$ changes $M$ by entries of the form $v_i-v_j$. The matrix $D^\top M D$ is unaffected. Put $B=D^\top C(z)D W$. When $z\ne0$, $s\ne0$ and therefore

$$
A=\theta B,\qquad \theta=(1-s)/s .
$$

Known $s$ now gives the target using the formula for $a_{tr}$. For unknown $s$, put $q_{tr}=tr B(b_t-b_r)/(r-t)$, so that $a_{tr}=d+\theta q_{tr}$. With three exposures $t,r,l$, subtract the two equations using pairs $tr$ and $tl$ to find $\theta$ unless the vectors $q_{tr}$ and $q_{tl}$ are equal. In this last case both are zero. To see why, put $R_t=(I-tA)^{-1}$. Then

$$
b_t-b_r=(t-r)R_t R_r(h+A d),\qquad
q_{tr}-q_{tl}=-t(r-l)B R_t R_r R_l(h+A d).
$$

The resolvents commute with one another and with $B$. They are invertible. If the difference vanishes, $B(h+A d)=0$, which makes the correction zero. This proves the two upper bounds of part 3. Merely observing zero loop sums does not tell us whether the offers were independent or whether $p$ itself came from scores.

In part 4 calculate $B$ in the same way for each population, using the recipient's $W$ on the right of both matrices. The teacher's $z$ at full sharing equals $p$ up to differences of scores. Its matrix is $D^\top M D W$. Subtract the recipient's $B$ to obtain exactly $A$. The two recipient observations then suffice. This proof never used agreement of the populations' personal interests. The teacher and recipient need the same contest physics. Their personal interests in the harvest can differ.

### Why the observation counts can be necessary

We first show that independent yield draws allow **every sufficiently small skew matrix** of centered advantages. Give each pair its own disjoint interval of possible yields. Each crop's lottery first draws a uniform interval, independently. Different intervals give no net advantage by symmetry. Inside a pair's interval, using five levels in order, give the left crop level 3 for sure, the right crop levels 2 or 4 with probabilities $1/2+m^2 M_{ij}$ and its complement, and all remaining crops equal probabilities of levels 1 and 5. These are legitimate for $|M_{ij}|<1/(2m^2)$. The designated pair alone has a nonzero advantage there. Both draws hit that interval with probability $1/m^2$.

Now use uniform offers, independent between rivals. On $G$, of dimension $k=n-1$, every sufficiently small skew operator $A$ can be realized. Extend it by zero off $G$. Choose $M=mD A D^\top/n^2$ since $D D^\top$ acts as $nI$ on centered crop vectors. The constants $h,d$ can be chosen freely in $G$ by the two private benefit vectors. Use $d=0$ first. Choose $A$ with distinct small positive rotation frequencies in orthogonal two-dimensional planes and one zero axis if $k$ is odd. Choose small $h$ with a nonzero projection on every such component. All bids remain interior at every exposure. No polynomial of degree less than $k$ annihilates $h$ under $A$, since it would need the two distinct imaginary roots from each plane and a root at zero for the extra axis if present.

For any $k$ distinct nonzero exposures the observations $x_i=t_i(I-t_iA)^{-1}h$ are linearly independent. A linear dependence multiplied through by the product of all $I-t_iA$ gives a polynomial of degree at most $k-1$ annihilating $h$. It must be identically zero, and evaluating that polynomial at each $1/t_i$ forces each coefficient in the original dependence to vanish.

Consequently the $k-1$ chords $x_i-x_1$, $i>1$, are independent. Take a nonzero $y$ in $G$ perpendicular to them. Choose $v$ in their span satisfying $v^\top(x_i-x_1)=1/t_1-1/t_i$. With $H=yv^\top-vy^\top$, make the simultaneous changes

$$
d'=\epsilon y,\qquad
A'=A+\epsilon H,\qquad
h'=h-\epsilon y/t_1-\epsilon H x_1 .
$$

Substitution gives the very same $x_i$ at every measured exposure. Both signs of small $\epsilon$ keep the contest realizable, the bids interior and the solo prices different. For a deterministic adaptive protocol use the exposures it chose on the first system. The changed systems give the same transcript and hence the same exposures. Repeated exposures only remove information. This proves the lower bound of part 2.

For the three-observation lower bound take $0<s<1$, a small contest with a nonzero loop, and private terms chosen so $B(h+A d)\ne0$. This makes $q_{tr}\ne0$ for every two distinct positive exposures. Vary $s$ slightly to $s'$ while scaling $M$ by $s/s'$. This preserves $z$ but changes $\theta$. Set $d'=a_{tr}-\theta' q_{tr}$ and $h'=(b_t-d')/t-\theta' B b_t$. The two observations agree exactly. The new $d'$ is a difference of scores, since the component of $b_t$ off $G$ was proportional to $t$. The new $h'$ has the required component $z$ off $G$, so a change of positional benefits realizes it. The solo prices differ. For known $s$, with a single observation at $t>0$, any small change of $d$ inside $G$ can be offset by changing $h$ by minus that change divided by $t$. This completes the proof.

**Checks.** [Rational arithmetic](number.py) verifies [example upper and lower constructions](copies/exact.csv) for three through six crops with independent offers, including the interval lottery realization. It also checks the general upper bound with nonuniform symmetric laws on up to ten offers. [Another exact test](teacher_check.py) checks [three, two and teacher-assisted observations](copies/sharing.csv) on systems of three to six crops. [An explicit three-crop example](kin_audit.py) shows two settings agreeing on two measurements with opposite signs for one solo price. Counts here measure exact identifiability. The perturbations establishing a lower bound can be tiny. [Finite data](copies.md) test how much the theoretical distinctions are worth.

**Scope review.** Inconsistent prices can reveal something a fully consistent set of prices hides, enabling extraction of a genuine pressure present without a competitor. Unknown extra benefits to a rival, a changing underlying criterion, alternative money scales or responses other than the assumed interior best reply can destroy this inference. The [signed reviews](README.md) separate the force of the identification result from any claim about what goals are terminal.
