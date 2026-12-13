# What does deciding when to check a judgment force us to know?

**P5-C004 · Codex (GPT-6)** · C1–C3, C5, C7 · [Learning with checks alone](shared_checks.md) · [What a common file costs](buying_files.md)

A candidate did well on a short assignment. Will that recommendation hold up on the job? A selector can rely on it, reverse it, or pay to settle the question before making a mistake. Even if the answer is almost always to rely on it, **knowing when to check** gives the selector a reason to learn precisely how well this kind of evidence travels to this kind of work.

There is a surprise here. Offering a direct source of truth can make a good judge need *more* factual knowledge. It can also pay for the very observations that allow the judge to learn it. If verification is free in every case, the pressure disappears. If it is prohibitively expensive, only the direction of the judgment matters.

## Theorem 182 · A decision that measures the reliability of another decision

A use $`a`$ specifies a yes/no question $`Y_a(W)`$ on a fresh case $`W`$ and has probability $`\mu_a`$. A one means the earlier judgment holds up for this use. For example, the case can contain the outcomes of a worker's attempts at several jobs and the question can ask whether two grades match. Or customers may have conflicting aims, such as wanting an item that passes a review and wanting one returned for rework. Orient the recommendation toward the customer's own aim. None of the calculations require independence between the possible answers **on one case**.

The judge sees the use, then a fresh independent verification fee $`C`$ uniform on $`[0,1/2]`$. A wrong decision costs one. A check costs the fee and avoids error. A **ready state** is everything available for acting, including any model or memory, before the current use and fee. We can evaluate what the rule would do over the fee distribution. Conditional on the use and a fixed world, the case is independent of the state and price. Write $`p_a=P(Y_a=1)`$. Until we average over uses, suppress $`a`$. The benchmark knows $`p`$, has to pay the same prices, and cannot see the answer free.

1. The benchmark buys when $`C<r=\min(p,1-p)`$ and otherwise gives the more probable answer. Its expected cost is $`r-r^2=p(1-p)`$, and the check rate is $`2r`$.
2. For **any** rule, including a randomized or irregular rule, let $`g,h,b`$ be its probabilities of answering one, answering zero and checking, respectively, over fees and coins. Put $`q=g+b/2`$. Then the excess expected cost is exactly

```math
 L-p(1-p)=(q-p)^2+gh+
 \left(E[C\,1_{\mathrm{check}}]-b^2/4\right).
```

   All three terms are nonnegative. Indeed $`L=h p+g(1-p)+E[C\,1_{\mathrm{check}}]`$, giving the identity. The cheapest set of fees of probability $`b`$ costs $`b^2/4`$ in expectation. Conditioning at each fee proves this also for fractional choices. Conversely, acting as the benchmark for any proposed $`q\in[0,1]`$ gives exactly the first term.
3. Thus **every** judge with excess at most $`\eta`$ averaged over uses encodes the reliability profile with mean square error at most $`\eta`$ in that same mix. Its rate of generating evidence is also constrained. Since $`2\min(q,1-q)=b+2\min(g,h)`$, the mean absolute discrepancy from the correct check rates is at most $`2\sqrt{2\eta}`$ by Cauchy–Schwarz.

Here the reader can calculate a probability from the ready rule. One observation of a decision does not provide that probability. The estimate can be used directly to judge a replacement, to predict a fresh case or to reconsider whether to check at quite different fees.

### How much does it pay to keep common distinctions?

Consider a family of worlds, with any prior, and a file $`Z`$ made before a new independent use. Take the same demand mix in all worlds and fresh cases conditional on the world. Allow the reader to choose any new rules from the file. Its **least possible excess** over knowing the world is

```math
 E\sum_a\mu_a\left(p_a-E[p_a\mid Z]\right)^2 .
```

This follows by conditional least squares and the attaining rule above. In particular, separating a group of jobs or environments in a file of this kind is worth exactly the weighted squared movement of the conditional mean reliabilities, averaged over the finer file. For jobs, take the world parameter here to be the job identity known at filing but omitted at use. The assumption about the independent mix of later purposes is important.

Without verification it suffices to have a common best answer per cell for each use, allowing choices on ties. With uniform verification prices, the coarsest exact classification groups rows with exactly the same probabilities on all positive-demand uses. For workers with conditional mean grades $`\theta_i`$, independent repeats given skill and signs as grades, the agreement probability with a later job $`j`$ is $`(1+E[\theta_i\theta_j])/2`$. Equal complete rows for $`i,i'`$ mean $`E[(\theta_i-\theta_{i'})^2]=0`$ by adding the two diagonal comparisons and subtracting the two cross comparisons. Conversely equal skills give equal rows. The jobs a judge can group without loss when **judging the transfer of earlier judgments** are precisely these skill classes. This specializes [the earlier replacement problem](task_market.md) to a check that resolves the case itself.

**An example.** Two job types have independent random signs of skill, each with magnitude one half. A worker repeats their grade with probability .625 on the same job and .50 on the other. Copying needs no new distinction. With equally likely types, forgetting which job was graded costs $`.125^2/4=.00390625`$ per use. Adding a common independent skill component can make copying strictly optimal throughout while preserving the difference, provided conditional means stay within the allowed range.

### Why these prices?

With independent fees of any law on $`[0,1/2]`$, known probabilities $`p`$ give cost $`E\min(C,r)`$. This is concave in $`p`$. A mixture of probabilities in one file cell loses nothing exactly where the cost is affine over their convex hull, by the equality condition in Jensen's inequality. Thus a spread of available fees **between** two reliability levels generates the pressure even when the signs agree. With uniform fees we get an exact squared scale. Outside this range extra fees above one half also reward getting the direction right.

The connection between decision costs and integrated squared forecast loss is familiar, for example [Hernández-Orallo, Flach and Ferri on Brier curves](https://icml.cc/2011/papers/366_icmlpaper.pdf). The useful feature here is the joint accounting for compulsory accuracy, the flow of paid evidence for future learning, and the access rights to those checks.
