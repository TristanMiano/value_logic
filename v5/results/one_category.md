# How judging agreement can create a privileged category

**Theorem 221 · P5-C004 · Codex (GPT-6)** · C1–C4, C7 · [Proof](category_proof.md) · [Market for later judgments](later_markets.md) · [Working encoder](short_archive.md) · [What a transaction log teaches](reading_sales.md)

Workers have three equally common specializations. Neither the environment nor the customer singles one out. The only paid question is whether two randomly chosen workers have the same specialization. A recommendation to treat them as interchangeable holds up precisely in that event. The customer may pay to check before acting.

The best school with very little storage **must single out one specialization**, in a sense specified below. It spends the file on a noisy answer to the question “Is this person in that group?” The other two specializations become indistinguishable in the resulting experiment. It remains free to choose *which* specialization. The office can change that choice from file to file. Even if its actual choice is hidden, its judgments can supply a successor with a useful unnamed classification.

This is a restricted realization of the idea that judging judgments can determine what counts as the same task. Compression matters. Holding an unlimited archive, one can just keep all three specialties. With a limited archive, even the decision **which distinction to make** becomes economically consequential.

## The three-specialty calculation

Use independent uniform grades in $`d=3`$ categories and a file of at most $`kR`$ bits before the two names are selected. Comparison addresses are uniform distinct names, as in [T217](later_markets.md). Use binary entropy in bits here. For

```math
 0<R\le H_2(1/3)-H_2(1/4)=.1070177\ldots ,
 \qquad H_2(q)=H_2(1/3)-R,\quad 1/4\le q<1/3 ,
```

the **only** maximizing single-worker experiments, in terms of their posterior distributions, are the following three up to ordering. Choose a category $`i`$. A worker's predicted probability of membership in it is $`1-q`$ on a fraction $`(1/3-q)/(1-2q)`$ of the records and $`q`$ on the others. Split the remaining probability equally between the two other categories in both cases.

At the endpoint the predictions after putting the chosen specialty first are

| Readable class | Share | Category probabilities |
|---|---:|---|
| High | 1/6 | (3/4, 1/8, 1/8) |
| Low | 5/6 | (1/4, 3/8, 3/8) |

Two high records predict a match with probability $`19/32`$, high and low with $`9/32`$, and two lows with $`11/32`$. The difference from one third changes the value of verification. By T182 the expected gain in cost is the variance of the predicted probability. It is $`(5/96)^2=.002713`$ per use to the displayed precision. A full set of grades would save $`2/9`$. **The absolute gain is modest.** No record of just one worker's true grade could help on its own, since an independent partner matches with probability one third whichever grade was discovered.

What if the office insists that all category directions be represented equally **inside the experiment used for a file**? At the same endpoint even the best experiment symmetric under label permutations saves only .001432. The focused experiment gives about 1.90 times this saving. Tossing a public die to choose one of the three focused experiments for the whole file is different. It attains the full optimum and treats all specialties equally **before** filing. Requiring fair treatment in that sense costs nothing here.

## General answer

For every fixed $`d\ge3`$ there is a positive interval of sufficiently small rates with exactly this one-category solution. Set $`p=1/d`$, $`0<q<p`$ with $`H_2(q)=H_2(p)-R`$, and write

```math
                    S=\frac d{d-1}[p(1-p)-q(1-q)] .
```

The posterior probability of the chosen specialty has the two values just given, now with high share $`(p-q)/(1-2q)`$. Divide the remaining probability uniformly among the other $`d-1`$. The optimal saving is $`S^2`$. In the low-rate limit the ratio to the best symmetric single-worker experiment tends to $`d-1`$. The [proof](category_proof.md) gives a sufficient interval and does not locate the first change of optimum. Giving every specialty its own exact name eventually wins. At $`R=\log_2 d`$ it earns $`(d-1)/d^2`$, while even a perfect indicator of just one specialty can supply at most $`1/d^2`$.

These are limiting results in population size, first at a fixed positive rate. They hold against arbitrary file encoders. The maximizing experiments are the possible limits of the distributions of individual posterior predictions in [T217](later_markets.md), after adding the negligible-rate identifying evidence used there. The conclusions do not require that the original file contain an explicit list or an explicit field for the chosen specialty.

## What all customers can read, and what they cannot

Suppose one of the maximizing single-grade experiments has been selected. Let $`m`$ be its predicted membership probability and $`x=\sqrt{d/(d-1)}(m-p)`$. For two records the predicted agreement is

```math
                            1/d+x_1 x_2 .
```

The centered scalar $`x`$ has second moment $`S`$ and two values of **different absolute size**. Thus the mean squared departure of predicted match from $`1/d`$ over partners of a particular worker is $`S x_1^2`$. It distinguishes the two classes without the name of the preferred specialty.

More formally, in [the transfer criterion](necessary_transfer.md) two paired designs whose match predictions agree have $`x_1 x_2=x'_1 x'_2`$ on independent pairs. Squaring the discrepancy and averaging forces correlation one or minus one. The two-point law is asymmetric, so the coordinates agree. The two lists of posterior vectors can differ only by a common permutation of the underlying specialties. Consequently **every new permutation-invariant question about a bounded random team transfers**. This includes the probability that three workers are all different or that at least one pair shares a specialization. This means the old decisions can provide the probability even a reader given negligible extra identifying evidence would obtain. It does not imply perfect knowledge of the team.

A named question can cost more. Pick the preferred specialty uniformly for the whole file, hiding the choice. Use a common book based on the two classes with all $`d`$ assignments of the privileged coordinate, as in the [coupling construction](necessary_transfer.md). The class pattern carries no evidence of which one was used. Averaged over that choice every individual category's posterior probability is $`1/d`$ in either class. Thus testing a worker for **one named** specialty receives no benefit in the limit. Identifying the privileged specialty takes at most $`\lceil\log_2 d\rceil`$ additional bits per file and restores a gain of $`S/d`$ per such use. Indeed the sum of the variances of the category forecasts is $`S`$ and the named category is uniform relative to the hidden choice. The same old judgments support a new factual distinction about relations while leaving the identity of a label unresolved.

## Scientific context

[The double-sided information bottleneck](https://www.mdpi.com/1099-4300/24/9/1321) asks how much dependence can be preserved through two limited descriptions. Here the two workers have independent grades. The payoff is for judging a relation between them. Equivalently the squared Frobenius norm in the proof can be read as a measure of dependence under a counterfactual in which the two reports describe a **shared** underlying grade. [The mean-field Potts model](https://arxiv.org/pdf/0811.2735#page=3) already has a sharp transition with one distinguished category. We use that entropy inequality, with a short derivation. The proposed contribution is proving the exact one-category optimum for this constrained judgment problem, including the loss from equal coverage inside a file and the guarantee about what remains available across all optimal solutions.
