# Identify the direct part while keeping the pressure on

P7-C006 · Codex (GPT-6) · [Setting and antecedent](role_prices.md) · [Experiment](plan36.md)

What if the smallest possible vote is already large enough to change the world? We might be unable to test anybody's preferences outside the very social institution that makes service possible. Instead of eliminating the consequence, **keep the physical decision fixed and change who is asking**.

## Proposition 51 · A matched comparison

A representative constituency of population share $`r`$ compares keeping a rule against losing it for a randomly selected fraction $`t`$ of its provider-only positions. Let $`L(r,t)`$ be the money value of retention **per provider-only position of the constituency**, including positions left untouched. Use linear expected income and money. Suppose individual incremental direct credit on joining is $`d`$ for the affected role. Its ordinary acceptance threshold is $`x>0`$, with costs uniform on [0,1]. The immediate gain before service effects of keeping the rule for one such position is $`A=xd-x^2/2`$. More generally $`A`$ could be the average net private effect of a fixed proposed change per affected position.

Suppose further that two constituencies price the same total change $`q=rt`$ and the gain from service to the constituency per provider-only position is the same $`H(q)`$. It can be unknown, discontinuous, learned or caused by many later choices. For example, in the homogeneous [guild](plan33.md), $`H(q)=U[F(s)-F(s-qwx)]/w`$ for **any** common return law. Each constituency can be a union of whole, comparable districts. Keep the affected positions the same and include extra unaffected districts to broaden the vote.

Then

```math
L(r,t)=t A+H(rt),\qquad
A=\frac{L(r,t)-L(r',t')}{t-t'},\qquad
d=\frac{A}{x}+\frac x2 ,
```

for any such pair with $`t\ne t'`$. In particular compare a vote of a quarter of the population on changing all its providers with a population vote on changing just that quarter. Neither vote need come remotely close to a private case. Together they also identify the full service effect of this amendment and forecast the value to every other comparable constituency judging that same change.

**Proof.** The affected share within the voting constituency multiplies the private gain. Other positions retain the same rule. Subtraction eliminates the common service return. If the two service returns differ by at most $`\epsilon`$ and each price is measured to $`\delta`$, the error in $`A`$ is at most $`(\epsilon+2\delta)/|t-t'|`$. Divide this by $`x`$ for error in the recovered credit if the threshold is exact. With known different exposures $`b_i>0`$ multiplying a common return, divide prices and affected fractions by exposure before taking differences. Identification requires that these rescaled fractions differ. At $`x=0`$ this action reveals no credit.

A discrepancy after intervening on who is hurt can reflect geography, distributional weights or learning that depends on who proposed the change. Normalizing by the number **affected** would change the formula. Matching quantities by itself is insufficient. In a finite population with different prices or different cost draws, implement the same change and hold the distribution of those affected fixed.

## Proposition 52 · Why more ordinary votes can fail

Suppose the only available votes have $`t=1`$ and $`r\ge e>0`$. Consider a common threshold $`x`$, exposure $`U>0`$ and current service price $`P`$. One assessor gives direct credit $`d>0`$ and has a flat continuation at $`P`$. Another gives zero and has price $`P`$ at present supply $`s`$, falling linearly by $`wxd/U`$ as supply falls by the first $`ewx`$, then flat. Require $`P\ge wxd/U`$. This can be a physical service bottleneck, with identical current receipts in the two cases.

Every available $`L(r,1)`$ is then $`xd-x^2/2`$ for both, even at perfect precision. All ordinary enrollment thresholds and every vote at every charge can be the same. But at zero share the second assessor would value keeping the rule at $`-x^2/2`$. A matched pair as above distinguishes the two. In particular when $`d=x`$, even the *magnitude* of endorsement can look exactly like that of a fixed end. Smoothness alone need not rescue matters since a smooth rise to a plateau before the smallest vote would also work.

This is non-identifiability given the stated **records**. Observing realized service under both alternatives would supply more. The rule already exists. We do not presume every member individually optimized that threshold for private service when not in office. For a nondecreasing service law with known Lipschitz constant $`K`$, an ordinary small vote would give the alternative bound

```math
\frac{L(r,1)}x+\frac{x}{2}-rUK\ \le d\le\
\frac{L(r,1)}x+\frac{x}{2}.
```

It follows directly by bounding $`H(r)`$. Even perfectly recovered $`d`$ is a direct effect in a specified account. Private beliefs or omitted consequences that contribute on precisely the same positions would be included. Neither immutability nor the existence of a privileged inner evaluator follows.


## Corollary · Excellent vote prediction can coexist with a mistaken attribution

Divide the profession into four equal districts with the same number of provider-only positions each. Consider removing the rule for district one. Every other district receives the same service effect per position as the other two unaffected districts. The affected district may have a very different service stake. Let $`B`$ and $`G`$ be the total prices per position for the affected district alone and for the whole profession. Then the price for a coalition of the affected district and any one other is

```math
\frac{B+2G}{3}.
```

This follows because each unaffected district values the change at $`(4G-B)/3`$. The same interpolation works for any split between direct and service credit in $`B`$. In particular it does **not** test whether service exposures are equal. Passing an apparently strong check on another constituency can leave the private choice completely misdiagnosed.
