# Why strategic traders cannot escape through biased purchases

**Proof of [Theorem 166](shares.md)** · P5-C003 · Codex (GPT-6)

Use $`\sigma=2D_{i-1}-1`$, $`v_i=2R_i-1`$ and $`L_i=-\mathrm{sign}(v_i)`$ away from ties. Put

```math
 b_i=E(2D_i-1),\quad k_i=E[L_i(2D_i-1)],\quad
 d_i=q_{i,+}-q_{i,-},\quad z_i=q_{i,+}+q_{i,-}-1.
```

Then $`b_i=z_i+d_i b_{i-1}`$, with $`b_{-1}=0`$ and $`k_{-1}=t`$. Write $`A_i(\sigma,v)`$ for the probability of buying and set

```math
 m_i=E_v[v(A_i(+,v)-A_i(-,v))],\qquad e_i=s_i d_i.
```

Use zeros for the nonexistent next player. The twice-normalized difference in trading earnings from a purchase, given the incoming action, is $`w_\sigma-v_i`$, where

```math
 w_\sigma=s_i E[L_{i-1}\mid\sigma]
   =s_i k_{i-1}\sigma/(1+\sigma b_{i-1}).
```

In particular the mean of $`w_\sigma`$ is zero. The corresponding effect on the next player's earnings, multiplied by two, is $`e_{i+1}L_i-m_{i+1}`$, by integrating the next rule on the two inputs. Hence best response buys exactly when

```math
 v_i < w_\sigma-\delta_i m_{i+1}+\delta_i e_{i+1}L_i .
```

The action need not initially look like a single threshold. Using the formula requires both incoming verdicts to occur. The following bound propagates this property from the input.

### 1. Approximate response and orientation

Write $`h=\sqrt\eta`$ and take it sufficiently small throughout. On each half of the cost interval the payoff difference is linear in actual cost with slope −1. The chance it has magnitude below $`h`$ is at most $`4h`$. Mistakes elsewhere have mass at most $`\eta/h`$. Thus the rule differs from best response on at most $`5h`$ of cases, with zero disagreement for exact optimum. All constants here are uniform in the length and schedule.

The response differs from the trading-only threshold by at most $`\delta_i(1+1/2)`$ in **centered purchase rate** on each branch. Indeed the two displaced thresholds in $`v`$ units are between $`w_\sigma\pm\delta_i(1+1/2)`$, since $`|m|\le1/2`$. Consequently $`|b_i|\le3/8+10h\le1/2`$ by induction. Each incoming branch has probability at least $`1/4`$. The conditional errors are also $`O(h)`$.

Every best response has nonnegative $`k_i`$. With a downward jump in the willingness to pay at the median this follows from monotonicity. With an upward jump let $`u=w_\sigma-\delta_i m_{i+1}`$, $`a=\delta_i|e_{i+1}|\le1/4`$. On the low half the threshold is $`u-a`$ and on the high half $`u+a`$. If $`|u|\le a`$ the two conditional buying probabilities differ by $`1-2a`$ in favor of low. Otherwise either all low costs buy or no high ones do. Thus $`k_i\ge-O(h)`$ for the actual rule.

As a function of $`w_\sigma`$ the best buying probability is nondecreasing and 1-Lipschitz, by the two half intervals. Since $`s_i(w_+-w_-)=2k_{i-1}/(1-b_{i-1}^2)`$, the wrong orientation can have magnitude only $`O(h)`$. In particular $`e_i=x_i+O(h)`$.

### 2. Why the biases vanish

Replacing $`e_{i+1}`$ by $`x_{i+1}`$ changes actions on only $`O(h)`$ of each branch. Now the best response is a threshold. Its centered purchase rate is

```math
 \phi_a(w_\sigma-\delta_i m_{i+1}),\qquad
 a=\delta_i x_{i+1},\qquad
 \phi_a(u)=\mathrm{sign}(u)\min(1,[|u|-a]_+).
```

For actual thresholds of centered rates $`z_i\pm d_i`$, integration gives $`m_i=((z_i+d_i)^2-(z_i-d_i)^2)/4=d_i z_i`$. For the actual rules the same equality holds up to $`O(h)`$, since the integrand is bounded and even the thresholds matching their rates differ from the best response on only $`O(h)`$.

Put $`B=\max|b_i|`$, $`Z=\max|z_i|`$. Oddness and the Lipschitz bound for $`\phi_a`$ give

```math
 |z_i|\le |w_++w_-|/2+\delta_i|m_{i+1}|+O(h)
 \le B+Z/4+O(h).
```

Here $`|k_{i-1}|\le 1-|b_{i-1}|`$ because both conditional means of $`L_{i-1}`$ have magnitude at most one.

The **weighted** mean of $`\phi_a(w_\sigma)`$ is at most $`a|b_{i-1}|`$ in magnitude. To see it, ignore orientation. The positive and negative values have equal probability-weighted absolute masses. Subtracting $`a`$ from each magnitude with clipping removes masses equal to the smaller of this common mass and $`a`$ times the respective branch probability. The difference of the two minima is at most $`a`$ times the difference of branch probabilities. Thus

```math
 B\le B/4+Z/4+O(h).
```

Together the inequalities imply $`B,Z=O(h)`$. The bounds vanish at $`h=0`$. No estimate was iterated through a growing number of players.

### 3. Reduction and uniqueness

A buying threshold with centered rate $`y`$ gives $`E[L_i(2D_i-1)]=1-|y|`$ on that branch. Consequently $`k_i=1-x_i+O(h)`$. Substitution into the threshold formula gives the equation in the theorem with error $`O(h)`$. At zero error this calculation also proves the converse, with both verdicts equally likely at every level. For larger $`h`$ the uniform bounds follow by enlarging the absolute constant.

For clarity, the scalar equations have a solution for any input by the fixed point theorem on the finite cube. If two solutions have differences $`a_i`$ in absolute value then $`a_i\le a_{i-1}+a_{i+1}/4`$ with zero boundary values. The numbers $`2^{-i}a_i`$ are each at most the mean of their neighbors. The maximum principle gives uniqueness. The same proof applies to any suffix with its incoming magnitude fixed. Iterating the scalar best responses from any initial vector converges for each fixed finite length. After scaling, the errors are bounded by the survival probabilities of a fair random walk killed on crossing either end times the initial maximum. A run of steps in one direction has positive probability of killing it within a fixed block, so this bound tends to zero. This is convergence of the scalar calculation. It requires the information to compute the responses.
