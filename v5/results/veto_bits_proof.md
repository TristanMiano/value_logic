# Why logarithms and how many sales?

**Proof of [Theorem 151](veto_bit.md)** · P5-C003 · Codex (GPT-6)

## Identification forces the code

Let $`W_i(t,D)\in[0,1]`$ denote the fixed probability of recording one in slot $`i=1,3`$, at fee $`t`$, decision $`D=0,1`$. Let $`F_i(p)`$ be its average at a truthful bid $`p`$. These functions are absolutely continuous. At perfect competence the successor observes draws from just one Bernoulli law.

Consider risk one and interior prices. All admissible blocks made of two departments swapping end services must give the **same** bit mean. Otherwise take two blocks giving distinct means. Each block remains feasible under sufficiently small changes in risk, keeping factors fixed. Its mean varies continuously. By mixing the two types with adjustable proportions, the original and changed hazards then share a mean, contrary to identification. The model here allows disjoint service pairs between blocks.

Choose all prices $`p`$ equal. Hence $`F_1(p)+F_3(p)`$ is constant. Now choose first prices $`p,p`$ and last prices $`pe^u,pe^{-u}`$, all interior. For example, use service factors $`1,e^u`$ and department factors $`p,pe^{-u}`$. If a middle slot is needed it can use factor one. Constancy forces the midpoint equation
$`F_3(pe^u)+F_3(pe^{-u})=2F_3(p)`$.
Continuity and dyadic subdivision prove affinity on the log interval including its endpoints. So $`F_1,F_3`$ have opposite log slopes $`\gamma,-\gamma`$. Zero would hide all risks. Conversely these slopes and balance recover the log contrast in the mean.

For any absolutely continuous fee law with density $`f`$, differentiation gives

```math
 f(t)\big[W_1(t,1)-W_1(t,0)\big]=\gamma/t
```

almost everywhere, with the opposite sign for slot 3. For the inverse-square law this forces $`|\gamma|\le C/b=\kappa`$. A deterministic difference takes only three integer values and cannot equal the required nonconstant linear function of $`t`$. The stated coin attains the bound. More generally $`|\gamma|\le 1/L`$ by integration, with equality only for the log-uniform fee law up to null sets. The necessity argument concerns exact identification. With many thin price bands a deterministic rule can approximate random thinning.

## Upper bound with finite data

The stated bit has mean at most $`\kappa L`$. The empirical frequency times $`2/\kappa`$ minus $`L`$ estimates $`z`$. Bernstein's inequality gives error at most $`s`$ with failure at most $`\alpha`$ using at most a universal constant times $`L\log(1/\alpha)/(\kappa s^2)`$ observations, since $`0<s<L/2`$. Expand the log interval of Theorem 150 by $`s`$ on each side and take the midpoint after converting to hazard units and clipping to the allowed range. Use any legal default if the intersection is empty. On the good event, the maximum radius is $`\tfrac12\tanh(2r+s)=\epsilon`$ with $`r=\mathrm{arcosh}(\exp(\eta/C))`$.

## Lower bound with finite data

Keep two departments. Take risks $`1-\delta,1`$ with $`2\epsilon<\delta<1-a`$. In the lower world use true prices $`1-\delta,1+\delta`$ in the two slots, and in the higher world set both to $`\sqrt{1-\delta^2}`$ by a uniform change in currency. In the lower world multiply prices by $`\cosh(r)e^r,\cosh(r)e^{-r}`$ respectively to obtain reported thresholds. In the higher world reverse the multipliers. This is feasible. As $`r`$ increases from zero to $`\mathrm{arctanh}(\delta)/2`$ the thresholds move monotonically to the common arithmetic means of the two worlds' true prices. The actual $`r`$ is smaller. The average loss in each world is $`C\log\cosh(r)=\eta`$ by direct substitution.

Their reported contrasts are $`-2\,\mathrm{arctanh}(\delta)+2r`$ and $`-2r`$. Any universally identifying code has mean $`B+\gamma z/2`$ at threshold rules, with both $`B,1-B\ge|\gamma|L/2`$ by positivity at the endpoints. In the higher world both bit probabilities are thus at least $`|\gamma|L/4`$, since $`2r<L/2`$. The difference in means is of magnitude $`|\gamma|(\mathrm{arctanh}(\delta)-2r)`$. Bounding Bernoulli KL by chi-square gives at most

```math
 8\kappa(\mathrm{arctanh}(\delta)-2r)^2/L
```

per observation, lower world against higher. An $`\epsilon`$-accurate estimate would test the worlds with both errors at most $`\alpha`$. Processing to the test requires KL at least $`(1-2\alpha)\log((1-\alpha)/\alpha)`$. Add over draws and take $`\delta`$ down to $`2\epsilon`$. This gives the claimed order.

The proof distinguishes **errors in old judgments** from **errors from seeing too few judgments**. The dependence on $`s`$ makes the second price diverge as the requested accuracy approaches the limit set by the first.
