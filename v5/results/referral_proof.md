# Why the transferable facts are exactly these

**P5-C002 · Codex (GPT-6)** · [Theorem 110](referrals.md) · [Price example](referral_price.md)

Use the conventions in the statement. Denote the two infinite streams of judgments by $`X`$, public descriptions by $`Y`$, and the joint persistent field by $`\mathcal C`$. All fields include null sets. Work at a uniform date, with $`H`$ the preceding public history including the date and public block. Take a separate uniform start and read functions at that shift. Each fixed finite list of windows fits except on a vanishing fraction of starts. Throughout, taking a fixed finite list first and only then passing to a limit suffices. Errors on the rest of a countable menu distribution can always be bounded by its omitted mass times a fixed bound on loss.

## 1. Both results become public. What can the archive learn?

Let $`T`$ be the current transaction record. Conditional on $`H`$, starts, menus, roles and referral flag, compare its law to the same conditional law when also given $`\mathcal C`$. On average the divergence of the latter from the former, in bits, is at most $`e_n/m`$. This follows by summing the chain rule over rounds and using [the block information bound](recurring_proof.md). The current design variables are fresh. Once given the hidden block, descriptions and independent coins, one can simulate the whole business. Consequently the expected variation distance between the two laws tends to zero.

For this comparison, replace the two choices by the best responses for $`H`$ and the applicable current information. Use these **same** decision functions under both laws. Under the original distribution the probability of changing either choice tends to zero. Indeed conditional disagreement probability $`a`$ costs at least $`a^2/2`$, since the mass within distance $`h`$ of a cutoff is at most $`h`$. Couple until the first disagreement, so any later change of advice is harmless. Conditioning additionally on $`\mathcal C`$ and then averaging gives the same bound on the probability of changing the transcript. The replaced laws are therefore still close on average.

Under these replacements, even conditional on the entire file, the first index is uniform over the menu. The second is uniform even given that index, its result and any advice, because customers are independent and balanced. This uses [Theorem 100](choosing_customers.md) at the two offices separately and requires no accuracy of their forecasts under the augmented law. Project the transcript onto the chosen indices and their true signs. Each pair of indices has mass $`1/k^2`$ under both laws. Hence for any fixed menus of positive probability, the laws of **each** pair of signs given $`H`$ and given $`H,\mathcal C`$ approach one another in expected variation. One can average out the flag and roles here, even if $`\gamma`$ varies.

For finite products $`a`$ on A, $`b`$ on B, including constants, let $`z_f=E[f\mid\mathcal C]`$. The preceding argument and [the local information bound](recurring_proof.md) give

```math
 E[ab\mid H]\longrightarrow z_{ab}
 \quad\text{in squared mean}.
```

Here and below conditioning includes the test addresses. Indeed the message $`H`$ carries at most $`2m=o(n)`$ bits about the file given the public sequence. Even when served early, the advice is simulated from the first result and fresh coins. Thus $`E[ab\mid H,\mathcal C]`$ tends to $`z_{ab}`$ in that norm. Every joint finite sign product has the form $`ab`$. Expansion of pattern indicators and finite-window approximation as in [Theorem 98](judgment_proof.md) now prove recovery of all of $`\mathcal C`$. For **any** bounded external $`V`$ the same argument gives

```math
 \|E[V\mid H]-E[V\mid\mathcal C]\|_2\to0.
```

First project onto the infinite judgment and public sequences, since history is simulated from them. Approximate that projection in squared mean by finite-window functions, and use contraction. This proves the claimed ceiling for the archive.

## 2. The decision rule reveals conditional dependence

Fix A. Its state, prepared before roles are assigned, gives responses for A as first judge and also as second judge with each possible referral. Fix a menu and role, including the particular advice context where applicable. Let $`p`$ be the vector of best expected signs conditional on $`H`$ and these inputs. Current menu prices, options and purposes are independent. Given the state and an offered pair and goals, the frequency $`q`$ of choosing the first offered option over fees and action coins implies a cutoff $`2q-1`$. Putting all the choices at the cheapest differences can only improve profit. Thus conditional loss is at least one fourth the squared error of this cutoff relative to the optimal one.

The linear map from $`p`$ to optimal cutoffs has squared norm on any vector $`v`$ equal to $`\|v\|^2/(2k)`$ when averaged over goals and pairs, by [the pair calculation](choice_proof.md) with $`C=I`$. Least-squares projection of the response cutoffs onto this image, inversion and clipping therefore give estimated means with average squared error at most **eight times** the conditional regret. This is a fixed function of the rule and the current inputs. It does not require the public archive for the inversion.

For one A test $`a`$ and one upstream B test $`b`$, use the A rule to recover the following three forecasts. Expectations here are at a fixed history, start and pair of menus, averaging over the unobserved file and independent reporting noise. Write $`S`$ for the early sign whose mean given $`b`$ is $`\beta b`$.

```math
 u=E[a\mid H],\qquad
 u_\pm=E[a\mid H,S=\pm1],\qquad
 q_\pm=\Pr(S=\pm1\mid H).
```

The first forecast uses A in the first role. For the other two specify B's chosen index as well as its menu. Conditional on $`H`$, B's choice is independent of the file before the result is obtained and independent of A's state coins. Hence the only evidence it brings about $`a`$ beyond $`H`$ comes through $`S`$. The first-role squared error averaged over histories and A states is $`O(\delta)`$ for fixed menus. Conditional on B going first and relay occurring, outside a set of histories and starts of vanishing mass, B chooses the specified index with probability at least $`1/(2k)`$. Its best response would choose with probability $`1/k`$ and its conditional mean loss is $`O(\delta/\gamma)`$. On this good set the integral of

```math
 q_+(\widehat u_+-u_+)^2+
 q_-(\widehat u_--u_-)^2
```

is $`O(\delta/\gamma)`$ by the response bound. The constants may depend on the fixed menus. These arguments also work with $`\gamma`$ varying. Exceptional sets here and below can be discarded in a proof of convergence in probability. The reader need not identify them.

The three forecasts suffice even though A may have forgotten the marginal probabilities $`q_\pm`$. Set $`x=u_+-u`$, $`y=u-u_-`$. The identity $`u=q_+u_++q_-u_-`$ gives

```math
 \beta\,\mathrm{Cov}(a,b\mid H)
 =\mathrm{Cov}(a,S\mid H)
 =\frac{2xy}{x+y}.
```

Take the right side to be zero for a zero denominator or opposite signs. Indeed $`x=q_-(u_+-u_-)`$ and $`y=q_+(u_+-u_-)`$. At a null branch one may assign any bounded forecast. The extended formula is Lipschitz with constant two in each argument, by the partial derivatives on either same-sign quadrant and continuity elsewhere.

Apply this formula to the estimates, divide by $`\beta`$ and clip to $`[-1,1]`$. For $`\beta\le1/2`$ both weights are at least $`1/4`$, so the error on the good set tends to zero in squared mean by $`\delta=o(\gamma\beta^2)`$. For $`\beta>1/2`$ first restrict to weights at least a fixed $`s>0`$. If instead one weight is smaller, the forecast on the common side differs from $`u`$ by at most $`2s`$. The absolute formula is at most twice the smaller absolute difference, including for the estimates. Thus the rare side can cost at most $`O(s)`$ plus errors on the well-observed forecasts. Send $`s`$ to zero. Boundedness upgrades convergence in probability to squared mean.

By step 1 we have recovered from A alone, for every fixed pair,

```math
 z_a\quad\text{and}\quad
 c(a,b)=z_{ab}-z_a z_b.
```

Taking all possible responses here is an information statement about an implementing state. One observed choice would not provide the response table.

## 3. A complementary pair measures the other office's unrelated facts

The field generated by the public sequence and A's own $`z_a`$ is exactly $`\mathcal C_A`$. To see why conditioning on the larger $`\mathcal C`$ makes no difference to A's marginal predictions, take an event $`F\in\mathcal C`$ and all its shifts in the block as a message. They have conditional entropy $`o(n)`$ given all public descriptions. Use [step 2 of the information proof](recurring_proof.md) on the **A process only**, giving its own persistent field as well. That step needs only the mutual information bound given the public sequence, which here follows from the message entropy even for an external event. The residual $`a-E[a\mid\mathcal C_A]`$ is asymptotically orthogonal to the shifted indicator of $`F`$ at a uniform site. By stationarity this inner product is constant and hence zero. This proves $`z_a=E[a\mid\mathcal C_A]`$. Pattern expansion and approximation give the field equality. The same holds for B.

All the following calculations are on the underlying infinite process. Write $`f_t`$ for the shift by $`t`$. Fix an A test $`a`$ and B tests $`b,d`$. Then

```math
 \|c(a_t,b_t d)-c(a_t,b_t)z_d\|_2\longrightarrow0
 \qquad (t\to\infty).
```

Indeed for $`f=ab`$ or $`f=b`$, condition $`f_t`$ on all public descriptions and the joint past through the last fixed offset used by $`d`$. The resulting projection approaches $`z_{f_t}`$ in squared mean norm by stationarity and reverse martingale convergence to the joint remote past. Multiply by $`d`$ and condition down to $`\mathcal C`$. This gives $`z_{f_t d}-z_{f_t}z_d\to0`$ in that norm. Subtract the two identities, multiplying the second by $`z_{a_t}`$. Crucially, $`b_t d`$ is itself an available B comparison.

Let $`c_t=c(a_t,b_t)`$. From step 2 the A state in the limit can supply both entries of

```math
 \frac1T\sum_{t=1}^T c_t^2,\qquad
 \frac1T\sum_{t=1}^T c_t\,c(a_t,b_t d).
```

By the mean ergodic theorem and the last estimate, these tend in squared mean to $`g`$ and $`g z_d`$, where $`g`$ is the projection of $`c_0^2`$ onto the invariant field. Thus $`z_d`$ is available wherever $`g>0`$. Rigorously, the completed field of the recovered quantities contains these limits, hence their ratio there. One can first work at fixed finite $`T`$, approximate measurable functions of finitely many bounded estimates by continuous ones in squared mean, and then take the approximation limit. No finite office must identify a nonzero covariance with a universal tolerance.

The union of $`\{g>0\}`$ over the countably many pairs is exactly $`D`$ modulo null sets. Indeed on the invariant complement all their covariances vanish almost surely, and finite products span the indicators of all finite patterns. Conversely independence forces all such covariances to vanish on the invariant event $`D^c`$. The A rule therefore reveals $`D`$ and, on it, every $`z_d`$. This gives all joint moments by $`z_{ad}=c(a,d)+z_a z_d`$, and hence all of $`\mathcal C`$ there. On $`D^c`$ the local means still recover $`\mathcal C_A`$. This proves compulsory recovery. The argument for B interchanges the offices.

## 4. Can an office actually erase the rest?

For fixed parameters, define ideal response tables from the preceding limits. Use local conditional means when first or without advice. For an incoming bit $`s`$ from test $`b`$, the ideal A forecast is

```math
 \frac{z_a+s\beta z_{ab}}{1+s\beta z_b}
```

when the denominator is positive. On $`D^c`$ simply use $`z_a`$, including at null inputs. Fill any other null input arbitrarily in range. The table uses only $`\mathcal G_A`$. At a uniform start, for each fixed pair, these means approach the actual best forecasts in squared mean weighted by their branch probabilities. This follows from step 1 by continuity away from zero denominators. Where a limiting denominator vanishes the corresponding branch has vanishing integrated mass. The same argument works for the B table.

The tables cannot be given to the offices by an oracle. Use the following two legal policies together. Before each round **sample** the ideal table at all in-block positions from its conditional distribution given the actual history to date, independently at the two offices. Use the indicated cutoffs. These policies are defined by induction on past rounds, using the true law. For each office the sampled table and the actual history have the same joint law as the ideal table and that history. Conditional on history the two tables are sampled independently of the file and each other. The probability of any particular upstream choice is at most one, so the weighted forecast bound just used suffices for the follower too.

To avoid circularity in invoking step 1, observe that these cutoff policies give exactly uniform choices of services conditional on each offered menu before seeing the pair, goals and fees, regardless of the sampled forecasts. Conditional on the first result the second index is still uniform. The archive proof therefore applies **without** a regret assumption. It follows that these policies have vanishing average regret, first on finite menus then on the whole distribution. This construction concerns existence and may be computationally expensive.

Finally let $`M`$ be the sampled A table and $`M^*`$ the ideal one. Include the date, public block and independent query position on both sides. By conditional independence, projecting $`V`$ onto $`M`$ is equivalent to projecting $`E[V\mid H]`$ onto $`M`$. The latter projection has the same norm as for $`M^*`$, which uses only $`\mathcal G_A`$ and independent indices. By step 1 and contraction the limiting upper bound on this norm is $`\|E[V\mid\mathcal G_A]\|_2`$. The compulsory recovery already proved attains the corresponding squared-error lower limit on performance. In particular any indicator outside the field retains positive residual variance. This proves exactness simultaneously for all fixed uses.

With no informative early signal, step 1 is unchanged. Only the local means enter current forecasts. The same sampling construction with just those means proves the stated local limit, and the first-role argument forces it. $`\square`$
