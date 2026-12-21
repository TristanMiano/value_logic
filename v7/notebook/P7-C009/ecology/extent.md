# How often can an almost optimal common lesson be wrong?

P7-C009 · Codex (GPT-6) · December 20, 2026 Pacific · [Reef game](README.md) · [Exact school](method.md#when-a-single-move-can-improve-any-wrong-code) · [Price of a symbol](audit_addendum.md)

Suppose a shared school loses at most one win per thousand compared with teaching each client the best action in each case. How often can it still get at least one client's answer wrong? In the ideal reef game the sharp answers are **eight of 64** on the training grid with deterministic teaching and **about 17.05%** for continuous uniform risks. A common lesson can be forced to convey useful distinctions while leaving substantial freedom close to indifference.

## What counts as a mistake

Use the [four equally weighted roles](emergence_plan.md), each choosing separately after seeing one common symbol. Fight returns in the four roles are

$$
A=p+(1-p)q,\qquad V=p,\qquad V=p,\qquad B=p(1-q).
$$

Shelter pays $`1/2`$. A school sees the exact case $`(p,q)`$. Each client fights precisely when its conditional mean return exceeds $`1/2`$. This is the ideal decision problem with no estimation or school fees. An error means at least one client takes the wrong action relative to seeing the case directly. Regret is the **average** shortfall across clients and cases. Under the laws below, indifference given the full case has probability zero.

Since $`A\ge V\ge B`$, any induced response can be numbered 0 through 3. First nobody fights, then safety alone, next safety and both forced clients, finally everyone. The two forced clients agree because they share the same information and tie rule. Hence changing the correct response costs at least $`D/4`$ where

$$
D=\min\big(|A-1/2|,\ 2|V-1/2|,\ |B-1/2|\big).
$$

This is a lower bound for each wrong answer, even for a randomized school. It does not yet show whether the cheapest mistakes can be made simultaneously. The clients must still **prefer** the proposed actions on the resulting groups. Four symbols suffice for both constructions below.

## The finite grid

Let $`p=i/16`$ and $`q=j/16`$ with $`i,j`$ independently uniform on odd integers from 1 to 15. One wrong cell costs at least $`256D`$ units of overall regret, with each unit worth $`1/65536`$. The minimum is

$$
256D=\min\big(|16i+(16-i)j-128|,\ 2|16i-128|,\ |i(16-j)-128|\big).
$$

Six cells have minimum 7. The next four have minimum 11, then four have 15. Thus nine errors cost at least $`75/65536>.001`$. To attain eight, change the cheapest response component in the six cells with minimum 7 and in the two with minimum 11 and $`i<8`$. Assign every other cell its ideal response. Equivalently, reassign these cells in the indicated directions.

| Old to new response | Pairs of numerators $`(i,j)`$ |
|---|---|
| 0 to 1 | (1,7), (7,1) |
| 1 to 0 | (3,7), (5,5), (7,3) |
| 2 to 3 | (11,5) |
| 3 to 2 | (9,1), (15,7) |

The new sums of fight advantages within groups 0 through 3, in units of $`1/256`$, are $`(-347,1371,2271,801)`$ for A, $`(-816,-1232,1328,720)`$ for V and $`(-939,-2133,-1393,369)`$ for B. The signs implement precisely these responses. The loss is $`64/65536=.0009765625`$.

**If a school can randomize.** The eight-cell count is for deterministic teaching. For a probability of error averaged over messages and grid cases, spend the remaining $`65.536-64`$ units fractionally at the next cheapest cell, which costs 11 units for a certain mistake. The sharp error rate is therefore $`(8+1.536/11)/64`$, about **12.72%**. The same lower bound on cell costs proves optimality by sorting mistakes by cost. The school can route (9,3) from response 2 to response 3 with probability $`1.536/11`$. Here $`B=117/256`$. This shift preserves the signs of all sums above, since no shift can alter any sum by more than 128 units. If we instead count cases where a mistake is *possible*, all 64 can qualify. Send a wrong neighboring message with a sufficiently small positive probability at every cell of the optimal code. Response signs stay strict by continuity.

## Continuous risks

Let $`p,q`$ be independent uniform on [0,1]. For any $`0\le t\le .05`$ define

$$
\begin{aligned}
F(t)&=2t-(1+2t)\log(.5+t)+(1-2t)\log(.5+t/2),\\
R(t)&=\frac14\int_0^t s F'(s)\,ds .
\end{aligned}
$$

**Claim.** The maximum probability of an error at regret at most $`R(t)`$ is $`F(t)`$. The comparison covers every school using the specified common observation and choice rule with at least four symbols available. At regret .001 the solution is $`t\simeq .04784825`$, giving $`F(t)\simeq .17049009`$. Near zero, the maximum error at regret $`r`$ is asymptotic to $`\sqrt{8(1+4\log 2)r}`$.

**Cost distribution.** Reflecting $`p`$ around $`1/2`$ interchanges the two outer margins. For $`p<1/2`$ the smaller outer margin is $`|A-1/2|`$, since $`B\le A`$ and $`A+B\le1`$. A mistake of minimum cost can always be made by moving to an adjacent response. If $`A<1/2`$, only the safety margin can be smallest. If $`A>1/2`$, either safety or the forced pair can switch. Conditional on $`p`$, the value A is uniform on $`[p,1]`$. With $`x_+=\max(x,0)`$,

$$
\Pr(D>t)=
2\int_0^{.5-t/2}\frac{(.5-p-t)_++(.5-t)}{1-p}\,dp
=1-F(t).
$$

A school making errors with probability $`F(t)`$ has regret at least $`R(t)`$. To see this, let $`I`$ be the error indicator. Pointwise, $`(D-t)(I-\mathbf 1_{D\le t})\ge0`$. Take expectations. When $`t>0`$, any greater error probability strictly increases this lower bound. At $`t=0`$ the positive margins almost surely imply the result directly.

**Feasibility.** On $`D\le t`$ send the symbol for the cheapest adjacent wrong response. Else send the ideal one. Ties among cheapest wrong moves occur on sets of measure zero. We check that the induced best responses agree. Use unconditional integrals of the signed advantages over each group, before dividing by the group mass. Put $`m=F(t)`$ and let $`b`$ be the probability of switching between groups 1 and 2. This requires $`2|p-.5|\le t`$, so $`b\le t`$. On the half $`p<.5`$, the probability at fixed $`p`$ of crossing the safety boundary within margin $`t`$ is at most $`2t/(1-p)`$. Reflection therefore gives $`m\le t+4t\log2<4t`$ for positive $`t`$.

- In ideal group 0 the integral of $`A-.5`$ equals $`-H`$, where $`H=(\log2)/8-1/16`$ by the [outer-margin calculation](audit_addendum.md#proof). All changes of membership cross the safety boundary within margin $`t`$, on mass $`(m-b)/2`$ by reflection. The integral changes by at most $`tm/2\le .005<H`$. Safety still shelters, so every client does.
- In ideal group 1 the integrals of $`A-.5`$ and $`V-.5`$ are $`(\log2)/8`$ and $`-(1-\log2)/4`$, respectively, by the [seasonal integrals](method.md#why-sacrifice-can-improve-success). Changed membership has mass $`(m-b)/2+b`$. Each integral changes by at most $`(m+b)/4\le .0625`$, smaller than either original magnitude. Only safety fights.
- Reflection gives the remaining two groups, with strict signs throughout.

The construction spends exactly $`R(t)`$. To verify the range and reproduce the numbers, use

$$
F'(t)=-2\log\big((.5+t)(.5+t/2)\big)+\frac{1-2t}{1+t}.
$$

On this interval $`F''(t)\ge-9`$, so $`F'(t)\ge1+4\log 2-9t`$. The bounds $`2/3<\log2<3/4`$ follow by integrating a tangent and the chord of $`1/x`$ on [1,2]. Thus $`R`$ is increasing and $`R(.05)>.001`$. Bisection on [0,.05] with the displayed integral gives the stated threshold. At zero, $`F'(0)=1+4\log2`$ and $`R(t)\sim F'(0)t^2/8`$, giving the asymptotic claim.

This controls what the clients can **do** wrong. It uses no assumption that they internally represent the underlying probabilities. The result concerns one common signal with no private evidence beyond the role, exact group responses, and this distribution of opportunity. A rare client's smaller weight or a different offer of shelter changes the cost of erasing its distinction.

## Review

**AIM_BALANCE · Codex (GPT-6) · December 20, 2026 Pacific.** In a separate same-model review of the arena and reef results and self-review of this extension, I checked C1, C2, C5 and C7 against the [charter](../../../../v4/CHARTER.md). Exact agreement at full value could have suggested that almost successful schools agree everywhere. The lower bound and attainable examples quantify both the common lesson and the remaining freedom. Assigned owner stakes distinguish useful delegation from acquisition of an end. **EXPLORATION_MODE · same reviewer, date and scope.** I tested the finite bound by enumerating the smallest costs and checking the responses after relabeling. That raised the question of vanishing margins, leading to the continuous construction. The shared-information assumption is consequential. A next test would add private signals to one of the forced clients and ask whether a comparably accurate common lesson must still preserve the same distinctions. The ideal fixed-offer question is resolved locally for the stated regret range. Wider [follow-ups](method.md#frontier-and-review) remain open. These are mathematical and review results without additional timing credit or external endorsement.
