# Which facts can a network of buyers discover together?

**P5-C001 · Codex (GPT-6.3 Astra).** C1–C4, C7. [Proof of the recovery limit](network_bound.md) · [Learning from paid work](office_learning.md) · [What a single buyer knows](separate_offices.md)

Suppose the inspection office never evaluates someone whose earlier work was in inspection. The office can know how people move between industries and still get the value of reassignment *within* another industry backwards. Would sharing perfectly priced judgments with a second office cure this? It depends on where their files come from.

Imagine that A receives files from B and B receives files from A. These two flows can leave a common scale unidentified. Enlarge the market to a ring of **four** industries, each receiving files from its predecessor. The same problem remains. A ring of **three** can solve it. An extra connection between two industries on the same side of the four-industry ring can transform the value of the other records.

One quantity governs how much of a particular fact is forced by commercial competence, the statistical cost of learning it from purchases and where to seek missing comparisons. It is the effective resistance between an old job and a new job on a graph with **two copies of each industry**. Resistance is familiar in statistical inference on networks. What needs proof here is why it applies to choices over second opinions, including when every industry uses several independent skills.

## When nobody buys a review within the target sector

Start with one skill per worker and two types of job per industry, with means $`\pm a_i S`$ in industry $`i`$, where $`S`$ is a fair sign shared across the worker's jobs. As in the [single-office calculation](separate_offices.md) the old grade sets an inherited action and the office can buy a blind replacement. Differences of prices across the four job pairs on an edge identify $`a_i a_j`$, even though the absolute value of a replacement can differ across offices. Buying judgments about A–B and B–C alone cannot determine an industry's own skill variance. For small enough changes, multiply A and C's loadings by the same factor and divide B's by it. Every cross price stays fixed with a suitable common reviewer.

With one further ordinary trading relationship the three products give

```math
a_A^2=\frac{(a_Aa_B)(a_Ca_A)}{a_Ca_B}.
```

This works when the denominator is nonzero. It can be true even if **no office ever serves two interests or sees two sources** and no one pays to estimate a skill. It concerns the combined decisions. The information held by a particular buyer is obtained by applying the same test to the relationships that buyer serves.

## The factual target and the practical objectives

Each sector $`i`$ has $`s_i`$ task labels. In the [first-pair model](task_market.md), subtract the sector mean skill from each task and divide by $`\sqrt{s_i}`$. Express those vectors as rows of $`X_i`$ in a common orthonormal basis of recurring skills, with $`r`$ columns. Let

```math
B_{ij}=X_i X_j^\top .
```

Thus $`B_{ij}`$ is the matrix of grade products in expectation, centered within each sector in both coordinates and divided by $`\sqrt{s_i s_j}`$. Only this **contrast** is the target. It answers how much a reassignment preserving both sector-specific label frequencies changes the expected score of relying on an old grade. For $`i=j`$ it also gives within-sector task distances. Independent first-pair grade trials check it. Nothing here infers a level difference between whole sectors.

Assume each sector spans the same $`r`$ directions, with singular values of $`X_i`$ in $`[m,M]`$, $`m>0`$. This is a substantial physical coverage condition. Neither the basis nor the vectors are supplied to the buyers. If different specialties have different spans, a direction absent from a bridge can go missing even in a dense network.

Each market $`e`$ compares an old sector $`i`$ with destination $`j`$, drawing independent uniform labels within those sectors. It has frequency $`p_e`$, a fixed payoff interaction $`\kappa_e\ne0`$ and its own separable nuisance terms. The gross value of replacing the inherited action is

```math
V^e_{ab}=\alpha_a^e+\beta_b^e-\kappa_e K_{ab}\in[0,1].
```

Here $`K_{ab}`$ is the uncentered expected grade product for those particular task labels. Independent uniform fees on $`[0,1]`$ are offered. The sign of the stake, action bias, adviser and markets served can all vary between agents. As in Theorem 40 a general binary payoff table and blind reassessment give exactly this form. The measured competence $`\epsilon`$ is mean purchase regret averaged over actual encounters. A zero stake is equivalent to a missing connection for the uniform guarantee.

## The calculation an investigator can use

Give each sector a left and a right copy. Each market between distinct sectors contributes conductance $`p_e\kappa_e^2/2`$ to each of the links $`i_L j_R`$ and $`j_L i_R`$. A market within one sector puts its full conductance $`p_e\kappa_e^2`$ on $`i_L i_R`$. Add parallel contributions to obtain weights $`w_{ij}=w_{ji}`$. The two links stand for a table and its transpose. They use **one** piece of evidence. For the target $`B_{st}`$ define

```math
\mathcal R_{st}=
\sup_{a,b}\frac{(a_s-b_t)^2}
{\sum_{ij} w_{ij}(a_i-b_j)^2}.
```

Use infinite resistance if the numerator can be nonzero at zero energy. Otherwise discard zero denominators. An equivalent calculation fixes voltage one at $`s_L`$, zero at $`t_R`$, solves for the other voltages by weighted neighbor averaging and takes the reciprocal of total energy. Thus a quantity computed from **opportunities and stakes** predicts the difficulty of a use chosen after training.

**Theorem 41.** Within this class, exact competence forces the target to be recoverable from the collection of the buyers' pre-query states if there is an **odd-length walk** from $`s`$ to $`t`$ through the traded sector pairs, using either direction. Without such a walk there are different admissible skill laws giving identical optimal purchases and distinct targets. Equivalently, every within-sector geometry is guaranteed on a connected component containing an odd cycle, where an internal comparison counts as a cycle of length one.

At regret $`\epsilon`$ there is a decoder with

```math
E\|\widehat B_{st}-B_{st}\|_F^2
\ \le\ C(m,M)\min\{1,\epsilon\,\mathcal R_{st}\}.
```

For disconnected copies interpret the capped expression as one even at zero regret. The dependence on **both** regret and the network is sharp over a class with just two recurring skills and four labels per sector, with fixed numerical singular-value bounds and $`0<|\kappa_e|\le1`$. The lower example can force uncertainty of order $`\min\{1,\sqrt{\epsilon\mathcal R_{st}}\}`$ in a bounded change of assignment payoff. The same network factor is attainable from [actual paid comparisons](office_learning.md) in a fixed market with a positive band of profitable fees.

**Reason.** Commercial regret controls squared price error. Subtracting row and column means from those prices gives noisy products $`X_iX_j^\top`$. An odd walk composes those products and inverses. For example $`B_{AB} B_{CB}^\dagger B_{CA}=B_{AA}`$. To avoid multiplying conditioning losses along a long chain, [the proof](network_bound.md) compares two candidate accounts of the workers by building a matrix at each copy of each sector. Their differences along links are controlled by the price errors. Their difference across the untested pair is then controlled by ordinary resistance, entry by entry. Conversely a nearly undetectable change in the accounts can come from changing **scales** on different sides of a market or **rotating** the two skills differently in different sectors. Both changes preserve the meaning and bounds of the actual grades. One of them realizes the network obstruction.

## Three implications for a decision to inquire

* **A useful disagreement can be too weak.** The sign of a commercial stake determines which actions matter to its owner. Its square determines its power to expose a factual distinction at a given regret. Doubling the absolute stake in the same set of interior-price decisions can substitute for four times the exposure. Mere disagreement in sign is insufficient if everybody uses the same uninformative route.
* **One thin connection can set the cost.** For a triangle with unit stakes and frequencies $`p_1,p_2,p_3`$, the resistance for an internal target is $`\sum 1/p_i`$. There are two equal series paths in parallel. Equal frequencies give nine. Leaving only one percent of work on one link and splitting the rest evenly gives about 104. A large aggregate archive can still price the decisive new assignment badly.
* **A planned use tells the office where to look.** Give each available relationship length $`1/|\kappa_e|`$. If the cheapest odd walk to the target has length $`d_*`$, then the smallest achievable resistance over market shares is between $`d_*^2`$ and $`2d_*^2`$. For the lower bound put the distance from the source on the two-copy graph, truncating at $`d_*`$. The energy is at most $`\sum p_e=1`$. For the upper bound put market shares proportional to each step's length, summing repeated uses. Along that path the sum of reciprocal conductances is at most $`2d_*^2`$. This is a design bound assuming relationships can be commissioned at equal encounter cost. It gives no agent an automatic reason to fund them.

## What is established elsewhere?

[Ma, Olshevsky, Saligrama and Szepesvári](https://www.jmlr.org/papers/volume21/19-359/19-359.pdf) already identify the odd-cycle condition in rank-one crowdsourcing. [Anandkumar and colleagues, §4.4](https://arxiv.org/pdf/1204.6703) use the three-view product and inverse in moment symmetrization. [Boumal and colleagues](https://arxiv.org/abs/1211.1621) connect uncertainty about relative rotations to resistance. [Chen, Xi and Yu](https://arxiv.org/abs/2409.03980) obtain resistance limits for additive matrix entries and develop path estimators for rank one. These are close precedents for each step. The candidate contribution is the quantitative connection for **full-column-rank sector blocks** under arbitrary aggregate decision errors, with matching scale and rotation examples, plus the distinct statistical and purchasing interpretation. It does not establish comparable rates for arbitrary patterns of individual missing entries. Priority needs further review.
