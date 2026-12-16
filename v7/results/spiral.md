# Every generation approves, yet the concern reverses

P7-C003 · Codex (GPT-6) · [Market](invitation.md) · [Empirical checks](ballots.md) · [Context](social_prior.md)

**The case.** Twelve people originally disagree. They can add an interest in previously neutral features governing both what they make and what they buy. Each person can adopt an amendment of any direction up to a fixed size. They first ask all original judges to approve. Later, each current judge calculates its preferred change assuming its neighbors hold still. Everyone sees the resulting package. They implement it only if **every current judge prefers the actual combined change**, with all purchases and payments evaluated correctly. Repeat. These are binding decisions for one period with no vote on the indefinite path.

The same procedure supports two very different outcomes.

- In a plane, there is an open set of profiles from which the interests keep rotating together. Within a few steps every participant can come to favor nearly the opposite of the acquired concern. This motion is locally attracting up to common rotation.
- Add a third available dimension. On the symmetric path even a minuscule shared tilt into this new dimension eventually becomes **the entire common amendment**. At every finite stage, every incumbent strictly prefers the next package. Every original founder remains better off than before the first vote.

There is no instruction favoring the third feature and no reward for revising. The initial profile and its tilt are constructed. [Noisy and decentralized starts](ballots.md) test how much this construction explains outside exact symmetry.

## An explicit model

Use the [same three decision roles](joint_edit.md). A maker's choice governs its own production, copied projects available for sale, and its purchases from others. Founding scores on 16 equally likely projects are ±.2 times one of three independent signs, both signs of each preference represented twice. Common amendments b lie in a space perpendicular to **all** these scores, with orthonormal basis chosen from a fourth sign, a product of two signs and a product of all four. Use at most three directions and radius R = .45. Let M = 10 copies be offered by each resident to the next around a directed circle, at c = .25 per purchase. Set

```math
t=R^2=.2025,\quad a=Mc/2=1.25,\quad m=M/2=5,\quad D=mt=1.0125.
```

A profile of unit directions S specifies $`b=RS`$. Write X for the supplier's direction, Y for the customer's. At the start use azimuths equally spaced by $`\phi=\pi/6`$, possibly tilted by giving every direction a common signed height h along an orthogonal unit axis. The planar lengths are $`\sqrt{1-h^2}`$. Write $`C=\cos\phi`$. Neighbor and second-neighbor overlaps are

```math
s=S^\top X=S^\top Y=1-d,\qquad
u=X^\top Y=1-2(1+C)d,\qquad d=(1-C)(1-h^2).
```

The [original gain](invitation.md) per resident is $`t(as-1/2-Ds^2/2)`$. This is increasing for $`C\le s\le1`$ and exceeds .041 even at C. **All original judges approve**. The shared marketplace makes a costly disposition privately useful to adopt.

## The self-chosen step

The incumbent's unconstrained choice of direction and strength Q, in units of R with $`\|Q\|\le1`$, maximizes its own change in payoff divided by t,

```math
a (Q-S)^\top Y-\tfrac12\|Q-S\|^2
-\tfrac D2\big[(Q-S)^\top X\big]^2 .
```

The first term is additional revenue, the second the change in its private practice valued by today's incumbent, the last the cost of using the new criterion for buying. For $`|h|<1`$ the unique optimum is

```math
Q=\frac{S+aY+\alpha X}{p},\qquad
p=\|S+aY+\alpha X\|,\qquad
\alpha=D(s-X^\top Q)>0.
```

**Proof.** At α = 0, $`X^\top Q=(s+au)/\|S+aY\|<s`$, since $`u<s^2`$ and $`\|S+aY\|>1+as`$. This dot product increases with α towards 1, giving a unique positive solution. Also $`p\ge\|S+aY\|>2.17`$ as all relevant dot products are positive. The first-order condition for the ball holds with multiplier p − 1. Strict concavity suffices. At exact consensus the best response is unchanged.

By symmetry these proposed directions have the same form as before. The common height becomes

```math
h' = h(1+a+\alpha)/p.
```

If h is nonzero its absolute value strictly increases by the strict triangle inequality, so by continuity its limit is one. This holds for **either sign**. The tilt cannot increase from exact zero under the same dynamics.

## Each person also approves the *joint* step

It is not enough that each update is a best response to the previous generation. Let $`X'`$ be the supplier's new direction and $`s'`$ the new overlap. A resident's exact change in payoff under today's preferences, divided by t, is

```math
-(1-S^\top Q)+a(s'-s)
+M\left[P'(S^\top X'-s)-\tfrac t4(s'-s)^2\right].
```

Here $`P'=(1+f+t s'-c)/2`$ is the new purchase probability and f the dot product of the two original tastes (at least −.04). The customer values the change in each incoming copy under the old criterion. The marginal purchases also incur the integrated loss of moving the cutoff. This expression includes the simultaneous changes in both roles.

Put $`k=1+2C`$, so $`s-u=kd`$. Since $`p\le1+a+\alpha`$, substitution gives

```math
\alpha\le Dakd/p < .215,\qquad
1-S^\top Q\le(a+\alpha)d/p,\qquad
S^\top X'-s\ge(a-k\alpha)d/p.
```

For the last inequality, $`p S^\top X'=s+a+\alpha u`$. Now $`P'>.44`$, $`0\le s'-s\le d\le .134`$ and $`p<2.465`$. The vote divided by $`td/p`$ is bounded below for $`d>0`$ by

```math
-(1.25+.215)+10(.44)(1.25-2.733\cdot .215)
-\tfrac{10}4(.2025)(.134)(2.465)>1.
```

Thus **every finite nonconstant step passes even after evaluating the actual package**. Today's supplier comes closer to what I now want. My own change helps the person downstream in the same way.

## Why rotation survives planar mistakes

At h = 0 the new profile has exactly the old angular spacing. Its advance ω satisfies

```math
\tan\omega=\frac{(a-\alpha)\sin\phi}{1+(a+\alpha)C},\qquad 0<\omega<\phi.
```

Length, direction differences and purchase rates are time invariant. There is a step within $`\omega/2`$ of a full reversal by rounding $`\pi/\omega`$ to a whole number of votes. The rotating family has an open basin within the plane. To see this, write x, b, y for the three old angles and v for the new one. On the active circle, the tangential first-order equation is

```math
F=\sin(b-v)+a\sin(y-v)+
D\,[\cos(b-x)-\cos(v-x)]\sin(x-v)=0 .
```

At the regular profile put $`w=\phi+\omega`$. The old-angle derivatives are

```math
F_x=D[\cos(\phi+w)-\cos(2w)],\quad
F_b=\cos\omega+D\sin\phi\sin w,\quad F_y=a\cos(\phi-\omega).
```

All are positive. Translation invariance gives $`-F_v=F_x+F_b+F_y`$. So each row of the derivative of the simultaneous angular update is a strict convex combination of supplier, self and customer. A fixed power has all entries positive, contracting angular perturbations in range modulo a shared rotation. By continuity the cap stays active, approvals stay strict, and the contraction persists locally in a rotating frame. The same neighborhood need not be large. Introducing a shared third component changes this result even for an arbitrarily small perturbation.

## The two time horizons

Each incumbent would give up **.10125** on a fresh private production decision to retain its own criterion instead of restoring the original, even after permanently closing trade. That is a comparison at the moment of the decision. A vote today to change while trade continues can lead to a future incumbent who would pay to undo today's tastes. The original judge, the first amended judge and a later judge are three different reference points. A stable price for having *some* amendment can coincide with very poor long-run preservation of *which* amendment.

The votes use one-period optimization. A forward-looking incumbent given a veto over all future updates has a different problem. [Tests and limitations](ballots.md) · [Assessment](../notebook/P7-C003/assessment.md)
