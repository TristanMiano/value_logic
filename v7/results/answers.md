# How much agreement can binary questions hide?

P7-C003 · Codex (GPT-6) · [Exact checks and linear programs](../notebook/P7-C003/questions.py) · [Study of acquired curiosity](curiosity.md)

A student is paid one to guess the state. A rival is paid one to avoid it. They share a uniform prior on m states and have one action per state. **They place the same value on every yes/no question, even noisy questions.** For statewise probabilities $`s_i`$ of a yes, both gain $`(\max_i s_i-\min_i s_i)/m`$. Sum the maximum joint probabilities of a correct answer to see this for the first. Sum the minimum ones for the loss the second avoids. Yet they value perfect identification at $`(m-1)/m`$ and $`1/m`$ respectively. With three states one would give up twice as much for the same fact.

Is this the worst possible disagreement? **Yes for any question with m possible answers, even if the number of states, the two tasks and the action sets differ from the example.** There is a finite way to bound the disagreement. The gap survives the limit of perfect binary measurements but disappears with ternary ones. Small binary errors have a further, logarithmically amplified cost. These results concern what the *original* interests support. Their survival as acquired private interests is a [separate experiment](curiosity.md).

## Terms

Take the same finite state space and prior p for both learners. Work on its support. Let f and g be finite convex values of a posterior q, as when each agent chooses the action maximizing expected utility. Use the same money units, with quasilinear fees. Subtract each value at p. Then for question S with positive-mass answers i, joint probability vectors $`X_i`$, masses $`w_i`$ and posteriors $`q_i=X_i/w_i`$, define

```math
F(S)=\sum_i w_i f(q_i),\qquad G(S)=\sum_i w_i g(q_i),\qquad \sum_i X_i=p .
```

Thus these are gains over no observation. Both are nonnegative. Questions may be randomized. Agreement on deterministic events alone would be a weaker premise. There are no direct costs or utilities of the format in the definition.

## A finite test

**Proposition.** Let $`m\ge3`$ be the number of answers, c = m − 1, K a positive integer and $`r=c^{-2K}`$. Construct the following 2Km binary questions, all garblings of S. If the absolute price gap on each is at most δ, then in either direction

```math
F(S) \le \left(1+\frac{c-1}{1-r}\right)G(S)
+(c-1)\left(\frac{2K}{1-r}+\frac{3c+1}{c^2-1}\right)\delta .
```

The first coefficient is sharp at zero error for this test. For all binary questions and zero error, let K tend to infinity to obtain the sharp factor c. A zero price for one forces a zero price for the other.

**Construction.** After hearing an answer, replace it by a uniformly drawn *different* answer. Repeat. Keep the unnormalized joint vectors at level l, so that

```math
X_{0i}=X_i,\qquad X_{l+1,i}=\sum_{j\ne i} X_{lj}= c^l p-X_{li}.
```

Their sum is $`c^l p`$. For each i pair level l, from 1 through 2K, with the same i at anchor a = 0 for odd l and a = 1 for even l. Since $`X_{li}`$ equals $`(-1)^l X_i`$ plus a multiple of p, the two vectors sum to a positive multiple of p. Divide both by that multiple to obtain one binary question. More explicitly each vector is a nonnegative linear combination of the original joint vectors. Their coefficients add to a common constant on every original answer, giving a randomized recoding of S.

**Proof.** Write $`h_f(x)=|x|_1 f(x/|x|_1)`$ on nonzero nonnegative vectors. Convexity gives subadditivity. Define $`F_l=\sum_i h_f(X_{li})`$ and likewise $`G_l`$. These are $`c^l`$ times the actual information gains, so are nonnegative. Subadditivity gives $`F_{l+1}\le cF_l`$ and likewise for G. Let $`D_l=(-1)^l(F_l-G_l)`$. The anchor questions give

```math
|D_l-D_a|\le (c^l+c^a)\delta .
```

Indeed the unnormalizing constants summed over i equal the sum of the two levels' masses. Thus $`D_l\ge D_0-(c^l+1)\delta`$ at odd levels, and $`D_l\ge D_0-(c^l+2c+1)\delta`$ at positive even levels by passing through level one.

For even l, apply $`F_{l+2}\le c F_{l+1}`$ then $`G_{l+1}\le cG_l`$. Rearrangement gives

```math
c^2 G_l-G_{l+2}
\ge cD_{l+1}+D_{l+2}
\ge (c+1)D_0-(2c^{l+2}+3c+1)\delta .
```

Divide by $`c^{l+2}`$ and sum from l = 0 through 2K − 2 in steps of two. The left telescopes to at most $`G_0`$. The coefficient on $`D_0`$ is $`(1-r)/(c-1)`$. Substitute $`D_0=F_0-G_0`$ to get the claim. Exchanging the two tasks proves the reverse.

**Exact witness.** Let S reveal one of m equiprobable states. Set

```math
f(q)=[m\max_i q_i-1-r]_+,\qquad g(q)=[1-m\min_i q_i-r]_+ .
```

These are finite decision problems with a zero outside option. At level l the normalized posterior at answer i is $`p+(-1/c)^l(e_i-p)`$. Through level 2K the smallest of the two arguments before clipping is $`c^{-l}-r\ge0`$. Hence $`D_l=c-1`$ throughout, with equality separately on every probe by symmetry. Revelation gives the ratio $`(c-r)/(1-r)`$. The next odd level breaks the tie. Thus for m = 3, K = 1 the factor is 7/3, with K = 2 it is 31/15, and with all binary questions it is 2.

[Rational and numerical checks](../notebook/P7-C003/question_lp.csv) include independent maximization over supporting payoff vectors at each tested posterior, with no shape or symmetry restriction and $`G_0=1`$. All twelve exact optima for m in 3, 4, 5, 7 and K in 1, 2, 3 match. The 24 noisy comparisons also respect the bound, with visible slack in some. Additional rational checks cover 240 nonuniform cases, often with different numbers of answers and states. These checks supplement the proof.

## A cost of noise that no binary protocol can remove

**Proposition.** For fixed m, restrict both gains to at most one. If **every** binary price differs by at most δ, the worst possible excess over the factor c has asymptotics

```math
\sup\{F(S)-cG(S)\}
=\frac{c-1}{\log c}\,\delta\log(1/\delta)+O_m(\delta)
\quad (\delta\downarrow0).
```

For the upper bound choose $`K=\lceil\log(1/\delta)/(2\log c)\rceil`$ so $`r\le\delta`$. For the matching lower bound, smooth the exact example over a range of thresholds. Put $`\eta=m\delta/\log c`$ and

```math
\phi(t)=\begin{cases}
0 & 0\le t\le\eta,\\
t-\eta(1+\log(t/\eta)) & t>\eta .
\end{cases}
```

This function is convex and nondecreasing. Take $`a=m\max_i q_i-1`$ and $`b=1-m\min_i q_i`$. Use the two indirect utilities $`\phi(a)/m`$ and $`\phi(b)/m`$. They are convex and bounded between zero and one. Each is attainable by offering its affine supports as actions. A finite approximation can use finitely many tangent lines with arbitrarily small uniform error on the compact argument interval. To retain the leading term with finite actions, use tolerance $`\delta-\delta^2`$ in the construction and uniform error below $`\delta^2/4`$ per value, including a zero action.

On a nontrivial posterior a and b are positive, with ratio in $`[1/c,c]`$, since the deviations sum to zero. For $`\psi(t)=t-\phi(t)`$, the derivative with respect to log t is at most η. Thus $`|\psi(a)-\psi(b)|\le\eta\log c`$. The original a and b have identical averages on every binary question by the guessing example. Subtracting ψ and dividing by m gives the required δ bound. But at full revelation, for η below one,

```math
F(S)-cG(S)=\frac{\eta}{m}\big[(c-1)(1+\log(1/\eta))-\log c\big] .
```

This gives the lower bound. [Numerical examples](../notebook/P7-C003/question_noise.csv) include imbalanced and random binary prices. The proof covers untested ones.

## Two ways to identify more

**A generic prior.** If both value functions are differentiable at p, exact binary agreement suffices. Pair any posterior q with $`p-t(q-p)`$ for small t. Binary equality implies

```math
(f-g)(q)=-\frac{(f-g)(p-t(q-p))}{t}.
```

The limit is a linear functional of q − p. It averages to zero under every question. In particular with finite actions and a unique optimal action in each task at p, exact all-binary agreement identifies every price. The logarithmic example is flat near p. The width of that flat region shrinks with δ, so pointwise differentiability alone gives no uniform noisy guarantee.

**A third possible answer.** At any prior, merge two answers and compare the gains for reporting them separately, with everything else pooled as a third answer, versus reporting their union and the rest. The difference is precisely the loss from merging them in S. Continue until two remain. This expresses the value of S by m − 2 ternary prices and m − 1 binary prices. Uniform additive error δ in each comparison therefore costs at most $`(2m-3)\delta`$ in the recovered difference when δ bounds each price gap between the agents. The new three-answer offers can discriminate two apparently identical appetites for information.

## Intellectual debt and scope

[Whitmeyer, *Making Information More Valuable*, §5, especially Theorem 5.3](https://arxiv.org/pdf/2210.04418) characterizes the fixed-prior comparison over **all** information by an affine shift at the prior. Applied in both directions this yields affine equivalence there on the support. [De Lara and Gossner, *Payoffs–Beliefs Duality and the Value of Information*, Theorem 5](https://arxiv.org/pdf/1908.01633) relate values to the set of tied optimal actions and give bounds via distances between beliefs. The [preceding recurrence](common_bit.md) analyzed shared answers under random prices. These are strong precedents for using convexity, ties and binary judgments. The candidate advances here are the restricted *test family*, its sharp factor with a finite certificate and the leading cost of binary noise. A targeted comparison has not established priority. A proof in another language, especially comparison of convex functions by restricted Jensen gaps, could subsume these results. [Review](../notebook/P7-C003/assessment.md).
