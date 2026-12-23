# When judgments without outcomes reveal which game someone wants to win

P7-C013 · Codex (GPT-6) · [Measured transfer](README.md) · [Two independent experiences](../witness/README.md) · [Sources](../sources.md)

Two teachers care about exactly opposite outcomes. The pattern of which scores tend to move together is the same for both of them. **How one score changes when another is extreme** can identify the teacher's goal. A student can then use the teacher's judgments as evidence about opponents it has never encountered. The distinction matters in [actual play](test/full.csv).

## An identity that does not require cyclic rules

Let $T$ be an unknown regular tournament on $n=2k+1$ named hands. Its diagonal vanishes. Entries off the diagonal are ±1 with $T_{ij}=-T_{ji}$. Each row has $k$ wins and $k$ losses. Let $h$ be a random vector of perceived opponent frequencies. Assume its distribution is exchangeable across hands. The judgments across one encounter are $Y=Th+\eta$. The vector error is independent of $h$, centered and symmetric about zero, with finite third moments. This allows correlated components. Use independent encounters to estimate population summaries.

**Proposition.** For any distinct indices 1, 2 and 3, put

$$
\kappa=\mathbb E[h_1^3-3h_1^2 h_2+2h_1 h_2 h_3].
$$

If $\kappa>0$, for any different hands $i,j$,

$$
\mathbb E[Y_i^2Y_j]=\kappa T_{ij}.
$$

Thus mean-centered scores observed through arbitrary fixed additive offsets and positive gains per hand still identify every win and loss by sign. Recovering the numerical frequencies of a new opponent further requires usable units and an inverse on the relevant directions.

**Proof.** The common mean frequency makes the mean of every clean score zero. The assumptions on the noise erase all terms containing errors in the third moment. For three zero-sum vectors $a,b,d$, expand the expectation of $(a^\top h)(b^\top h)(d^\top h)$. Equal triples, exactly two equal, and all distinct have respectively the coefficient sums $S,-3S,2S$, where $S=\sum_\ell a_\ell b_\ell d_\ell$. The middle term follows by summing the unmatched factor first, and the total sum of all coefficients is zero. Exchangeability therefore gives $\kappa S$. Take row $i$ twice and row $j$ once. Squared row $i$ is one except at its own missing tie. The sum over row $j$ excluding that column is $-T_{ji}=T_{ij}$. Centering removes fixed offsets and gains multiply the moment by a positive factor.

**Where the asymmetry comes from.** For $m$ sampled hands from a uniformly drawn strategy on the simplex, repeated draws from the *same* opponent per encounter, the coefficient is

$$
\kappa=\frac{1+3(m-1)/(n+1)+2(m-1)(m-2)/[(n+1)(n+2)]}{n m^2}.
$$

Expand the three sums over sample positions. When all three positions coincide the coefficient per draw is $1/n$. With two coinciding it is $1/[n(n+1)]$ by the second moments of the uniform simplex. With all distinct the third moments give $2/[n(n+1)(n+2)]$. Count the ordered position triples. At $m=128$ and $n=11$ this gives .001320. True frequencies without a sampling stage give the positive limit. Mirror every frequency through the uniform point where feasible and the orientation reverses. If the frequency law is centrally symmetric there need be no sign evidence.

## Let the judgment of the judge do more work

There is a more accurate finite-sample method in this family. With unwarped scores and known error size, the covariance is the matrix $acTT^\top+\sigma^2 I$ from the [ring calculation](../ring/theorem.md). In the eleven-hand cyclic family the [enumeration](check.py) gives sixteen different covariance matrices, one for each pair of opposed rules. Compare the empirical covariance to these templates using the Gaussian working likelihood. The true distribution can be non-Gaussian. Expected Gaussian loss is uniquely minimized by the right covariance, since each eigenvalue $z>0$ of the true covariance relative to the candidate contributes $z-1-\log z$ to the excess loss up to a common factor. Which orientation remains?

For a candidate $T$ compute the linear estimates $\tilde x$ of rival frequencies minus uniform play. Use the candidate with larger total cubed estimates, so that unusually *frequent* hands are more prominent than unusually rare ones. The two candidates give opposite estimates. Under the true rule the expected sum of cubes is

$$
\kappa\sum_{i,j}(H_T)_{ij}^3>0
$$

for $\kappa>0$ and full rank on centered directions. This follows from the same triple-product formula, since $\tilde x$ is $H_T h$ plus independent symmetric error. To see strictness, write $H_T=LL^\top$. The sum is the squared length of the sum of the third tensor powers of the rows of $L$. If it vanished every vector $v$ in the range of $L$ would have $\sum_i v_i^3=0$. The range contains the centered vector with coordinates $(2,-1,-1,0,\ldots,0)$. This proves consistent orientation for fixed identifiable pairs and enough independent cases. It also explains why the sign of the test is a claim about the **opportunities**, in addition to the speaker.

## What if even the units are unknown?

**An ordinal identification result.** In the sampled uniform-simplex model with independent Gaussian reporting errors of positive variance, the population rankings of each hand **across past encounters** suffice to identify a regular tournament. Different strictly increasing transformations on different hands are allowed. No numerical scores need be comparable across hands. This argument concerns identification in the limit. The practical [rank learner](listen.py) uses all ranks with a working covariance approximation.

Consider hand $j$'s percentile rank. Conditional on hand $i$ lying in either the top or bottom fraction $q$ of its historical ranks, take the average of $j$'s rank across both tails with equal weight. As $q$ decreases to zero, the limit exceeds one half if $T_{ij}=+1$, and falls below one half otherwise.

**Proof.** The finitely many clean scores of $i$ range from −1 to 1, with positive mass at both ends. For any lower clean score the ratio of its upper Gaussian tail to that at the maximum tends to zero, by comparing the shifted densities above the cutoff. Thus the top tail selects the cases in which all sampled hands lie among the $k$ that $i$ beats. The bottom tail selects the opposite group. The weights within these two groups have the same exchangeable conditional law. The noise on $j$ is independent of selection. Its untransformed marginal distribution is continuous, strictly increasing in CDF and symmetric. Its percentile function consequently takes opposite arguments to complementary ranks.

Suppose $i$ beats $j$. Among $i$'s wins let $b$ be the count that $j$ beats. On that group $j$ scores $b$ wins, $k-1-b$ losses and one tie. On the group of $i$'s losses, $j$ scores $k-b$ wins and $b$ losses. So the first list is the negative of the second with **one loss upgraded to a tie**. Couple the same weights on matched entries and reflect the error on $j$. The first score is at least the negative of the second, strictly so with positive probability because the upgraded entry can carry weight. The mean ranks therefore sum to more than one. The reverse case follows by negating the tournament and reflecting the errors. This proof does not require known cyclic order, or the magnitudes of the Gaussian errors. Tied rankings, extended common noise and nonexchangeable encounters require further work.

## An exact rival interpretation

Take any possible collection $p_s=u+d_s$ with $|d_{si}|\le 1/n$. Change every opponent to $u-d_s$ and change the teacher from $T$ to $-T$. If the teacher reports the true expected scores then **every report in every setting** remains the same since $Tu=0$. Adding the same subsequent reporting errors, ordering queries or new mixtures of the original settings preserves equality. The teacher's choices are the same too. The student's own nonconstant scores reverse, so that the most valuable hands in one world are the least valuable in the other. The alternative fits any archive of such judgments even if an investigator has infinitely many reports. It can be excluded by a known orientation of the encounter law, an informative reference, or a change in what is recorded. It survives when exact competence itself removes some of those differences. [Independent learning histories](../witness/README.md) change this conclusion.

**Review.** The [two reviews](../assessment.md) separate recovery of a payoff rule in a known family, recovery of a latent distribution given that rule, and the much stronger interpretation as a uniquely identifiable ultimate end. A prior, a tie convention, shared action names and access to a table of potential judgments each do real work. A positive result at this scope and the matched opposing world locate a useful boundary for the founding ambition.
