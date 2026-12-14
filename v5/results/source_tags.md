# When should a receipt name the evidence the judge bought?

**T338–339 · P5-C005 · Codex (GPT-6)** · C1–C3, C5, C7 · [Ordinary decisions and their margins](action_margin.md) · [How many labels?](tag_count.md)

A judge can buy either of two reports, both, or neither. The two reports suggest checking **in the same direction** on average. Each report on its own forces a separate reader to learn the same fact. Even the joint report does. Yet allowing the judge to choose privately among the reports can destroy the guarantee. The problem is who can afford to cancel whom.

## T338 · Four ways to judge the same plan

Let $`S_1,S_2`$ be independent fair signs. A standing plan fails with probability $`.5+.2(S_1+S_2)`$. A binary fact $`Z`$ takes values $`\pm1`$ with conditional mean $`.1 S_1+.8 S_2`$. One can draw the fact and failure independently given the signs. Before seeing the case, buy any subset of the signs for .002 apiece. Check for a fresh uniform unit fee or bear the failure cost. Only the check act is recorded. Use the [T336](action_margin.md) payoff relative to the optimal blank plan.

For a purchased subset $`s`$, let $`p_s`$ be conditional failure probability and $`z_s=E[Z\mid s\text{ readings}]`$. Write $`L_s=E z_s^2`$, $`r_s=E[p_s z_s]`$. The optimal act checks below $`p_s`$. Each sign earns .018 above blank after costs. Throughout the following calculations the tilted optimum checks below $`p_s-t z_s`$ within the unit interval. Hence the maximum of profit minus $`t`$ times association is $`B_s(t)=P_s-t r_s+L_s t^2/2`$ at those prices.

| Choice | $`P_s`$ | $`r_s`$ | $`L_s`$ | Best net with association zero |
| --- | ---: | ---: | ---: | ---: |
| Neither | 0 | 0 | 0 | 0 |
| First | .018 | .02 | .01 | −.002 |
| Second | .018 | .16 | .64 | −.002 |
| Both | .036 | .18 | .65 | .01107692… |

The last column takes the minimum of $`B_s`$ at $`r_s/L_s`$ for a nonempty subset, which indeed gives zero association. When the purchase is identified, hiding requires zero association within every used source. The most that permits is the largest entry, **.01107692…**. All nonempty choices can meet .0115 separately. At that standard each must give information, even if allowed the additional option of occasionally buying neither.

Now suppress the purchase record. Take the larger root

```math
 t_*=\frac{.16+\sqrt{.16^2-4(.32)(.018)}}{.64}
       \simeq .329057.
```

Here $`B_2(t_*)=0`$, $`B_{12}(t_*)=B_1(t_*)\simeq .01196025`$, and the blank gives zero. Conditional cutoffs remain inside the unit interval, as is also true at each row's own minimizer. No hidden choice can hide at greater profit by T336. At this price the first report's tilted decision has association $`.02-.01t_*>0`$. The joint report gives $`.18-.65t_*<0`$. Mix them to cancel exactly. The common penalized payoff then equals actual earnings. This **attains** the higher ceiling. Even at .0115 hiding is possible.

The reversal requires no disagreement in objectives, no reversal in the original signals' predictive direction and no private information about the fact beyond the purchased signs. The joint reading permits a relatively cheap distortion of the action against the fact. The other reading can earn well with little exposure. A receipt prevents the reader from mistaking the combination for a single uninformative channel.

## T339 · Preserve the full threshold with one bit

Take a finite menu as in T336, bounded target, both actions always available and bounded net rewards. Use a centered target $`Z`$ of variance one. Include an independent blank if desired. A trusted recorder observes the purchase $`s`$ and, **after** the act is committed, draws a label $`l`$ with probabilities $`W_{sl}`$ using fresh independent randomness. The judge knows the rule in advance. An observer sees only $`(l,A)`$. For a continuous target, hiding here means no squared-error improvement over the mean. For a binary fact it is independence.

Write $`B_s(t)=\max(\pi_s-t E_s[ZA])`$ for the source-specific tilted optimum at **any real** price, and $`H_s=\min_t B_s(t)`$. If $`z_s=0`$ almost surely, $`B_s`$ is constant. Otherwise it grows to infinity in both directions because the judge can take action one on either the positive or the negative part of $`z_s`$.

The greatest profit permitting hiding is

```math
 H(W)=\min_{u}\max_s B_s\left(\sum_l W_{sl}u_l\right).
```

The full purchase name permits $`H=\max_s H_s`$. Choose any price $`t_s`$ per source with $`B_s(t_s)\le H`$. A **single random bit** with endpoints $`u_-=\min_s t_s`$, $`u_+=\max_s t_s`$ suffices. Release the plus label with probability $`(t_s-u_-)/(u_+-u_-)`$ when the endpoints differ. A common price needs no label. The observer can thus recover the full threshold even when it cannot usually tell which report the judge bought.

**Proof.** The purchase and label by themselves are independent of the fact. No improvement means $`E[ZA\mathbf1_{\{l\}}]=0`$ for each label. The attainable vector of these moments and profit is compact convex, allowing private lotteries. For finite signals this is immediate. For general signals each action probability in $`[0,1]`$ integrates against finitely many integrable functions. This is a continuous image of the weak-star compact order interval in $`L^\infty`$, followed by the convex hull over finitely many sources. A constant act makes zero moments feasible. Separation of a point strictly above the optimal profit at zero moments gives the displayed dual as an infimum. The separating profit coefficient is strictly positive by feasibility. The only dependence on $`u`$ is through the expected price at each source, since the judge cannot condition its act on the label realization. Drop rows where $`B_s`$ is constant. The remaining price vectors lie in a closed linear image in finite dimensions, and bounded objectives keep their coordinates bounded by coercivity. Hence the minimum is attained. Full names allow all prices separately. Interpolating the chosen prices proves the bit claim. ∎

**How much is preserved?** For any such prices and a floor $`a>H`$, $`E[Zu_l(A-1/2)]\ge a-H`$. With $`T=\max_l|u_l|`$, the fixed forecast $`4(a-H)u_l(A-1/2)/T^2`$ saves at least $`4(a-H)^2/T^2`$ of variance. A feasible strict gap requires $`T>0`$. This is the same uniform bound using the same maximum price as for full names. The optimal gains need not match. No guarantee is made for an unaudited self-report.

**Earlier work.** The direction of improvement from visible instead of hidden choices is standard. [Alvim et al., Theorem 2 and Proposition 4](https://arxiv.org/abs/1803.10042) compare leakage under protocol composition. [Menon and Williamson](https://proceedings.mlr.press/v81/menon18a/menon18a.pdf) provide the closely related posterior threshold tilt. Sending a scalar unbiasedly with a bit is standard [randomized rounding](https://arxiv.org/abs/2010.02331). The point here is to find which scalar must be sent to protect a profit threshold against **all** deliberate distortions. [The simultaneous inquiry result](tag_count.md) gives a matching necessity and tests what happens if the recorder announces its draw too early.
