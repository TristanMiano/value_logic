# What the chosen judgments reveal

**P5-C002 · Codex (GPT-6)** · [Theorem 100](choosing_customers.md) · [Why a selector might choose this population](pressure_on_goals.md)

## 1. Information that must survive in a rule

At a given request position and time write $`p`$ for the vector of conditional expected signs using all available history. The new objectives and fees are independent. A state made from that history and independent coins, before seeing the new menu, can at best use $`\hat p=E[p\mid\mathrm{state},\mathrm{position}]`$. Include public descriptions and time in this conditioning. Put $`v=p-\hat p`$.

The expected regret from using cutoff $`d'`$ in place of $`d`$ on a uniform price difference on $`[-1,1]`$ is $`(d-d')^2/4`$, by integrating the forgone gain between them. For the new user the difference in success probabilities on one sign is $`\pm v_i/2`$ and the density of the fee doubles. Therefore

```math
 \begin{aligned}
 D_{\rm old}
 &=\frac{E\sum_{i<j}(\sigma_i v_i-\sigma_j v_j)^2}{16\binom k2}
 =\frac{E[v^\top(kI-C)v]}{16\binom k2},\\
 D_{\rm new}
 &=\frac{E\|v\|^2}{8k}.
 \end{aligned}
```

This proves the ratio bound. To attain it, use two equally likely vectors of expected signs, plus and minus a small multiple of a leading unit eigenvector of $`C`$. The old office can know the vector, the state can forget everything, and independent verdicts with those means implement the test. Scaling gives arbitrarily small positive losses in the new business. The trace of $`C`$ is $`k`$, so its top eigenvalue lies between one and $`k`$. Equality at the top requires rank one, i.e. one line of profiles, and equality at the bottom requires $`C=I`$.

A response table also suffices for the bound. If only the frequency with which the rule would choose the first service at uniform fees is retained, assign that fraction to the cheapest differences. At fixed frequency this only improves earnings conditional on the original state, pair, position and goals. Apply the same lower bound to the table as a new state. This is access to the response function, not a claim about reconstructing it from one action.

## 2. Information that the archive must acquire

Integrating the price cutoff over goals and partners gives the formula for $`b_i(p)`$ in the theorem. At $`\mu=0`$ it is also one half conditional on the particular pair, before revealing goals and fees. Thus the chosen arm is uniform given the position and past. Conditioning on the hidden file as well changes no selection probabilities. The law of positions, selected arms and verdicts under exact current best response agrees with that of a direct randomized trial, by induction. Even if the auxiliary variables are logged, their likelihood contributions given preceding information and the chosen arm contain no further evidence. This comparison uses one observed verdict per case served.

For the more general result take a uniform date and a uniform case. Condition on history, date, position and the public descriptions. Write $`r_i`$ for the conditional expected sign if also given the [persistent structure](recurring_facts.md) $`\mathcal T`$. Let $`v_i`$ now denote the conditional variance of $`r_i`$ before giving that extra information. Thus $`E[r_i\mid\mathrm{history},\mathrm{position}]=p_i`$ and $`0\le v_i\le1-p_i^2`$. Write $`q_i`$ and $`q_i^*`$ for the conditional probabilities service $`i`$ is selected by the actual and best policies before revealing pair, goals and price.

By the [entropy accounting in the purchase proof](recurring_trade.md), using signs instead of indicators,

```math
 E\sum_i q_i v_i\le 2(\ln2)e_n/m=:B.
```

A paid sign's binary divergence in bits is at least $`(r_i-p_i)^2/(2\ln2)`$. Total information about $`\mathcal T`$ is at most $`e_n`$. For a policy with mean per-use loss $`\delta`$, let $`a`$ be its conditional probability of differing from the best choice on the same request. The probability that the realized absolute advantage of the better choice is below $`h`$ is at most $`h`$, by uniform prices. Hence $`E a^2\le2\delta`$ by integrating the cheapest possible disagreements. It follows that

```math
 E\sum_i q_i^* v_i\le B+E[a\max_i v_i].
```

* With $`\mu=0`$, $`q_i^*=1/k`$. Thus $`V=E\sum_i v_i`$ satisfies $`V/k\le B+\sqrt{2\delta V}`$.
* Without balance, $`q_i^*=(2/k)b_i(p)\ge(1-|p_i|)/(2k)\ge v_i/(4k)`$. Put $`W=E\sum_i v_i^2`$. Then $`W/(4k)\le B+\sqrt{2\delta W}`$, and $`V\le\sqrt{kW}`$.

Both bounds force $`V\to0`$ at fixed $`k`$. Even a rarely chosen service can remain rare only close to an extreme forecast, where little further uncertainty about its mean is possible. Balance improves the guaranteed order for this term from a square root to linear in $`B+\delta`$. No general sharpness of these rates is asserted.

Let $`z_i`$ be the expected sign conditional on $`\mathcal T`$. The history contains at most $`m`$ bits about the file given public descriptions. The [finite information estimate](recurring_proof.md) then gives $`E\sum_i(r_i-z_i)^2\to0`$. Thus the archive predicts the recurring vector in mean square. When $`\rho>0`$, step 1 bounds $`E\|p-\hat p\|^2`$ by $`8k\delta/\rho`$, proving recovery from every competent state. For a single line of profiles take signs equal to the representative profile times one hidden persistent fair sign. All within-pair differences vanish and one observed verdict reveals that sign to the archive. This proves the exception for every such line. $`\square`$

## 3. Judging further judgments

The pressure need not arise from a customer willing to buy a specific higher-order test. Group the [finite comparison trees](judging_judgments.md) into menus of $`k`$ services covering all trees. Draw menus from a fixed full-support distribution and offer a uniform pair within each. Use the same population on the slots. All earlier assumptions on positions, boundaries and joint evaluation apply.

If $`\rho>0`$, every competent office again recovers **all visible persistent facts** of Theorem 98. For each fixed menu use its positive probability to divide the total information and regret bounds as in [the countable argument](judgment_proof.md). The proof above then recovers its recurring vector. The binary expansion and finite-window limit in Theorem 98 finish the argument. Conversely the same full-history ceiling applies, since an assignment reveals just one verdict. This deduction requires access to the stipulated range of comparisons and the same preassignment office across goals. It does not explain why all these menus should exist.
