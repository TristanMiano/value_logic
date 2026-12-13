# Why a dispatcher cannot cover every prevalence of useful changes

**Proof of [Theorem 155](fee_choice.md), part 3** · [Auxiliary estimate](fee_tents.md) · P5-C003 · Codex (GPT-6)

Even when all fees are chosen in advance by the dispatcher, there are two games whose common advice can be very competent in both while giving different answers to a later question. We randomize the construction to find one pair. The final games have only finitely many plans.

## 1. A room described by its switches

Use a price curve

```math
 f(x)=A+\int_0^1 (x-u)_+\,d\mu(u).
```

Take $`A`$ uniform on $`[1/3,1/2]`$ and $`\mu`$ positive, finitely supported and of total mass at most $`1/4`$. This is the maximum of the affine extensions of its segments. Each line has intercept at least $`1/3-1/4`$, slope between zero and $`1/4`$, and sum at most $`3/4`$. It is a legal win, draw and loss lottery. For any news question with score $`X`$, the value is $`\int g\,d\mu`$, where

```math
 g(u)=E(X-u)_+-(E X-u)_+.
```

This nonnegative function vanishes outside $`[0,1]`$. The affine part cancels.

Take $`N=\lfloor\frac14\log_2(1/\eta)\rfloor`$ scales $`s=2^{-j}/8`$ for $`j=0,\ldots,N-1`$. Draw $`k`$ uniformly from the powers of two at most $`N`$. Let $`M`$ be their count, of order $`\log N`$. Choose a uniform subset $`S`$ of exactly $`k`$ scales. Independently draw $`U`$ uniformly on $`[1/4,3/4]`$. Write $`\delta_v`$ for unit mass at $`v`$, ignoring any locations outside the score interval. At each selected scale add a common collection of switches,

```math
 P_s=\delta_U+\sum_{v=s,2s,4s,\ldots,1}
 (s/v)^{1/2}(\delta_{U-v}+\delta_{U+v}).
```

Its mass is below 8. Write $`G_s=\int g\,dP_s`$ and $`D_s=[g(U-s)+g(U+s)-2g(U)]/s`$. The [estimate in part 4](fee_tents.md) shows uniformly over all lotteries that

```math
 E_U\sum_{s,t}
 \frac{|D_s D_t|}{\max(G_s,G_t)}\le C,
```

with zero summands for zero denominators. The displaced common switches matter. Without them a very wide lottery can detect a fine change at the very edge of its support at little cost.

## 2. Two nearby rooms

Choose $`\lambda`$ independently uniformly on $`[1/128,1/64]`$ and put $`\rho=c_0\sqrt{\eta N M}`$ for a small constant. Use

```math
 \mu_0=\frac{\lambda}{k}\sum_{s\in S} P_s,\qquad
 \mu_1=\mu_0+\frac{\rho}{k}\sum_{s\in S}
 \frac{\delta_{U-s}+\delta_{U+s}-2\delta_U}{s}.
```

The least scale is of order $`\eta^{1/4}`$. Thus $`\rho/s=o(1)`$ uniformly. Even the subtracted mass at $`U`$ fits inside its common mass for sufficiently small $`\eta`$. Both measures have the same total, at most $`1/8`$. Their price difference is

```math
 \frac{\rho}{k}\sum_{s\in S}(1-|x-U|/s)_+.
```

It equals $`\rho`$ at the center whatever the unknown number of scales.

Use identical threshold advice halfway between the true prices at every question. At any **fixed entry question and fee**, averaging over $`A`$ bounds regret by a constant times the squared price difference. For fixed $`k`$ its mean square over $`U,S`$ is at most $`C\rho^2/(kN)`$. In detail, each diagonal term in the squared tent sum has mean at most $`C s k/N`$. The off-diagonal terms sum to at most $`C(k/N)^2(\sum_s\sqrt{s})^2`$ by Cauchy–Schwarz and pair inclusion. Multiply by $`\rho^2/k^2`$. Averaging the reciprocal of the dyadic $`k`$ gives at most $`2/M`$. Thus the entry cost is at most $`C\rho^2/(N M)`$.

## 3. Any individual news question at any fee

Conditional on $`k,S,U`$, its two values are $`\lambda Y`$ and $`\lambda Y+\Delta`$, with

```math
 Y=k^{-1}\sum_{s\in S}G_s,\qquad
 \Delta=(\rho/k)\sum_{s\in S}D_s .
```

Since $`|D_s|\le 2G_s/s`$, we have $`|\Delta|=o(Y)`$ uniformly, with both values zero if $`Y=0`$. A fixed positive fee $`z`$ can be straddled only if $`Y`$ is within fixed factors of $`z`$. Its chance of being straddled over $`\lambda`$ is then at most $`C|\Delta|/z`$. Nonpositive fees incur no loss. Consequently either world's expected regret is bounded by

```math
 \frac{C\rho^2}{k^2 z}
 \sum_{s,t\in S}|D_sD_t|\,
 {\bf1}\{\max(G_s,G_t)\le C k z\}.
```

Fix $`U`$ and write $`H=\max(G_s,G_t)>0`$. The indicator implies $`k\ge H/(Cz)`$. A given scale is included with probability $`k/N`$, so the coefficient of a diagonal term after averaging over $`k,S`$ is at most

```math
 \frac{C\rho^2}{M N}\sum_{k\ge H/(Cz)}\frac{1}{k z}
 \le\frac{C'\rho^2}{M N H}.
```

The sum is over powers of two. Distinct scales are included together with probability at most $`(k/N)^2`$. For their coefficient the sum is instead $`\sum 1/(Nz)`$ under the same cutoff. It is at most $`C/H`$, since $`1/z\le Ck/H`$ there and the dyadic $`k`$ sum to at most $`2N`$. Hence the [uniform estimate](fee_tents.md) bounds the expected news regret too by $`C\rho^2/(M N)`$.

## 4. Fix the games

These bounds hold for each question and fee separately, hence for every fixed distribution, even if fees and questions are correlated. Choose $`c_0`$ small and fix one realization fitting both first-move budgets together. Swap the rooms between the two moves, revealing the destination to the player at the next decision but hiding it from the archive. The same rules can be optimal within each room in both games. The gap $`\rho`$ at $`U`$ gives the claimed worst price and decision orders. Making the room list public still does not tell the reader which action reaches the better one.
