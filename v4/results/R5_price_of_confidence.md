# The least memory for a file whose future price is unknown

At what rate must an office transmit a long sequence of binary warrants when another office will choose a file and decide whether a fresh observation is worth its still-unknown fee? In the [two-file W4 model](R5_lotteries_and_files.md), a long-block encoder using **half a bit per file** can attain worst-fee regret arbitrarily close to **.01340** in net correct-verdict units across the full reliability menu. A smaller regret at that rate is impossible under the stated resource contract. The optimal information includes a distribution of *how reliable the recovered distinctions are*.

**Resource contract.** There are $`m`$ binary file types, an arbitrary fixed source word, and a single later query to one named coordinate at an independently posted fee. Net losses are at most $`t`$ times the binary cost-sensitive losses in the [finite calculation](R5_lotteries_and_files.md), with $`t\le .225`$ and the maximum attainable. The message is fixed-length and can depend on all files before either the coordinate or fee is supplied. Both offices know the task and may use public coins independent of the word and query. Guarantee expected loss for each fixed triple of word, index and fee. The expectation is over internal randomization. Codebook storage, public randomness, encoding time and decoding time are available without charge in this particular bit-rate theorem. It does not bound an adversary who can first see the realized omissions and then choose its question.

**Theorem.** Write $`e`$ for the tolerated worst regret divided by $`t_{\max}=.225`$, and let $`R(e)`$ be the infimal asymptotic rate of message bits per file, with arbitrarily small slack in rate and regret. For $`0<e<1/4`$ define

```math
p_0=\frac{e}{e+(1-\sqrt e)^2}.
```

With natural logarithms,

```math
R(e)=1-\frac{-\log(1-p_0)+e\log[(1-p_0)/p_0]
             +e(\pi-4\arcsin\sqrt{p_0})}{\log 2}.
```

At zero loss $`R(0)=1`$, and $`R(e)=0`$ for $`e\ge1/4`$. A profile realizing the limiting rate has a least crossover probability $`p_0`$. It also uses a range of explicitly identified higher crossover probabilities. This is a candidate bounded C7 contribution at the level of a decision-metric rate–distortion calculation. The source-coding theorem, binary Bayes-risk representations and the general idea of distortion information at a decoder are established. This calculation specializes them to a minimax later fee and publicly reportable reliability. [Shannon's original rate–distortion paper](https://gwern.net/doc/cs/algorithm/information/1959-shannon.pdf) · [Reid and Williamson on binary experiments and Bayes risk](https://www.jmlr.org/papers/v12/reid11a.html) · [Martinian, Wornell and Zamir on distortion side information](https://sia.mit.edu/wp-content/uploads/2015/04/2008-martinian-wornell-zamir-it.pdf)

### Proof

1. **Information lower bound and attainable profiles.** Let $`p\in[0,1/2]`$ be the publicly identified error probability of a symmetrized response to one bit. For a uniform source word and index, the conditional entropy of that bit given the message and coins is $`E h_2(p)`$, where $`h_2`$ is binary entropy in bits. A $`B`$-bit message therefore satisfies $`B\ge m[1-E h_2(p)]`$ by the chain rule and conditional subadditivity of entropy. The preceding paper proves that the full worst-fee loss of this profile is
   $`\max_{0\le z\le1/2} E[\min(p,z)]/D(z)`$ where $`D(z)=1+2\sqrt{z(1-z)}`$. This converse applies to a worst-case code because the uniform input law is available for the lower bound and the public symmetrization preserves its worst-price guarantee.

2. **Achievability, including fixed words and indices.** For one crossover $`p`$, the binary Hamming rate–distortion theorem gives a block code of rate arbitrarily close to $`1-h_2(p)`$ and mean bit error at most $`p`$ plus slack on uniform words and coordinates. Apply an independent public XOR mask and coordinate permutation, and undo them on the decoded bit. For every fixed word and index the resulting binary channel has the same error probability on both signs. The receiving office can use just the resulting bit and the known block reliability. For any finite mixture of crossovers, divide coordinates into subblocks in the indicated proportions, compress each this way, and publicly permute the whole word. The queried subblock supplies its flag. The aggregate rate approaches $`1-E h_2(p)`$. A smaller achieved crossover can be kept or deliberately degraded. Finite mixtures approximate any distribution on the compact interval: entropy is uniformly continuous and $`\min(p,z)`$ is 1-Lipschitz in $`p`$ uniformly in $`z`$. This construction charges the common code and the random masks as specified above.

3. **The optimal profile.** Let $`F(z)=E\min(p,z)`$. It is increasing and concave with $`F(0)=0`$, and its right derivative is $`P(p>z)`$. A feasible profile obeys $`F(z)\le z`$ and $`F(z)\le eD(z)`$. Their pointwise minimum
   $`F_*(z)=\min(z,eD(z))`$ is itself feasible: it is increasing and concave, its slopes lie in [0,1], and their decreases supply the masses of a crossover distribution. The two pieces meet at $`p_0`$. More explicitly the distribution has an atom of mass $`1-e(1-2p_0)/\sqrt{p_0(1-p_0)}`$ at $`p_0`$ and density $`e/[2\{p(1-p)\}^{3/2}]`$ on $`(p_0,1/2)`$. Its upper-end derivative is zero. Thus it actually attains the candidate upper envelope at every effective prior $`z`$.

4. **Integrate to obtain the rate.** Binary entropy satisfies $`h_2(0)=0`$, $`h_2'(1/2)=0`$ and $`-h_2''(z)=1/[(\log 2)z(1-z)]`$. Integrating the second derivative gives
   $`E h_2(p)=\int_0^{1/2} F(z)[-h_2''(z)]\,dz`$. Its weight is positive. The pointwise largest feasible $`F_*`$ therefore maximizes conditional entropy and minimizes the communication rate. On $`[0,p_0]`$, integrate $`1/(1-z)`$. On the remaining interval integrate $`e/[z(1-z)]+2e/\sqrt{z(1-z)}`$, then divide by $`\log 2`$. This gives the formula. At the two endpoints exact transmission and an entirely unknown flagged bit supply the matching limits.

| Worst regret as a fraction of the largest reservation | Optimal bits/file | One unflagged crossover | Send some files exactly and flag all omissions |
|---|---:|---:|---:|
| .025 | .74283 | .78559 | .90000 |
| .050 | .55975 | .60993 | .80000 |
| .100 | .29460 | .32831 | .60000 |
| .150 | .12459 | .13717 | .40000 |

The comparator columns also have operational constructions. The single-crossover scheme uses $`1-h_2(p_0)`$ bits per file through Hamming coding. The exact-or-omitted scheme uses $`1-4e`$. For the technical check we independently optimized a distribution on 257 possible crossovers, integrated the stated density, reconstructed its entire capped-loss profile at additional priors, and compared against the analytic entropy. The finite-block optima for two to four files use a separate integer certificate. The limit theorem by itself gives neither small encoders nor a practical finite-block guarantee. [Numerical cross-check](../notebook/P4-R5-C001/confidence_rate.py) · [Rates and physical loss units](../notebook/P4-R5-C001/confidence_rate.json) · [Finite-block codes and certified bounds](../notebook/P4-R5-C001/flagged_codes.json)

**How much public randomness is necessary?** For the precommitted worst-word contract above, the asymptotic rate is unchanged if only the sender can randomize and every transmitted seed bit is charged. Take a fee grid of spacing at most $`\eta`$. Sample $`K`$ independent deterministic protocols from the public-coin construction, fixing the receiver's own random choices at the finitely many grid requests if necessary. Hoeffding's inequality and a union bound over $`2^m`$ words, $`m`$ coordinates and the grid imply that $`K=O((m+\log(m/\eta))/\eta^2)`$ suffice for a list whose mean loss is within $`\eta`$ of the old guarantee on every grid request. The sender privately samples an index and sends it with the original message. Use the nearest grid request at every other price; each fixed action's normalized regret changes by at most the fee displacement. At fixed slack the extra header is $`O(\log m)`$ bits, while the pre-agreed list of codebooks can be large. The original maximum still averages over private randomization for each fixed word and request. With a *deterministic* sender and a possibly randomized receiver, two distinct words in one message cell disagree at some coordinate. Offering its midpoint fee makes their regrets sum to 1/2. Thus a uniform bound strictly below 1/4 over every fixed word and request then requires all $`m`$ bits. The message-timing change in the [post-inspection theorem](R5_reading_before_asking.md) has a different effect even at a known uniform source.

**Aim-balance self-review.** A bit count based on an arbitrary learned code could have made the file look unnecessarily expensive. Randomization, uncertainty-bearing messages and exact comparisons with simpler codes gave both a construction and a converse for the declared order of play. Runtime and common codebook access remain distinct costs.
