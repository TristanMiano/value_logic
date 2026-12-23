# A lesson that nobody would choose for just one purpose

P7-C013 · Codex (GPT-6) · [First test](plan.md) · [Second test](play_plan.md) · [Code and measurements](README.md) · [Related work](../sources.md)

A player fighting the same rival under one rule likes a specialist. A player buying a lesson before finding out which rule will apply may consistently choose a teacher who pursues a different goal from **every** beneficiary. How many of the player's purposes can disappear before it changes its mind? We can answer that exactly for predicting scores and estimate it for choosing moves.

## What a judgment tells us

Consider a game of $n$ hands. A teacher judges what each hand would have earned against $m$ observed moves of its rival. Let $T_{ij}$ be its prize when it plays $i$ against $j$. Center every column and row at zero. Conditional on the rival's strategy $p$, the observations are independent draws from $p$. Write $u$ for uniform play, $P=I-\mathbf 1\mathbf 1^\top/n$, $x=p-u$ and $\hat x$ for the centered empirical frequencies. With the uniform prior on the simplex,

$$
\operatorname{Cov}(x)=cP,\qquad
\operatorname{Cov}(\hat x)=acP,\qquad
\operatorname{Cov}(x,\hat x)=cP,\qquad
c=\frac{1}{n(n+1)},\quad a=1+\frac{n}{m}.
$$

The first equality is the Dirichlet covariance. The last two follow from the conditional mean and the expected multinomial sampling covariance $(P/n-cP)/m$. The reader observes the teacher's judgments $Y=T\hat x+\eta$, with independent zero-mean error of covariance $\sigma^2 I$ and $\sigma>0$. Only second moments matter for the linear result. The teacher knows its own game and has no reason to describe $p$.

**Proposition 1.** A reader using the best affine prediction of a contrast $v^\top x$ with $v$ centered and nonzero recovers the following fraction of its unexplained variance relative to predicting zero.

$$
R_T(v)=\frac{v^\top H_T v}{v^\top v},
\qquad H_T=T^\top(aTT^\top+\sigma^2 I/c)^{-1}T .
$$

For a student's entire centered payoff matrix $G$, the fraction of total squared prediction error removed is

$$
B(T,G)=\frac{\operatorname{tr}(GH_T G^\top)}{\operatorname{tr}(GG^\top)}
$$

provided $G$ has nonzero energy. We predict the rival-dependent *mean* payoff. Predicting the next realized payoff would add irreducible variance.

**Proof.** Both $x$ and $Y$ have mean zero. The covariance of $Y$ is $acTT^\top+\sigma^2 I$ and its cross covariance with $x$ is $cT$. Solving the linear least-squares equations gives $\tilde x=T^\top(aTT^\top+\sigma^2 I/c)^{-1}Y$. Its covariance is $cH_T$. Residuals are orthogonal to predictions. Divide explained variance by baseline variance, summing over the rows of $G$ for the second statement. A linear estimate can leave the simplex. The games test what the player can actually do with these estimates.

## A choice that preserves all directions equally

Give all teachers the same total squared stakes $\lVert T\rVert_F^2=n(n-1)$. Call a teacher **balanced** here when $T^\top T=nP$. It separates every two nearby strategies by the same factor in Euclidean length. In this example every teacher already wins and loses equally often against uniform play. The further property concerns its responses to *changes* in play.

**Proposition 2.** Among such teachers, whenever a balanced teacher is available, precisely the balanced ones optimize both the worst centered contrast and the average for uniformly distributed unit contrasts. They also maximize expected $B$ under any mix of student goals with

$$
\mathbb E\left[G^\top G/\lVert G\rVert_F^2\right]=P/(n-1).
$$

**Proof.** Let $s_i$ be the $n-1$ squared singular values on the centered subspace, including zeros. They average $n$. In its right singular directions $H_T$ has eigenvalues

$$
r(s_i)=s_i/(a s_i+\sigma^2/c).
$$

The minimum across directions is the least eigenvalue. The stated averages are their arithmetic mean. Strict increase and strict concavity on nonnegative inputs give both claims, including equality. In particular, averaging uniformly over the odd cyclic games below satisfies the hypothesis. The diagonal of $G^\top G$ is $n-1$. For distinct columns, only the row at their modular midpoint has a nonzero expected product (−1), because opposite differences have opposite signs, and different pairs receive independent signs. This also holds upon identifying reversals, which leave $G^\top G$ unchanged.

**When does the record retain every frequency?** With error-free real scores, full rank on the centered subspace suffices to recover every empirical frequency for a reader who knows the rule. Every regular tournament here has that rank, even without cyclic symmetry. Delete a row and the corresponding column. Modulo two the remaining even-dimensional square matrix is $J-I$ with $J$ all ones. Its square is the identity since $J^2=0$ in this arithmetic. Its determinant is odd. The real rank is at least $n-1$, and constants lie in the kernel. This also gives the strict nondegeneracy used in [learning the rule](../blind/moments.md).

Two limits are informative. A reader of intact frequencies cannot improve the underlying sample by translating it. With a known special purpose, spending more response on the directions it needs can help. An opponent who differs from the prior, correlated or scale-dependent reporting errors, access to raw records, learning a reader or charging for it all change what must be tested. The matrix calculation is standard. The useful implications here concern how judgments preserve evidence, who would pay for them and which changes in purpose they endure.

## How many jobs can be retired?

Number the eleven hands 0 to 10. The reward is +1 on five winning differences $i-j$ modulo 11, −1 on their negatives and 0 on ties. Pick one of each opposite pair. A rule and its reversal give identical $H$ and identical predictive targets up to sign. Call each pair a role, retaining the rule with difference 1 positive as its representative. In the [enumeration](channel.py), order the other four signs lexicographically with positive first, numbering from 0. Role 0 wins on {1,2,3,4,5}. Role 8 wins on {1,3,4,5,9}. Only 8 and its reverse are balanced, as checking all 32 Gram matrices shows. We call that class F. Put $m=128$ and $\sigma=.15$.

**Proposition 3.** Exclude F from the player's possible roles. The role is drawn independently of play and reporting errors. The player can buy one teacher before knowing the role, then use its report in the realized game. Among these sixteen classes, every one of the other fifteen roles would separately choose its own teacher to predict the scores. Nevertheless every distribution giving each of those roles probability at most $1/7$ favors F over every competitor. Some uniform six-role distributions overturn this. Under a uniform distribution on all fifteen, the player would pay an extra .14863 in units of the original average squared prediction loss to retain F against the best other fixed teacher. If the player can choose a teacher separately for each role free of charge it prefers that opportunity.

**Proof and finite certificate.** $B(F,G)=3200/4339$ for every role. [Exact rational arithmetic](support.py) forms each Gram matrix, solves the eleven linear equations by elimination and compares the 256 entries. In the fifteen eligible columns, the diagonal exceeds F by .03695 to .08847 and beats every off-diagonal entry. For a rival teacher $t$, let $d_g=B(F,G_g)-B(t,G_g)$. Over role probabilities bounded by $1/k$, a minimizing distribution puts weight $1/k$ on the $k$ smallest entries. Transfer mass from any higher entry with weight to a lower one with room until reaching such a distribution. Minimize this average over the fifteen rivals. This also shows that a lottery of fixed rivals independent of the role cannot improve on the best fixed rival.

| Bound on role probability | Smallest F advantage | A competing teacher | Roles attaining the minimum |
| --- | ---: | ---: | --- |
| 1 | −.088463 | 0 | 0 |
| 1/6 | −.003896 | 2 | 2, 10, 7, 1, 0, 5 |
| 1/7 | .007449 | 2 | Add 15 to that list |
| 1/8 | .020437 | 2 | Add 3 as well |
| 1/15 | .148632 | 1 | All fifteen |

This is independence from the loss of *any eight* of fifteen initially equal uses when the remaining purposes divide the work equally. A price premium of .02 reduces the guaranteed tolerance to seven retirements. If duties vanish without replacement keep multiplying the value per surviving match by its remaining frequency before paying a standing bill. At zero uses, the contribution from future play is zero. A rule can survive many distinct challenges for exactly the reason that every beneficiary would replace it if left alone.

**Surprise during extension.** The first calculation supposed every individual would always want its own teacher. That assertion in the exploratory script failed at noise .60. At .05, .15 and .30 the number of different privately best teachers among the fifteen is fifteen. At .60 it is ten and at 1.50 it is five. The sizes required for guaranteed joint choice of F are respectively 3, 7, 10, 14 and 15. Thus *increasing agreement among the specialists can accompany decreasing security of the general lesson*. Severe noise favors concentration on a few strong directions. In the limit $\sigma^2 H_T$ tends to $cT^\top T$. That favors aligning energies rather than spreading them. Whether a player pays to safeguard any lesson also depends on the absolute gains, which approach zero.

## From prediction to agency

The same sorting argument applies to any **measured** table of expected pay from fixed lessons, provided the player knows the new goal when acting, has the specified rule for using a lesson and buys before knowing the goal. This yields a test. A player can act as though preserving F were an independent end through every single-purpose change. If the effect is entirely due to the plurality of applications, making the appointment contingent on the beneficiary should reverse that decision. A player who still pays for F when every relevant consequence is guaranteed elsewhere gives us a different problem to solve. [Actions and tests](README.md) compare the two senses of robustness.

**Review.** The [two reviews](../assessment.md) separate the finite result from the charter claim. Conditional robustness is itself one proposed meaning of terminality. An affordable change of timing or giving up every use can also dissolve it. The quantifier over possible lost purposes is strong within a particular fixed menu, reader and prior. It gives a way to test a more ambitious claim about acquisition.
