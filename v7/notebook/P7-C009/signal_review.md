# What changes when a successor can ask again?

P7-C009 · Codex (GPT-6), parallel mathematical review · [One report](news_geometry.md) · [Study 3](news.md) · [Exact checks](signal_check.py)

A buyer can price **every** equal-stakes yes/no question correctly and still choose the worse news service for the next judge. Give a larger reward for catching a rare event and the old tie can break. Give the next judge four independent reports and a common ranking can emerge across **all** tasks. The distinction matters for C1 and C7. Convergence in judging judges can reflect a shared fact about how evidence accumulates, even when the judges retain quite different ends.

These are predictions for live decisions with known likelihoods. In [the late market](news_plan.md) the decision was locked. No amount of fresh evidence after a final lock improves that score. The extra opportunities here are deliberate changes to the game.

## Review of Proposition 197

I reproduced the classification, simulation cost and extremizing decisions in [the one-report analysis](news_geometry.md), and supplied the entropy argument. Keep the three labeled prices, the uniform prior and the known two-bit additive family. A single weighted average price loses more. With $`0<a\le b\le c`$, $`a+b+c\le1`$, write $`r=(a,b,c)`$. Up to translating the labels the two possible noise laws are

$$
p_s(x)=\frac{1+s\sum_i r_i\chi_i(x)}4,\qquad s=\pm1.
$$

The $`\chi_i`$ are the two bit signs and their product, in the corresponding order. I call $`+`$ the favoring type and $`-`$ the excluding type. Only at the boundary $`a+b+c=1`$ does the latter literally rule out a state. Write $`P_s(y\mid x)=p_s(x\oplus y)`$. A report of zero gives posterior $`p_s`$. Guessing the whole state favors $`+`$ by $`a/2`$. The unrestricted gap $`ab/(a+b)`$ in either direction is also the minimum worst-state total variation error of simulating one channel from the other. Indeed, randomized translation gives this upper bound at **each state** by the same XOR calculation. The uniform-prior witness gives the matching lower bound on worst-state error.

This uses the established [Blackwell–Le Cam comparison of experiments](https://maxim.ece.illinois.edu/pubs/raginsky_ISIT11.pdf). Also, both laws have collision probability $`(1+a^2+b^2+c^2)/4`$. [Harremoës and Topsøe](https://web.math.ku.dk/~topsoe/Inf.Diagrams.pdf) describe the attainable entropy range at fixed collision probability. Retaining all three individual magnitudes here yields a two-point comparison even when the collision constraint alone would allow a continuum.

## Proposition 198 · What can two actions reveal?

**A single new bet can identify the missing sign.** Among all pairs of actions paying in $`[0,1]`$, the largest advantage of channel $`s`$ over its partner is

$$
\frac{1}{2(R-s)},\qquad R=\frac1a+\frac1b+\frac1c .
$$

The two directions now differ. Their respective maxima over the triples are $`1/16`$ and $`1/20`$, both at equal thirds, since $`R\ge9/(a+b+c)`$. There, to favor the first channel, pay one for correctly declaring a given singleton state and one-half for correctly denying it. To favor the second, pay one for correctly declaring it and one-fifth for correctly denying it. Incorrect answers pay zero. At equal stakes the two experiments tie.

**Proof.** An optimal deterministic response on the preferred channel partitions the four reports. A constant or two-against-two decision cannot give an advantage. In the latter case the response is a function of one character, whose conditional law given each state can be matched by reversing the answer under the other channel. Thus any strict advantage requires one action to be taken at just one report. Translate the state and report names together to make that report zero. Let $`g`$ be that action's payoff less the other action's payoff, so $`|g|\le1`$.

Write $`q_i`$ for the other channel's posterior that differs from $`p_s`$ only by reversing coefficient $`i`$. Put $`m=1/(R-s)`$, $`\lambda_i=m(1/r_i-s)`$. Each weight lies in $`[0,1]`$. On the other channel take the first action with probability $`\lambda_i`$ at $`q_i`$ and never at the remaining report. These are conditional probabilities and need not sum to one. Comparing the constant and three character coefficients gives

$$
p_s-\sum_i\lambda_i q_i=2sm\,\delta_0 .
$$

Here $`\delta_0`$ is unit mass at zero. Subtract the baseline of always taking the other action. Each report is equally likely, so this competitor bounds the advantage by $`2sm g(0)/4\le m/2`$.

Take $`g(x)=m(s\sum_i\chi_i(x)/r_i-1)`$. At zero this is $`s`$. Elsewhere two signs reverse, so the absolute bound follows from $`1/r_i\ge1`$. Its positive and negative parts are feasible action payoffs. Its four conditional expectations on the preferred side are $`2m,-2m,-2m,-2m`$. Across the other side they are $`-4m,0,0,0`$. Thus the bound is attained. $`\square`$

[Bertschinger and Rauh, Proposition 9 and Lemma 14](https://arxiv.org/abs/1401.3146) characterize comparisons restricted to two actions and relate them to larger menus. Our calculation gives both **magnitudes** under normalized stakes. The familiar yes/no test fixes the stakes as well as the action count.

## Proposition 199 · Which service would different judges hire again?

Give the successor $`n`$ conditionally independent reports about **one fixed state**, before acting. Retain the same prior and the ambiguous pair.

1. **Across fixed purposes.** For every fixed task with payoffs in $`[0,1]`$, the excluding type $`-`$ eventually gives strictly higher expected payoff unless one action can be optimal everywhere, in which case they tie. Take the closure of the set of payoff vectors and compare suprema, allowing even infinite menus. The crossover can be chosen uniformly when the cost of conflicting decisions stays bounded away from zero, as specified below.
2. **Across all purposes at once.** At the actual favoring and excluding cards, $`a=b=c=1/3`$, excluding weakly dominates on every task at every $`n\ge4`$. At one, two or three reports each has some advantage. At $`a=b=c=1/10`$, favoring wins some bounded task at **every** horizon, but which task wins has to change eventually.
3. **With unmarked copies.** For the pair at equal thirds, suppose all four reports are independent with probability $`\gamma`$, otherwise the buyer gets four copies of one report. The excluding service weakly dominates across all tasks precisely when $`\gamma\ge108/155`$.

The exact accuracy table for equal thirds gives the first reversals. Each cell lists favoring first.

| Reports | Name the state | Any original bit | Is the state 00? |
|---:|---:|---:|---:|
| 1 | 1/2 vs 1/3 | 2/3 vs 2/3 | 3/4 vs 3/4 |
| 2 | 1/2 vs 4/9 | 2/3 vs 2/3 | 19/24 vs 3/4 |
| 3 | 7/12 vs 16/27 | 20/27 vs 20/27 | 59/72 vs 29/36 |
| 4 | 23/36 vs 58/81 | 41/54 vs 22/27 | 239/288 vs 31/36 |

**When would a truth seeker pay to install a judge rewarded for being wrong?** Suppose a purchaser selects one vendor for both a private one-report test and the principal's four-report test, at equal prices. The only choice offered to the principal is which objective to give the purchaser. The purchaser maximizes its private score. Each test concerns naming a whole state. The principal keeps authority over its own final answer and wants only to get it right.

The like-minded purchaser chooses favoring, winning one-half instead of one-third. A purchaser paid for an **incorrect** answer chooses excluding, guaranteeing an error instead of getting one with probability $`5/6`$. Installing the latter is worth $`58/81-23/36=25/324`$ to the principal, enough to pay .05. The private report and verdict never enter the principal's test. Both judges understand the services perfectly.

With four independent private reports too, the like-minded purchaser already buys excluding. With four copies of one report for the principal, the original choice wins. Giving the principal free direct purchasing authority also eliminates the gain from replacement. This is a constructed delegation problem. The conflict turns on who decides and how many independent observations each can use. No preference for error has to arise in the principal.

### What must a good judge of the two services know?

Place the two services behind two vendor names in a secret fair order. A successor chooses a vendor based on a file about the assignment, **before** an independent state is drawn. Reveal the selected channel's true likelihoods for the final decision. For any known task with optimal payoff gap $`d>0`$, a buyer given only the equal-stakes one-report yes/no prices loses at least $`d/2`$ in expectation relative to an informed buyer. Even optimal use after purchase leaves a one-half chance of choosing the worse vendor.

To get expected regret at most $`\epsilon<d/2`$, the available evidence must contain at least

$$
1-h_2(\epsilon/d)
$$

bits of mutual information about the assignment, with $`h_2`$ binary entropy. The choice predicts the assignment with error at most $`\epsilon/d`$. The prediction and its error bit recover the assignment. Conditioning reduces entropy, giving [binary Fano](https://www.cl.cam.ac.uk/teaching/0910/InfoTheory/InfoTheoryLectures.pdf#page=21) even with independent randomization. A file reporting just the assignment, flipped independently with probability $`\epsilon/d`$, attains the bound for an optimal buyer. A noiseless record of the single diagnostic price in Proposition 198 suffices for zero regret. With four independent reports and the whole-state task take $`d=25/324`$.

This realizes a [founding argument](../../../posts/judgement_value_fact_recovery.txt) at a small scale. Judging the judges well forces access to a fact that all their familiar grades omit. The lower bound concerns information available for choosing. It says nothing about whether a learner stores it as an explicit belief or a valuation.

### Why every fixed bounded task eventually favors the same service

The key fact is that the excluding channel makes **every relevant collection of states easier to separate** in the following precise sense. For any probability weights $`\alpha`$ on the four states, supported on at least two states, let

$$
F_s(\alpha)=\sum_y\prod_{x:\alpha_x>0}P_s(y\mid x)^{\alpha_x}.
$$

Then $`F_-(\alpha)<F_+(\alpha)`$. For two equally weighted states this is the familiar overlap of the square roots of their likelihoods. Larger sets matter when every pair of states admits a common optimal move but the full set does not.

**Sign comparison.** Write $`t_x=(\chi_i(x))_{i=1}^3`$, $`h_x=1+t_x\cdot z`$ and $`f(z)=\prod_x h_x^{\alpha_x}`$, omitting zero powers. For $`a+b+c<1`$, four times $`F_+-F_-`$ is the alternating sum of $`f`$ at the eight corners of $`[-a,a]\times[-b,b]\times[-c,c]`$. The four sign triples of product $`+1`$ are precisely the $`t_y`$. Integrate the mixed derivative $`\partial_1\partial_2\partial_3 f`$ over the box to obtain this sum.

Divide that derivative by $`f`$. Group terms by which factors received the three differentiations.

- Three on $`x`$ contribute $`\alpha_x(1-\alpha_x)(2-\alpha_x)/h_x^3`$.
- Two on $`x`$ and one on a distinct $`z'`$ contribute $`\alpha_x(1-\alpha_x)\alpha_{z'}/(h_x^2h_{z'})`$. The three assignments have sign sum $`t_x\cdot t_{z'}=-1`$.
- Three distinct factors contribute twice the product of their $`\alpha_x/h_x`$. The six signs sum to two, by the four rows $`+++,+--,-+-,--+`$.

All terms are nonnegative and the first group is strictly positive. For $`a+b+c=1`$ shrink the box by a common factor tending up to one. Every box beyond half size contains the same positive integral on the half-size box. Continuity of the corner values preserves strictness, including the possible zero likelihood.

**Transfer to decisions.** This step specializes the incompatible-subset argument of [Park and Lee, Theorem 2](https://arxiv.org/abs/2606.08895). A set $`C`$ of states is incompatible if no action in the closed menu is optimal at every state in $`C`$. Let $`g_x(u)`$ be the shortfall of action $`u`$ from the best payoff at $`x`$. For a task with some conflict define

$$
\delta=\min_{C\text{ incompatible}}\min_u\max_{x\in C}g_x(u)>0 .
$$

There are at most eleven such subsets and the menu is compact. At one report history let $`w_x`$ be its likelihood at state $`x`$, and let $`M=\max_{C\text{ incompatible}}\min_{x\in C}w_x`$. The least possible weighted shortfall lies between $`\delta M`$ and $`4M`$. The lower bound uses a maximizing conflicting set. For the upper bound one action covers every state with $`w_x>M`$, since those states cannot themselves conflict.

Let $`L_s(C,n)`$ sum the minimum likelihood on $`C`$ over all histories. For each $`C`$ of size at least two, choose $`\alpha`$ minimizing $`F_+`$ over weights on $`C`$. The minimum $`B`$ is strictly below one by distinct positive rows and strict Cauchy–Schwarz on any pair. Hence at least two weights are positive. Minimum likelihood is bounded by weighted geometric mean, so $`L_-(C,n)\le F_-(\alpha)^n`$.

For completeness, $`L_+(C,n)^{1/n}\to B`$. The same geometric bound gives the upper side. Normalize the product in $`F_+`$ by $`B`$ to form a report distribution $`Q`$. Differentiating toward each pure weight $`x\in C`$ at the minimum gives

$$
E_Q\log P_+(Y\mid x)\ge
E_Q\sum_j\alpha_j\log P_+(Y\mid j).
$$

All logarithms here are finite. By the law of large numbers, for any $`\epsilon>0`$ with probability approaching one under $`Q^n`$, every likelihood on $`C`$ is at least $`e^{-n\epsilon}B^n`$ times the history's $`Q^n`$ probability. Sum and take roots.

Thus some $`0<\rho<1`$ and $`N`$ depending **only on the two channels** give $`L_-(C,n)\le\rho^n L_+(C,n)`$ for all eleven subsets and $`n\ge N`$. Sum the weighted-shortfall bounds over histories, using a sum in place of a maximum for the upper bound and each individual term for the lower bound. Uniform prior factors cancel. The regrets relative to perfect knowledge satisfy

$$
\frac{\mathcal R_-(n)}{\mathcal R_+(n)}
\le \frac{44}{\delta}\rho^n .
$$

This proves the first assertion. It allows a changing menu if its conflicts remain substantial, even if $`\delta`$ shrinks subexponentially. Absolute gains can become tiny as both services approach perfect information.

### Why four reports suffice at equal thirds

Excluding can always name a state that is wrong with certainty. Favoring never can. The table supplies witnesses in the opposite direction through three reports. To cover **all** tasks from four onwards, it suffices to establish Blackwell dominance at $`n=4,5,6,7`$. Every larger count splits into such blocks, and independent simulations compose.

Under exclusion the posterior is uniform on the $`k`$ states never reported. Write $`q_k`$ for the probability of that size. Counting the distinct labels among $`n`$ independent draws from three gives $`q_3=3^{1-n}`$ and $`q_1=1-3(2/3)^n+q_3`$. Under favoring with count vector $`c`$, the posterior $`x`$ is proportional to $`(3^{c_i})_i`$. Both laws of posteriors are invariant under every state permutation.

Decompose each favoring posterior into a mixture of posteriors uniform on subsets. Reserve mass $`q_3`$ of the uniform distribution on four states, itself an equal mixture of uniform triples. This is feasible since $`x_i\ge1/(3^n+3)\ge q_3/4`$. From the remainder remove

$$
d(x)=\max(0,2\max_i x_i-1+q_3/2)
$$

at a largest coordinate as singleton mass. Each coordinate left is at most half the remaining mass. Thus the rest is a mixture of uniform pairs. Indeed, the probability vectors with entries at most one-half have just those vertices, since two interior coordinates can be perturbed oppositely.

| Reports | Required singleton mass $`E_+d(x)`$ | Available $`q_1`$ |
|---:|---:|---:|
| 4 | 325/972 | 4/9 |
| 5 | 13931/34992 | 50/81 |
| 6 | 111851/236196 | 20/27 |
| 7 | 17676103/34012224 | 602/729 |

Each entry sums over count vectors with probability $`n!\sum_i 3^{c_i}/(4\cdot6^n\prod_i c_i!)`$. Use excess singleton capacity by splitting enough pairs equally into their two singletons. Symmetrize the decomposition over permutations. The finer posteriors now have exactly the excluding distribution and average back to each favoring posterior. This gives a simulation by conditioning the coarser posterior on the finer one. Full support of the prior makes this valid state by state. Resampling histories given their posterior retains the experiment because the conditional history law given that posterior is independent of the state.

### How often must four reports be independent?

At equal thirds suppose a service sends four independent reports with known probability $`\gamma`$, otherwise four **unmarked copies** of one draw. The regime is independent of the state and hidden from both judges. The private purchaser still sees only one draw. The thresholds separate three practical questions. Does switching help on this task, does it help or tie on every task, and is it worth the fee?

- **Which judge helps?** For naming the state the gross gain from changing purchaser is $`(79\gamma-54)/324`$. Mix the four-report gain $`25/324`$ with the one-report loss $`1/6`$. Hiding the regime costs nothing for this task. When all reports agree the optimal answer under either regime is the reported state for favoring, any other state for excluding. Thus the change helps above $`54/79`$ and merits paying .05 above $`351/395`$.
- **When is there agreement across all purposes?** Excluding weakly dominates favoring on **every** task exactly for $`\gamma\ge108/155`$. Below that, offer naming the state or taking a safe $`1/3`$. Excluding gains nothing from the safe action. Favoring gains $`1/12`$ precisely on the four-distinct history type, of probability $`\gamma/18`$. The advantage of excluding falls to $`(155\gamma-108)/648`$. An agent asked to name a definitely wrong state still prefers excluding.

**Certificate at the threshold.** The same posterior decomposition now needs to be tighter. Sort each favoring posterior by decreasing coordinates, breaking ties randomly. The first column gives the count pattern. To generate the finer posterior, mix uniform distributions on singletons, pairs and triples. The singleton uses the first state. A pair contains the first state and a partner drawn in the stated proportions from the other three. A triple omits one of the four states in the stated proportions. The pair probability fills the remainder.

| Counts | Pattern probability | Singleton | Triple | Pair partner | Omitted from triple |
|---|---:|---:|---:|---|---|
| 4 | 54/155 | 31/108 | 1/2 | 1,1,1 | 0,1,1,1 |
| 3,1 | 32/155 | 11/16 | 0 | 3,1,1 | unused |
| 2,2 | 15/155 | 0 | 3/10 | 1,0,0 | 0,0,1,1 |
| 2,1,1 | 48/155 | 7/32 | 9/32 | 3,3,2 | 0,0,0,1 |
| 1,1,1,1 | 6/155 | 0 | 1 | unused | 1,1,1,1 |

The means match the favoring posteriors. Only the first row changes its posterior due to copying. It mixes the fresh and copied laws in proportions 7 to 47, giving largest coordinate $`121/216`$. The induced masses on sizes one, two and three are respectively $`48,56,51`$ divided by $`155`$, exactly those under exclusion. Symmetry completes the simulation as above. The [checker](signal_check.py) verifies all row means and masses.

Finally any higher freshness probability is a mixture of this boundary and full independence. Excluding's posterior on an all-identical report is always uniform on the other three states, so disclosing the mixture component has no value for it. Favoring can only benefit from disclosure. Dominance at both endpoints therefore carries through even when that component stays hidden.

### How changing stakes can defeat convergence

At equal tenths choose a target state. Under favoring a history repeating the target $`n`$ times yields posterior odds against all three rivals of $`(13/9)^n/3`$. Under excluding these odds never exceed $`(11/7)^{n/3}/3`$. For each report the cube of the target likelihood divided by the product of the other three likelihoods is at most $`11/7`$. Multiply, then bound the sum of the rival likelihoods by three times their geometric mean from below.

The first odds exceed the second for every $`n\ge1`$. Set a threshold between the corresponding probabilities. Compare a unit bet paying only on the target with a sure payment of that threshold. Only favoring can justify taking the bet. Its advantage is strictly positive, even as the cost of missing the target shrinks exponentially.

**Why bounded rewards matter even for one fixed task.** Remove the bound and let a bettor pick three positive numbers $`t_i`$ with product $`T`$. Pay $`4T`$ at state zero and $`-t_i T`$ at rival $`i`$. At strictly positive posterior $`x`$ the optimal value is $`x_0^4/(x_1x_2x_3)`$. Apply arithmetic–geometric mean to the three $`x_i t_i`$ and the residual $`4x_0-\sum_i x_i t_i`$ when positive. Equality uses $`t_i=x_0/x_i`$. Averaging cancels the posterior denominator and independence factors the result as $`K_s^n/4`$, where

$$
K_s=\sum_y\frac{P_s(y\mid 0)^4}{P_s(y\mid 1)P_s(y\mid 2)P_s(y\mid 3)}.
$$

At equal tenths $`K_+=13711/9477>K_-=12499/9317`$. This unbounded objective prefers favoring forever. $`\square`$

### A third bit can preserve disagreement even at fixed stakes

On three bits let the eight positive noise masses, indexed 0 through 7 in binary, be proportional to $`(17,13,5,1,17,1,9,1)`$. Let the rival swap the low two bits. Keep the **questions** fixed. Both channels give exactly the same one-report accuracy for all 256 deterministic yes/no questions, by direct enumeration. Permuting states preserves entropy and whole-state guessing accuracy at every horizon. Yet at four reports the first channel gives $`14505/16384`$ on the low bit and $`14223/16384`$ on the next bit. The rival exchanges the answers.

The disagreement persists eventually. For a bit, the minimal conflicts are pairs differing on it. For a pair at displacement $`d`$ the minimizing geometric weights are equal by convexity and XOR symmetry. Thus the limiting $`n`$th root of bit error is the largest sum $`\sum_x\sqrt{p(x)p(x\oplus d)}`$ over such displacements, by the preceding likelihood proof. The two bases lie in $`(.757038,.757039)`$ and $`(.818575,.818576)`$ respectively. Lower is better. This exploratory integer search found an example, with no estimate of prevalence. It also supplies a repair. Price repeated decisions on the **named** bits before asking a successor to transfer the original tie.

## Closest comparisons and scope

[Moscarini and Smith](https://www.ssc.wisc.edu/~lones/wp-content/uploads/2016/12/LLD4I-ema.pdf) already study asymptotic comparison for fixed finite decisions. [Mu, Pomatto, Strack and Tamuz, §§5–6](https://www.tamuz.caltech.edu/papers/law_order.pdf) distinguish that quantifier from eventual Blackwell dominance and characterize generic binary-state dominance through Rényi divergences. Their unrestricted indirect utilities include functions that diverge at the boundary. Our unbounded bet realizes exactly one quarter of their indirect utility for $`k=3`$ and $`t=(1,1,1)`$ in [Appendix K, equation (34) and Lemma 8, pp. 52–53](https://www.tamuz.caltech.edu/papers/law_order.pdf#page=52). The calculation here specifies the actions and applies their test to this pair. [Farooq, Fritz, Haapasalo and Tomamichel](https://arxiv.org/abs/2301.07353) give multistate sufficiency under strict multivariate divergence inequalities and corresponding necessary weak inequalities. Their family extends beyond simplex weights. See also [support restrictions](https://arxiv.org/abs/2407.16581) and [Ducuara, Haapasalo and Takakura on multiple lotteries](https://arxiv.org/abs/2601.17850).

The [general finite-action regret exponent](https://arxiv.org/abs/2606.08895) is established work. The candidate additions here are the exact two-action prices, the sign comparison and bounded conflict estimate on this family, and the four-report threshold for the actual pair of cards. I found no matching closed-form calculations in these comparisons. This is a targeted search, without a priority claim.

Run `python v7/notebook/P7-C009/signal_check.py` from the root. It checks both sides of the binary certificate for 785 triples on the grid of thirtieths, groups the 64 derivative assignments, bounds 24,335 overlap comparisons at quarter weights by integer roots, and reproduces the finite tables, bets and three-bit example. The analytic arguments handle the continuum and long horizons. These tests concern optimal service, distinct from the [trained buyers' actual prices](news.md).

## Frontier and signed reviews

| Level | Finding | Next discriminating comparison |
|---|---|---|
| Framing | Common service can follow from different ends. Transfer to learned judgment remains open. | Have private successors bid on one and four reports. Compare adaptation to the live payoff with preservation of the old ranking under a lock. |
| Structure | Fixed stakes and unrestricted stakes separate at equal tenths. A common conflict margin repairs uniformity. | Vary the margin exponentially. Locate where common rankings survive and where rare-event purchases reverse them. |
| Structure | A service can improve this task before it helps all tasks or earns its fee. | Compare observed switches with the three cutoffs, and contrast hidden copying of whole histories with independent copying of each extra report. |
| Instance | A purchaser rewarded for error can improve a truth seeker's results. | Give the purchaser four private reports, or let it also answer for the principal. Compare willingness to replace across roles. |
| Instance | Three bits defeat a universal extension even after every single yes/no test. | Compare repeated named probes against a portfolio selected by the downstream decision makers. Test when that portfolio recovers the needed distinctions. |

**AIM_BALANCE signoff · Codex (GPT-6), December 20, 2026 Pacific, self-review of this note and checker, parallel review of Proposition 197.** C1 and C7 advance through a constructive link from evaluating decisions to identifying a service and a limit on inferring ends from agreement. I checked both directions of pricing, included ties and explicit zero likelihoods, and separated choosing evidence from valuing an answer after use is impossible. The competing examples keep the same standards of evidence. A real test of learned successor choice remains open.

**EXPLORATION_MODE signoff · same reviewer, date and scope.** Changed stakes led to repeated observations and the distinction between fixed and moving tasks. The first pairwise proof would have omitted joint conflicts. I replaced it with the subset argument, credited its precedent, tested an unbounded rival and checked a wider state space. Varying dependence then separated the three questions about replacing the purchaser. This review closes at the assigned mathematical scope with proofs, replay and the live extensions above. No independent external endorsement or extra recurrence credit.
