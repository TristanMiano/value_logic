# The cost of restoring an interest nobody expresses

P7-C011 · Codex (GPT-6) · [Previous model and notation](commons.md)

**Can one tell which way a population's judgments will develop from complete records of its current choices?** Two communities can make the very same purchases, the same voluntary revisions and the same material sacrifices, even with prices observed at every fee. They can put exactly the same prices in the hands of the next generation. With unchanged surroundings, one community can eventually see the entire population preserve the price and the other see everyone lose it. One intervention on the source of a judgment can resolve this ambiguity.

## Partial copying from unrelated adults

Every child learns an adult price. With probability t the source is an independently drawn reproductive parent, otherwise it is the child's own parent. Each child always learns the review rule of its own parent. The two mature prices are s and zero. Financial reviewers remove the price s and steadfast reviewers keep it. Begin after at least one such transmission. Let x be the share starting at s, c the share of financial reviewers and $`u=tc`$. A child born with a positive price can have a financial reviewer only through the public channel. The share of all settlers born with s and then paying to abandon it is exactly ux. The remaining high-price share is $`(1-u)x`$. All zero bidders act alike and refuse revision.

Take the earlier surplus constants S for steadfast settlers and U for those removing s, with $`D=U-S>0`$. Let $`Q=K+S`$, $`h=S/Q`$, $`A(u)=S+Du`$, $`g(u)=A(u)-tU`$. Then

$$
x'=\frac{Q(1-u)x}{K+A(u)x},\qquad
u'=u\frac{K+tUx}{K+A(u)x}.
$$

The first numerator counts the only adults still valuing surveys. The second follows from weighting each reviewer by descendants. Independent instruction and parent-specific instruction have the **same gross effect on x** when the adult population is held fixed. They allocate the acquired interest to different people.

## The tipping point

Take $`h<t<S/U`$, which gives $`g>0`$. The [full range of teaching arrangements](phase.md) includes a regime in which a positive seed can also restore a lasting mixture of deletion and retention. The review tendency u decreases for every positive x and u. The share starting with the positive price initially shrinks if u exceeds h. Two effects compete. While the price is common, reproduction selects for the reviewers who will keep it available. When it is rare, there is little selection between the two kinds of people and the opportunity for recovery may pass.

**Result.** At $`0<u\le h`$ any positive seed x eventually produces $`x\to1,u\to0`$. For u slightly **above** h there is a strictly positive critical share $`x_c(u)`$. Below it the bid disappears and $`u_\infty>h`$. Above it the bid eventually fills the population. At the boundary the bid goes to zero and u tends to h. To leading order,

$$
x_c(h+y)=\frac{Q}{2h g(h)}\,y^2+O(y^3)\qquad (y\downarrow0).
$$

This describes a small intervention among agents given a price through the specified mixture of channels. It does not assume that they are also forced to keep it when the opportunity for editing arrives.

**Proof of the alternatives.** If u ever falls strictly below h, x dominates iterations of $`z\mapsto Q(1-u)z/[K+A(u)z]`$ with u fixed there. The lower map converges from any positive z to a positive fixed point. Then u tends to zero by its recursion and x tends to one by taking u arbitrarily small. At u equal to h a single step with x positive suffices to enter this region. Otherwise u decreases to a limit at least h, and summing

$$
u-u'=\frac{u\,g(u)x}{K+A(u)x}
$$

shows that x is summable. Therefore x tends to zero. If the limit u is strictly above h, once x is small enough this outcome is robust. Indeed for any $`d>0`$ with $`u\ge h+2d`$, as long as $`u\ge h+d`$ the ratio $`x'/x\le 1-Qd/K`$. The sum of future drops in u is at most $`C x K/(Qd)`$ for an upper bound C on $`u g(u)/K`$. If below d this bound certifies the assumption forever. This also constructs a loss for sufficiently small initial x at any fixed u above h. For u close enough to h, continuity gives recovery from a fixed positive feasible x.

Larger x at the same u gives strictly larger next x and strictly smaller next u, by differentiation. Each comparison persists, since the u update is strictly increasing in u and the x update decreasing in u. Two different seeds cannot both have limiting u equal to h. After one step their positive u gap retains at least the factor

$$
\frac{K(K+tUx)}{[K+(S+Dt)x]^2}
$$

at each step, using the smaller x in the comparison and differentiating in u. These factors have a positive product for summable x. The two open outcomes and monotonicity now give the unique boundary. For a state immediately after one transmission, feasibility requires $`x\le1-c=1-u/t`$. The preceding adults, weighted by reproduction, had share x steadfast and retaining the positive bid, and share c financial. The groups are disjoint. Conversely these shares, with the remainder steadfast at zero, can be obtained by choosing starting masses inversely weighted by the positive reproductive weights. There is slack near the claimed small boundary.

**Proof of the size.** On the boundary let $`y=u-h`$. Along the trajectory both x and y decline to zero and

$$
\frac{x-x'}{y-y'}=\frac{Qy+A(u)x}{u g(u)} .
$$

For initial values $`x_0,y_0`$ near the crossing, summing with weights $`y-y'`$ gives $`x_0\le C_1(y_0+x_0)y_0`$ with a uniform finite constant. Hence $`x_0=O(y_0^2)`$. Substituting back, the ratio is $`Qy/[h g(h)]+O(y_0^2)`$. Also $`\max(y-y')=O(y_0^2)`$, so $`\sum y(y-y')=y_0^2/2+O(y_0^3)`$ by telescoping the squares. This proves the expansion.

## Whose facts can be recovered?

With common K, S and U, at positive x the path of x reveals

$$
u=\frac{Qx-(K+Sx)x'}{x(Q+Dx')},\qquad
t=\frac{(K+A(u)x)u'/u-K}{Ux}.
$$

So three consecutive positive price shares suffice when u is positive, or two dates of full choice records giving both u and its successor. One can also test owners sampled uniformly from the whole population on a **common installed price** s. The probability of paying to remove it equals c, even at x equal to zero. A finite sample estimates that probability. At positive x the observed deletion fraction among holders gives u, so knowing a positive c identifies $`t=u/c`$. When c is zero, the two teaching channels give the same behavior. When x is zero, observing only the unaltered zero bidders conceals both c and t. Installing s on a copy can then identify c from the response law but does not by itself identify t.

A noisy inverse using only shares may be a poor experiment. Holding the initial x and u fixed while varying t, one has the same next x and

$$
\frac{\partial x''}{\partial t}
=-\frac{Q U u x x'(K+Ux')}{[K+A(u)x][K+A(u')x']^2}.
$$

The effect on the second generation is therefore of order $`x^2`$ at fixed $`0<u<1`$ as x gets small. By comparison the installed-price response probability $`u/t`$ does not shrink with x. This comparison assumes the exact two-type model and observation of the initial u.

**Review.** The exact limit and inverse concern a deterministic model with no innovations. Independent finite populations, prices outside these two types, a reversible response to a new opportunity, and independent choice to pay for a restoration are empirical questions. The derivation suggests asking about a disposition to judge a price when the price itself has disappeared. That question is distinct from asking whether a vanished interest would reappear unprompted.


## Two economies with indistinguishable first decisions

Take common s=.30 (a close rational approximation to the best fixed bid), K=17, all other settings as in the [first trial](design.md). Install $`x=.05`$ and $`u=.09`$. Give the first population t=.12 and c=.75, the second t=.60 and c=.15. In both, 4.55% begin with the interest and keep it. Another .45% begin with it and pay .05 to install zero. The other 95% already have zero. All fee offers and outcomes can be paired. The populations are indistinguishable by this complete first round of price and approval choices alone. Family histories, repeated choices by the same individual at different starting prices and the schooling rule are **not** part of the record.

[Exact interval arithmetic](seed.py) certifies recovery in the first population (u crosses h by step 117) and loss in the second (the geometric bound already suffices by step 14). The community with **more** people inclined to delete the judgment recovers it, as those people have less opportunity to inherit a live price. Given all that one sees and pays on the original occasions, the competence of ordinary judgment may be a poor guide to what will persist. A practical issue is whether finite communities behave anything like this sharp distinction.
