# A stationary timetable that is easy to describe under the right theory

**P5-C002 · Codex (GPT-6)** · [Theorem 105](price_of_model.md) · [Attainment and prior comparisons](teaching_rule.md)

## 1. Choose a law, then draw a file under it

Use the lengths $`N_j`$ in the theorem. Choose a sequence of rows $`W_j`$, each of length $`L_j=N_j/N_{j-1}`$, comprising independent fair signs. Once chosen, **fix them forever**. They describe the law, separate from the random variables that generate a file. Beginning with a word of two positive signs, form each new word by concatenating signed copies of the preceding word according to its row. This is the generalized Morse construction.

Here is a stationary two-sided version. Draw a consistent sequence of uniform residues $`T\bmod N_j`$, using independent uniform mixed-radix digits. For integer $`i`$ define

```math
 a_j(i)=\left\lfloor\frac{(T+i)\bmod N_j}{N_{j-1}}\right\rfloor,\qquad
 X_i=Z\prod_{j\ge1}W_j[a_j(i)]W_j[a_j(0)],
```

with zero-based addresses and an independent fair sign $`Z`$. Only finitely many factors differ from one almost surely for every $`i`$. A digit change needs a crossing of a multiple of $`N_{j-1}`$, of probability at most $`\min(1,|i|/N_{j-1})`$. The series converges. Shifting the origin by $`t`$ replaces $`T`$ by $`T+t`$ and $`Z`$ by $`X_t`$, still a fair sign independent of the residues. This proves stationarity for every fixed sequence of rows.

Aligned blocks of size $`N_j`$ are copies of the level-$`j`$ word up to one overall sign, since all higher digits are constant there. A window of length $`N_{j-1}<n\le N_j`$ meets at most two such blocks. Its support has size at most $`4N_j`$, giving the asserted entropy bound. Length two satisfies the bound directly.

**Ergodicity.** Almost surely the absolute imbalance of signs in row $`j`$ tends to zero, by summable variances of their averages. Fix such rows and any bounded cylinder function of a fixed number $`l`$ of consecutive signs. Inside an aligned level-$`j`$ block its average differs from the average on an equal mixture of the preceding word and its negative, at internal positions, by at most a constant times the imbalance plus $`O(l/N_{j-1})`$. This ignores positions crossing a subword boundary and holds for either outer sign. In an arbitrarily long time average the two partial end blocks contribute a vanishing fraction for fixed $`j`$. Hence all long averages are uniformly close to that same number, with error going to zero as $`j`$ increases. By stationarity this is also true in comparison to the expectation. Apply this to the countable cylinder indicators and use their density to obtain ergodicity. No mixing rate is used.

## 2. A volume bound for pricing signs

At a fixed date, given a complete preceding transcript and a candidate sign file, let $`f`$ be the purchasing frequency averaged over fees and new coins on a given address and side $`s=\pm1`$. For the purpose of evaluating that decision the file is fixed, but it is unavailable to the rule. Earnings on this side are at most

```math
 \tfrac12(1+s X_i)f-\tfrac12 f^2
 =\tfrac18+\tfrac14sX_i+\tfrac18(2X_i g-g^2),\quad
 g=s(2f-1).
```

The inequality uses the cheapest fees first. Average over sides and use concavity to average their oriented $`g`$ values. Thus eight times the improvement over $`1/8`$ is bounded by $`n^{-1}\sum_i(2X_i g_i-g_i^2)`$ for a vector determined without the current address or goal.

Take $`n=N_j`$ and write $`L=L_j`$. Condition on all other rows, the residues and $`Z'=ZW_j[a_j(0)]`$. The last sign is independent of the unknown row. Then $`X_i=c_i W_j[a_j(i)]`$ with known signs $`c_i`$. Each digit occurs exactly $`n/L`$ times on the block. Average $`c_i g_i`$ within digits. By concavity the score above is at most

```math
 L^{-1}\sum_{l=1}^L(2W_l v_l-v_l^2)
```

for the resulting vector $`v`$, using $`W_l`$ now for the entries of this one row.

For any fixed $`v`$ the fraction of rows scoring at least $`z\in[0,1]`$ is at most $`2^{-LJ(\sqrt z)}`$, where $`J(x)=1-h_2((1+x)/2)`$. Indeed on the uniform distribution over the qualifying rows, let $`m_l`$ be the mean signs. Then $`L^{-1}\sum_l m_l^2\ge z`$ by completing squares. The log count is at most the sum of marginal entropies, bounded above by $`L[1-J(\sqrt z)]`$. Here $`J(\sqrt z)`$ is increasing and convex, as follows by expanding its derivative $`\mathrm{arctanh}(\sqrt z)/(2\sqrt z\ln 2)`$ or taking its limit at zero. The empty set needs no estimate.

## 3. Price the advice even if every old label is given away

Freeze the independent coins, earlier requests and fees up to a sampled date, keeping the present request and price fresh. For any fixed learner there are at most $`2^{b_j+m}`$ candidate response vectors at this date, as we vary the advice and the previous binary verdicts. Previous acts are determined under each branch. We can give away every previous result, including declined ones. In the volume bound take the union over this entire list. The conditional probability over the random row that **any** of them exceeds $`z`$ is at most

```math
 2^{b_j+m-LJ(\sqrt z)} .
```

The bound also holds after averaging the conditioning variables. For $`z>(1-2u)^2`$ it is summable in $`j`$ when $`\rho<1`$, since $`m=o(L)`$. Consequently for almost every fixed sequence of rows the probability under its own file law and independent randomization of such an excess tends to zero. This follows by summing the conditional probabilities over scales and taking expectation over laws. The score is bounded. Take a decreasing countable set of thresholds and intersect the probability-one sets for the specified list of learners. This proves the lower bound against full knowledge even for arbitrarily chosen advice. The case $`\rho=1`$ is immediate.

## 4. Can the rule lower its own standard by buying nothing?

The actual benchmark knows only the true law and the old evidence. Return to the purchased-label experiment. At the sampled date and position let $`p`$ be the true conditional probability of a positive verdict, $`b`$ the probability of buying averaged over both sides and fees, and $`A`$ the rule's conditional expected earnings. Include the state and old business, whose independent private coins give no extra evidence conditional on the public history under this fixed law. The gap between clairvoyance and the best current decision is

```math
 U=\tfrac12 p(1-p),\qquad E[b h_2(p)]\le H_2(X_{1:n})/m.
```

The second inequality counts the conditional information in each paid deterministic verdict. Now score a **modified current response** on exactly the same past. Wherever $`b\le\epsilon`$ replace the response by buying below one half, keeping all earlier actual choices. Else use the actual response. Let $`A'`$ be its earnings. This is a candidate vector covered by the volume proof, since the rule's own purchase frequency at the position is determined without the hidden row beyond its advice and history.

On the replaced portion $`A'-A\ge 1/8-\epsilon\ge U-\epsilon`$ because $`A\le b`$. Elsewhere $`E[U\,\mathbf1_{\{b>\epsilon\}}]\le H_2(X_{1:n})/(2m\epsilon)`$. Hence the mean actual shortfall from the current benchmark satisfies

```math
 E[1/4-U-A]\ge 1/4-E A'-\epsilon-
       \frac{H_2(X_{1:n})}{2m\epsilon}.
```

Take $`\epsilon`$ tending to zero slowly enough and apply step 3. This establishes the **same** lower bound on actual current regret. It rules out matching the informed office simply by refusing to create evidence. [The matching procedure](teaching_rule.md) needs only the paid verdicts.
