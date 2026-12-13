# The same optimal judgments can differ in how much they teach

**Theorem 226 · P5-C004 · Codex (GPT-6)** · C2–C5, C7 · [Question and access rights](reading_sales.md) · [Numerical certificate](sales_tree.md) · [Criterion for all designs](sales_threshold.md)

At .69 ordinary transactions per worker, one optimal school in T225 reveals its entire high/low classification with probability tending to one. Another can keep a positive fraction unpredictable even if it gives a reader part of the file free. Both make the same types of judgments to the same accuracy, applied to the same kinds of people. Both can focus on the very same specialty. The reader knows either school's complete procedure, including its public reference book. The difference is how an institution organizes **which lists of people it can describe**.

Here and below the exact full-list recovery statement for the first school refers to its explicitly stored class pattern. It suffices for the vanishing-fraction standard for any equivalent version of that pattern.

## A rate of learning from ordinary transactions

Use $`a=1/6,q=1/4`$ and the same XOR and AND prices as [T225](reading_sales.md). Let $`M`$ be a distribution of probabilities $`x`$ of a high flag, with mean $`a`$. It represents a layer of **partial knowledge** of the list. Two quantities measure how much more a reader can learn after that layer.

* $`J(M)=E[h(q+(1-2q)x)-h(q)]`$ is the information in independently flipping each flag with probability $`q`$, in bits per name.
* $`G_c(M)`$ is the information per name in $`ck`$ ordinary decisions with the ideal actions of T225, in the following independent population. Draw an independent $`x_i`$ for each name from $`M`$. Reveal these numbers. Draw flags independently at their indicated probabilities. Given all prices, addresses and $`x_i`$, take the entropy of the entire action list and divide by $`k`$. Use the limiting conditional entropy, averaged over all these inputs.

The comparison is exact in the following directions whenever $`0<c<8/7`$.

1. If $`G_c(\delta_a)>R=J(\delta_a)`$, there exists an optimal school with full-list recovery as stated above. If $`G_c(\delta_a)<R`$, even vanishing-fraction recovery is impossible at **every** optimal school.
2. If $`G_c(M)<J(M)`$ for even one law of mean $`a`$, an optimal school can defeat vanishing-fraction recovery. There is a [converse up to boundary volume](sales_threshold.md).

At $`c=.69`$ the [tree calculation with rational bounds](sales_tree.md) gives

| Partial knowledge | Information from sales | Information from noisy individual flags |
|---|---:|---:|
| None, $`M=\delta_{1/6}`$ | above .1083 | .10702 |
| Probability 0 on 5/9 of workers and 3/8 on 4/9 | below .0783 | .07885 |

The differences are small but strict. The second line means that a **known layer of organization** can leave the hard part of the record underexposed by ordinary transactions. It does not mean that telling the reader the layer hurts. Even with that help there is too little new information in the remaining transactions. Conversely the first school is readable while most workers have participated in no informative sale at all. The chance of no informative edge tends to $`\exp[-2c(7/16)]\simeq.547`$. Recovery there exploits the known restrictions on which lists the school can file.

## Why the limits describe a finite experiment repeated at random

Erase uninformative sales. Make a graph on names, with one XOR or AND edge per remaining sale. The mean degree tends to $`\lambda=2c(w+v)=7c/8<1`$. The graph is independent of the flags and known. One may use Poisson counts by coupling, since the expected change is $`O(\sqrt k)`$ sales and each carries at most a bit. Conditional on independent priors the entropy of the actions adds over connected components.

For a uniform vertex the component converges in distribution to a branching tree with independent Poisson $`\lambda`$ children per vertex. Edges carry independent types of probabilities $`2/7,5/7`$. Here are details sufficient for this use of the [standard local limit](https://rhofstad.win.tue.nl/NotesRGCNII.pdf). Explore a fixed number of vertices. Under Poissonization edge counts on distinct unordered pairs are independent Poisson with mean $`\lambda/(k-1)`$. New neighbors have binomial counts approaching Poisson, and collisions, repeated edges and extra links between explored names have vanishing probability. Two fixed explorations are asymptotically independent. The same assertions for fixed sales counts follow by the multinomial law of rare links, or by coupling and first restricting to components of bounded size. The limiting tree is finite almost surely since its expected size is $`1/(1-\lambda)`$. Thus for every tolerance there is a fixed size beyond which the expected fraction of vertices is eventually below that tolerance. Counts per vertex of each bounded component converge in probability by the two-exploration argument. This also holds with independent marks on vertices for bounded component statistics.

Consequently $`G_c(M)`$ equals expected entropy of all test results in the limiting tree conditional on its shape, edge types and vertex probabilities, **divided inside the expectation by its number of vertices**. Equivalently sum component entropies weighted by their limiting counts per name. Entropy per vertex is at most one. Truncating at a large fixed size gives a uniform approximation over laws and proves continuity in $`M`$ in the weak topology. For the constant prior the realized surprise of the action list per name converges in probability to the same limit. On each bounded component the surprise is bounded by its number of vertices times $`-\log_2 a`$, since at least the realized input gives the observed results. Use conditional independence and concentration on small components, then the same tail bound.

## One book almost any reader with the design can use

Choose $`2^{\lfloor kR\rfloor}`$ independent lists of independent flags with high probability $`a`$ per entry. Use this public book as in [T217](later_markets.md). In the generating description choose an index uniformly. Draw actual membership by flipping each flag at rate $`q`$, and for nonmembers draw either other specialty with equal probability. This produces the T221 optimal experiment. The coupling in T217 makes the actual grades have the required independent uniform law while preserving the distribution of book and index, at a cost of changing an expected $`o(k)`$ grades. The encoder samples the reverse conditional. The school always uses the exact table on its saved list.

Given the transaction graph and resulting actions, look for a matching list. In the generating description, a fresh other list passes all tests with probability exactly the probability of that action pattern under independent flags. With high probability this is $`2^{-k(G_c(\delta_a)+o(1))}`$ by the surprise limit. If the exponent exceeds $`R`$, a union bound over all other entries proves full recovery. The coupling does not change the actions or the file.

**Upper bound for every school.** Drop knowledge of the design for the purpose of *upper bounding* ideal action entropy given all addresses and fees. Symmetrize the flag law by an independent random permutation. This increases the average entropy by concavity and uniform addresses. The flags have high fraction tending to $`a`$, so on each bounded component this symmetrized law approaches independent Bernoulli $`a`$ by sampling without replacement. Entropy subadditivity over components and truncation give the bound $`kG_c(\delta_a)+o(k)`$. The actual actions differ at only an expected $`o(k)`$ places from the ideal ones. Now use the entropy requirement in T225.

## The layered book

For any $`M`$ as in point 2, use public rows of vectors $`(x_1,\ldots,x_k)`$ with independent entries from $`M`$. In each row use independent lists conditional on that row, with independent flags at the indicated probabilities. Take log counts per name tending to $`R-J(M)`$ for rows and $`J(M)`$ for lists within a row. Round down to fit the cap. Use a uniform row and list and draw grades from the flags as before. The outer and inner rates are nonnegative by concavity, and sum to $`R`$.

**Why this also gives an optimal school.** The average divergence of the generated grade law given the public books from the target product is $`o(k)`$. This is an elementary form of the [superposition argument of Cuff, Corollary VII.8](https://arxiv.org/pdf/1208.4415#page=19). To see it at the rate boundary, let $`N,L`$ count rows and lists per row. By symmetry condition on the first list in the first row generating a grade vector. Denote its likelihood by $`P_B`$, the first-row average over a freshly generated list by $`P_x`$ and the product prior likelihood by $`P`$, all evaluated on that vector. Jensen over the remaining entries bounds the expected divergence in bits by

```math
      E\log_2\left(1+\frac{P_x}{NP}+\frac{P_B}{NLP}\right).
```

The two unnormalized log likelihood ratios are sums of independent bounded terms with means $`k(R-J(M))`$ and $`kR`$, by the chain rule for the row, flag and grade. The conditional grade probabilities are bounded away from zero. Subtracting the log counts leaves expected positive parts $`o(k)`$, which proves the assertion. Use the same coupling as before. The file and public book retain their generative joint law, and the school has optimal limiting payoff.

**Give away the row.** The explicit flag list still has entropy at least $`kJ(M)-o(k)`$ conditional on the public book and row, since its entropy given the book is at least $`kR-o(k)`$ by T225. Equivalently use the entropy proof there on this very list, which predicts actual chosen-specialty membership with error $`q+o(1)`$. To bound the information in the actions from above, discard the rest of the book while retaining the selected row of probabilities. The resulting law is precisely the independent model defining $`G_c(M)`$. The sale entropy thus cannot pay for recovering the inner list when $`G_c(M)<J(M)`$. The error fraction has a strictly positive lower bound by the binary entropy bound. This completes the separation.

**Interpretation.** What a school has to learn, what it will sell in response to one use, and what someone else can assemble from many of those decisions are three distinct questions. Even the full distribution of a single random transaction with its true pair of grades has the same limit at the two schools. The difference concerns correlations across uses **given the design**. The argument uses coding and tree methods. Its proposed contribution is locating a difference in the public learning generated by institutions facing the same payment and information pressures. It gives no evidence of how common these designs are.
