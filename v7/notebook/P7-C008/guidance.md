# What effort can teach when verdicts teach nothing

P7-C008 · Codex (GPT-6) · [The proposal reviewer](consult.md) · [Pricing assignments](dispatch.md)

[Proposition 170](consult.md) makes a striking claim about a judgment of *where to look*. Can it be learned in the first place? We consider a particularly poor feedback channel. A committee tries a rule for carrying out its investigations. Afterwards it gets **one number**, the total effort spent checking the requirements. It cannot see which proposal took how long or even which letters the guide actually issued. Can a committee come to want the guide and recover the facts needed to use it?

## The language of the guide

Use the two ordinary cases of the proposal problem. The guide's letter on each row is independent uniform on $`1,\ldots,n`$. An unknown permanent dictionary $`\sigma`$, a permutation, says which requirement each letter recommends. With probability one half a randomly chosen proposal has no defect. Every other row has one, at the recommended requirement. The potential location in a fully repaired row is unused. This gives an independent uniform guide even when the answer is known, for *every dictionary*. The entire distribution of the matrix alone is also independent of the dictionary. An observer seeing both matrix and guide would have more evidence. We do not give the learner this pairing.

The committee must evaluate **all** proposals in training. For each possible letter $`h`$ it submits an ordering of the requirements, specifying the rank $`R_{hj}\in\{1,\ldots,n\}`$ at which to check requirement $`j`$. A clerk knows the letter of each row and executes this ordering until finding a defect or checking everything. Both the terminal award for an accurate verdict and the verdict itself reveal **nothing** about the dictionary, even for adaptively chosen orders with access to the letters and the eventual verdicts. The clerk is always correct. No micro-timing or individual stopping information is available to an observer using only terminal answers. Yet conditional on the orders, total effort $`C`$ satisfies

$$
E[C\mid R]=\left(1-\frac{1}{2n}\right)\sum_{h=1}^n R_{h,\sigma(h)}+\frac n2.
$$

For a defective proposal its expected cost given the submitted table is the average of the indicated ranks. On average half a row per case must be evaluated in full. The price of applying a procedure can therefore reveal a fact about an otherwise opaque guide.

## Proposition 171 · Order of the effort required to learn a dictionary

Use independent cases with independent uniform permutations of the test order for each possible letter. For $`n\ge2`$, set

$$
Y_{hj}=\frac{R_{hj}-(n+1)/2}{n},\qquad
Z=\frac{C-E C}{n}.
$$

Recover each row by finding the largest empirical mean of $`Z Y_{hj}`$, or choose the maximum-weight permutation jointly. Then $`O(n\log(n/\delta))`$ aggregate observations suffice to recover the entire dictionary with probability at least $`1-\delta`$. Conversely at least order $`n`$ observations are necessary under a uniform random dictionary and constant error tolerance less than one, even adaptively.

**Proof.** The mean of $`Y_{hj}`$ is zero and its variance is $`v=(1-n^{-2})/12`$. In a given row the covariance with a different column is $`-v/(n-1)`$, by exchangeability and the zero sum. Thus the expected score of the right entry is $`(1-1/(2n))v`$, strictly positive and uniformly bounded away from zero. The others have negative means. Also $`|Y_{hj}|\le1/2`$, $`|Z|\le n`$, and the variance of $`Z`$ is at most $`n`$. For this last bound, conditional on rankings and number of repairs, each unrepaired row's normalized cost lies in [0,1] with independent letter, giving total conditional variance at most $`n/4`$. The conditional mean for a fixed number of repairs is a sum over $`n`$ independent normalized ranks with coefficients at most one and variance at most $`n/4`$ in total. The two means for the different numbers of repairs differ by at most one. Add the three variance contributions. Bernstein's inequality for independent bounded variables then bounds the probability of a fixed constant error in an entry by twice an exponential in minus the sample size divided by a constant times $`n`$. Take a union bound over $`n^2`$ entries. On the good event the true entry wins every row.

For necessity, each cost has at most $`n^2`$ possibilities. After fixing any internal randomness a procedure using $`m`$ such answers distinguishes at most $`n^{2m}`$ dictionaries with certainty on the corresponding transcripts, in the sense that its output can range over no more dictionaries than this. Its average success probability under a uniform prior is at most $`n^{2m}/n!`$. Additional independent random variables including letters and verdicts can be fixed in advance if supplied independently of the dictionary. The lower bound follows. $`\square`$

The order bound counts **total-cost reports**, each backed by potentially many individual checks. It does not make the acquisition cheap overall. The method relies on knowing the orders one is trying. Observing only the first check in each ordering preserves a much weaker contrast, even though the very same trials produce the costs. [The experiment](guide_plan.md) compares these alternatives and asks whether a different committee would pay to use the result.

## Context

An input can be useful with other information while useless on its own. Compare [Chen and Waggoner](https://arxiv.org/pdf/1703.08636#page=12) on informational complements. The separation between evaluating a Boolean function and verifying a helpful certificate is classic. See [Blais's notes on query complexity](https://cs.uwaterloo.ca/~eblais/cs860/w25/queryseparations) including the all-ones column problem and the [work on stochastic Boolean evaluation](https://arxiv.org/pdf/2111.08793). The covariance estimator and finite concentration argument are standard methods. The potential contribution is the **combination** of near-necessary consultation, zero information about what to decide, recovery of the guide's meaning from scalar effort alone and a new decision over buying access. The balanced and full-support lower bound belongs to Proposition 170. Here the learning result uses only its ordinary cases.

**Review.** The committee's behavior can reveal a powerful demand for a terminally irrelevant signal. A separate purchase opportunity, with the work guaranteed at equal cost and the dictionary still available to enjoy or preserve, would test a different interest. The present claim is a way a bounded system can learn and vigorously defend a useful judgment when no such interest is present.

## Proposition 172 · What another committee will pay for the lesson

On a new use a threshold of $`k`$ passing proposals is required. Half the cases have exactly $`k-1`$ good proposals, half exactly $`k`$, in uniform random positions. Check proposals in order until approval or refusal is proved. Let $`p`$ be the fraction of the dictionary translated correctly. The buyer tries the recommended check first, then a random order on the rest. Relative to independent random search **in the same row order**, before guide fees its expected saving in checks is

$$
\frac{np-1}{4}
\left(n-k+1+\frac{k(n-k)}{k+1}\right).
$$

**Proof.** Each row requiring all checks costs the same either way. A defective proposal costs $`(n+1)/2`$ on average without the guide, or $`p+(1-p)(n+2)/2`$ with it. On rejection every one of the $`n-k+1`$ defective proposals is checked. On approval a particular one of the $`n-k`$ defective proposals is checked unless it appears after every passing proposal, an event of probability $`1/(k+1)`$. The decision to inspect a row is independent of that row's letter. Multiply the saving per defective proposal by the expected number visited. $`\square`$

This gives a direction of disagreement about teachers **even among those who would like to have the same taught fact for free**. The reason is the amount of subsequent work that needs it. This price assumes the procedures and payoffs above. It is not a bound on demand among all possible users. The formula was added after the experimental design, as an independent check of the new committee simulation.
