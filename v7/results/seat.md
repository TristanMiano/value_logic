# What does a contest for a teaching position select?

P7-C003 · Codex (GPT-6) · [Experiments](schools.md) · [Accounting](tournament.md) · [Endpoint values](cards.md)

Two schools give opposite private verdicts on the same proposal. A governing archive determines which judgment rules are copied. There is no payoff for agreeing or caring about other judges. Nonetheless, both archives can select a costly concern for someone else. Replace a competition against a distant rival by a contest against the beneficiary, and the very same calculation can favor paying to reduce the beneficiary's score.

## Who gets copied?

Each school starts with a separate archive. To fill one position, draw two judges as follows.

- With probability q the contestants are also each other's project partners. The first comes from a uniformly sampled rule. With probability r the partner is another instantiation of this rule. Otherwise the partner's rule is drawn independently from the archive.
- Otherwise two independently sampled contestants each have a separate partner chosen by the same matching procedure. Only the two contestants are eligible. One of them is copied. All positions are sampled independently from the previous archive.

The judges act independently conditional on their rules and the public context. Neither observes whether a particular partner has the same rule. Each judge sees a project with private score change x, uniform on [−1,1], and change v to its partner's score, +1 or −1 with equal chances. The two schools use opposite signs of x in otherwise corresponding jobs. Write x from the judge's own perspective below. The project is chosen ($`I=1`$) or declined ($`I=0`$). The contestant's total is its private contribution plus the incoming contribution of its partner. A rule can care directly about the partner at weight b, choosing whenever $`x+bv>0`$. Initially b = 0.

For this threshold rule at $`|b|\le1`$, averaging over jobs gives

```math
u(b)=E[xI]=(1-b^2)/4,\qquad v(b)=E[v I]=b/2.
```

These follow by integrating from the cutoff at $`-bv`$ to one. A private last opportunity after the archive closes still costs the original judge $`b^2/4`$ relative to its preferred choice. Control is worth $`b^2/4`$ over reverting to the original judge, for the new criterion. If the outcomes are guaranteed identical the extra price is zero. Negative b has the *same* preservation price as positive b.

## An exact directional comparison

Pay one seat to the first contestant with probability .5 plus one eighth of the difference in scores. For any two rules we can compare their expected chances conditional on being first. Write $`u_i,v_i`$ for their expected own and delivered contributions. Let a bar denote an archive average. A focal rule i has this excess over one half, multiplied by 8,

```math
(1-rq)(u_i-\bar u)+(r-q)(v_i-\bar v).
```

In a direct contest there is no advantage in beating an independent copy of oneself. The other direct contests contribute $`q(1-r)`$ times the difference of own and delivered advantages. In an independent contest one enjoys the full personal effect but receives one's own program's other-directed contribution only with probability r. Combine the terms. Because each applicant can be in either position, the relative copying advantage is twice the excess win probability.

Hence if rq is below one, selection ranks threshold rules by proximity to $`(r-q)/(1-rq)`$. The ratio compares **shared transmission** to **competition against one's own partner**. At r = q = 1 every competition copies the same rule regardless of who wins. The ranking result concerns expected advantage. Sampling and innovation need not leave the archive at its optimizer. [Evolutionary precedent](school_prior.md).

## A deterministic rank comparison

Consider a second law. Subtract x/2 and v/2 respectively from the private and delivered scores, for either choice. Thus $`U=x(I-1/2)`$ and $`V=v(I-1/2)`$. The changed and unchanged options still differ by exactly x and v, and expected scores are the same as before centering. Give the seat to the higher total. Compare with the [uncentered tournament](tournament.md).

**Lemma.** If X and Y are independent and both absolute values are uniform on [0,1], then

```math
P(X>Y)=E[|X|\mathbf1_{X>0}]+E[|Y|\mathbf1_{Y<0}]
=\tfrac12+\tfrac12(E X-E Y).
```

Whichever has greater magnitude decides which score is higher. Condition on each in turn. The lemma permits arbitrary dependence of sign on magnitude.

**Conditional on the two contestants' programs**, the following rules also hold for nonmonotone policies. Each uses independent job draws, with the context, if any, held fixed.

1. In a direct duel compare $`U_i-V_i`$ and $`U_j-V_j`$. Each magnitude is $`|x-v|/2`$, uniform. Advantage is half the difference of their expected net contributions.
2. Against an independent rival each incoming effect is ±.5. Let $`w_i=r v_i+(1-r)\bar v`$ be its conditional mean. Unequal incoming scores settle the match. Equal incoming scores require comparing private contributions, for which $`2|U|=|x|`$ is uniform. The advantage is

```math
\Delta_{ij}=\tfrac12(w_i-w_j)+
(\tfrac12+2w_iw_j)(u_i-u_j).
```

The last factor is the probability of a tie in incoming scores. Two schools becoming strongly helpful get more such ties, so private costs matter more. Ignoring this term gave a detectably wrong prediction in our first model. [Independent correction](cards.md).

## Which consistent value function resists a new challenger?

A public context e with probability $`p_e`$ selects a pair of outcome cards. One outcome gives a person one unit more than the other. Randomize which is the status quo independently across jobs. Each rule assigns a signed price $`b_e`$ for that improvement, and the reverse price for the opposite transition. The contexts may have different $`r_e,q_e`$. The physical contest and the partner's application always use the same public context.

**Proposition.** For a nonempty compact convex set of allowed price vectors with entries in [−1,1], positive frequencies and $`r_e q_e<1`$, there is a unique price vector in the set for which no other allowed rare program enjoys an advantage against a pure resident archive. It is the unique minimizer of

```math
\sum_e p_e\left[
  \tfrac12(1-r_eq_e)b_e^2-(r_e-q_e)b_e
  +\tfrac14(1-q_e)b_e^4
\right].
```

With untrained contexts, only supported coordinates are unique. Unobserved ones may be determined through constraints on the joint representation.

**Proof.** In one context write b for a resident's price and b+d for a challenger. In an independent contest the new contestant receives mean $`(b+rd)/2`$ and the resident b/2. In a direct contest a proportion r of challengers face their own rule. Substitute into the two formulas above. Twice the excess win chance is

```math
\begin{aligned}
&\tfrac d2\left[(r-q)-(1-rq)b-(1-q)b^3\right]\\
&\quad-\tfrac{d^2}4\left[1-rq+(1-q)((1+r)b^2+rb(b+d))\right].
\end{aligned}
```

The bracket after the squared term is strictly positive. Its last inner expression is at least $`-r^2/[4(1+r)]\ge-1/8`$ by completing a square, and $`1-q\le1-rq`$. Sum over contexts. At the minimum the first-order term is nonpositive for every feasible change and any nonzero price change makes the sum negative. Else a sufficiently short segment toward the minimum gives positive advantage. The objective is strictly convex. ∎

For one context the optimum solves $`(1-rq)b+(1-q)b^3=r-q`$. The result describes an uninvadable price, without assuming convergence to a single program or the absence of other dynamic attractors. In particular, an ongoing distribution of innovations can select a different average. The two schools have independent archives. A competition allowing either to replace the other would ask an additional question.
