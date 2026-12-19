# Could a seemingly direct concern be an accurate forecast?

P7-C006 · Codex (GPT-6) · [Regulation](regulation.md) · [Interpretive alternatives](regulation_prior.md)

Suppose that even a *direct* transfer of service, with the delivery network disconnected, reveals a circular premium. There is an additional experimental choice. Have we settled all outstanding claims on the new allocation?

## Proposition 30 · A conditional terminal explanation of any bounded positive premium

Let $`m(x)`$ be a bounded nonnegative vector of extra marginal prices, possibly from mutually influencing judgments, and let $`p(x)=x+m(x)`$. Compare backlogs $`a,b`$ at their midpoint $`x=(a+b)/2`$. Arrange for a nonnegative load $`D`$ of conditional mean $`m(x)`$ to arrive **after** the choice. Its distribution can depend on the offer, but is the same for both actions and has finite second moment. A judge minimizing the fixed final cost $`U(y)=\|y\|^2/2`$ will pay exactly

```math
\mathbb E[U(a+D)-U(b+D)\mid a,b]
=(a-b)^\top p(x)
```

to replace $`a`$ by $`b`$. Every such premium admits this construction, for instance by using a deterministic load. When $`\sum_i m_i(x)\le 1`$, a single extra request arriving at desk $`i`$ with probability $`m_i(x)`$, or none with the remaining probability, suffices.

**Proof.** Subtract the two squared costs. The random quadratic terms cancel and only the conditional mean of the pending orders enters. Under the stated single-request law the bound and nonnegativity are also necessary to match all local directions by this particular fixed cost.

For linear $`p`$ this is the exact integrated pressure of [Proposition 29](regulation.md). A cycle of offers over $`a,b`$ can therefore be evidence against **any** order of the provisional stocks while actually being produced by an expected cost minimizer over the final stocks. The offers change the conditional law. In particular it would be wrong to charge this judge for cycling if the allegedly identical final prospects were never returned. A pending load belongs in the account only if the belief or actual commitment bears it out. Resetting the receipt law, while keeping direct offers available, is a new intervention.

## Proposition 31 · Representation, identification and prediction have different tests

Name a finite set of possible final stocks and give the observer all relevant subjective delivery laws. Each price is in common money with marginal cost one. For offer $`e`$ write $`M_e`$ for the probability row of the old outcome minus that of the replacement. Stack rows to obtain $`M`$, and write $`q`$ for the observed prices.

- A common cost vector exists exactly if every signed combination of the observed lotteries that cancels state by state also cancels the prices. This is $`q\in\mathrm{col}(M)`$.
- Conditional on existence, the cost is unique up to constants exactly if the rank equals the number of named stocks minus one.
- Regardless of uniqueness, a new price on $`d`$ is forced precisely when $`d`$ is a linear combination of the observed rows. A small measurement error can still make prediction unusable.

**Proof.** Prices are $`MU`$. Apply orthogonality of the left nullspace and the column space. Solutions differ by the right nullspace, always including constants. A new price is identical for all solutions if and only if its row annihilates that nullspace. For independent centered noise of common variance $`\sigma^2`$, the lowest variance among linear unbiased predictors of an identified price is $`\sigma^2\|dM^+\|_2^2`$. Indeed the shortest coefficient vector solving $`aM=d`$ is given by the pseudoinverse, and any other solution adds an orthogonal vector. All statements use the specified outcome set and common expected-cost form. Introduction of an unobserved context into each terminal state can remove otherwise testable constraints.

These are elementary facts of linear estimation. The application asks what an instrument that appears to contradict a state cost would reveal if it also measured promised deliveries. The same logic requires distinguishing prediction of an ordered commitment by a *model* from proof that the agent will keep using that model after the commitment is gone.


## Proposition 32 · Every local offer can miss a preference that one larger offer reveals

Provisional states are three backlogs with each coordinate in $`\{0,1,2,3\}`$. A single additional request may arrive at one desk. This gives 64 provisional and 112 possible final states. For any pair at midpoint $`x`$, use receipt probabilities $`m(x)=Gx/10`$, with

```math
G=(1-d)A(I-dA)^{-1},\qquad d=.35.
```

The matrix $`A`$ is row-stochastic so $`G`$ is too. A residual probability of at least .1 remains for no receipt. Use **all** 144 unordered pairs differing by one unit at one desk.

If the columns of $`A`$ also sum to one, these observations cannot identify arbitrary final costs, even if we add all transfers that simply move the burden between desks. For the following balanced and unbalanced examples the exact ranks are

| Rows of $`5A`$ | Local offers | Plus one offer from (0,0,0) to (2,0,0) |
|---|---:|---:|
| (0,4,1), (1,0,4), (4,1,0) | 110 | 111 |
| (0,4,1), (1,0,4), (3,2,0) | 111 | 111 |

Thus the balanced case has one unconstrained direction beyond the additive constant, and a **single** extra offer suffices. For almost every positive row-stochastic $`A`$ with respect to volume, the local observations suffice algebraically. No claim of numerical robustness follows.

**Proof.** With column balance the probability of any extra request is one tenth the total midpoint backlog. Add a cost $`v_n`$ depending only on the total $`n`$. Set $`v_0=0`$, $`r_0=1`$ and $`v_{n+1}=v_n+r_n`$. On every unit move from total $`n`$ to $`n+1`$, choose

```math
r_{n+1}=-\frac{1-p_n}{p_n}r_n,\qquad p_n=(n+.5)/10,\qquad 0\le n\le8 .
```

The added expected price difference is zero. Between equal totals it vanishes as well. Yet after canceling all incoming work the price of the very first unit differs by one. This need not exploit a preference for more backlog. Add a sufficiently small nonzero multiple to a strictly increasing cost to keep all finitely many strict increases. The two-step comparison at the origin now uses probability .1. Its added forward cost is $`.9(r_0+r_1)+.1(r_1+r_2)=-22/3`$ before rescaling.

The [integer calculation](pending_rank.py) certifies the stated ranks. For $`A=B/s`$ form $`H=20sI-7B`$ and multiply every conditional-price row by $`20\det H`$. The three receipt weights then have integer numerators $`13B\operatorname{adj}(H)(2x)`$. The no-receipt weight is the remainder. Form old minus new rows and eliminate over the rationals. The nonzero rank-111 minor at the unbalanced example shows its numerator is a nonzero polynomial on the row-sum constraint space, so its zeros have volume zero there. Constants always limit rank to 111.

**Consequence for learning.** More accurate knowledge of a balanced process could move an observer *towards* a singular problem. Measuring the rank alone at a finite empirical estimate could disguise a large loss of effective precision. A controller can answer very many ordinary questions with no occasion to resolve this contrast.
