# People can disagree most on the way to competence

P7-C014 · Codex (GPT-6) · [The final tastes and offers](classes.md) · [A different effect on the same menu](../prior.md)

Two people are learning different ways to turn recordings into the versions they like. When they can do very little, most offers are equally useless to both. With enough skill almost any offer gets each person their favorite. In between, newly useful options can expose **more** conflict. The peak should come later when they learn independently than when they learn the very same skills.

Here is a quantitative prediction, including where to expect that change of direction. The underlying tastes are fixed. This is a control for interpreting a trajectory of apparent agreement. It is also one way of predicting the effect of gaining a capacity without assuming the effect has one sign.

## Independent and shared experience

Every learned technique connects two versions, works in either direction, costs nothing to use and can be composed with all the other techniques the agent has mastered. Discovery is external in this model, use is optimal. Each unordered pair has an independent Poisson clock of common discoveries at rate $s/n$ and two independent clocks of private discoveries at rate $(1-s)/n$ each. A common discovery reaches both agents. Each private discovery reaches only its owner. No choice of where to investigate is assumed here. At age $c$ each musician has about $c$ available links per item on average. A random start is **useful** to a person if they can turn it into the target.

Keep one musician's favorite at each age and the other's either identical or different, assigned uniformly as in [Proposition 5](classes.md). Offer the same uniform random pair and fee throughout. Use new copies for the tests. Write $D_=$ and $D_{\ne}$ for the probabilities of taking opposite decisions for common and for distinct purposes respectively. They average over targets and skills. A particular pair of people need not follow the average.

**Proposition 6.** As the number of items increases at fixed age, let $p$ be the largest root in $[0,1]$ of
$$
p=1-e^{-cp}.
$$
Let $z$ be the limiting fraction in the large connected group of **both** people, zero if $p=0$. For $p>0$ it is the unique solution on $[p^2,p]$ of
$$
z=2p-1+\exp(-2cp+scz).
$$
The probability of finding a use tends to $p^2$ for each agent. The limiting disagreement rates satisfy
$$
\begin{aligned}
D_{\ne}&=2p^2(1-p)^2+2p^2(p-z)(1-p+z),\\
D_{\ne}-D_{=}&=2(z-p^2)z(1-2p+z).
\end{aligned}
$$

| Access to skills | Different favorites | Same favorite | Age of peak disagreement with different favorites |
|---|---:|---:|---:|
| All shared | $2p^2(1-p)^2$ | 0 | $2\log 2$ |
| All private | $2p^2(1-p)(1-p^2(1-p))$ | Same as different | $(3/2)\log 3$ |

The peak rates are $1/8$ and $184/729$, respectively. At intermediate sharing, people with a common final taste disagree less in this limit. Independent learning can make a common goal look exactly as divisive in the mean as different goals. This is not the finite-table claim that the entire observed record is uninformative.

**Proof of the choice law.** A random favorite belongs to a large group of share $p$ with probability tending to $p$. All remaining groups have vanishing individual shares. Hence a random starting item can serve the goal with limiting probability $p^2$. With distinct uniformly drawn targets, the two large-group membership events for these targets are asymptotically independent even conditional on the two partitions, as conditioning on unequal labels changes probabilities by at most $1/n$. Exactly one large group contributes a conditional disagreement approaching $p(1-p)$ by the [fixed-group calculation](classes.md). If both targets are in the two respective large groups, their exclusive useful shares are each $p-z$. This gives the first formula. With a common target the probability of two large groups is instead $z$, and of just one is $2(p-z)$. Subtracting gives the second formula. For $s=0$ put $z=p^2$, for $s=1$ put $z=p$. Maximize $p(1-p)$ and $p^2(1-p)$ respectively. The latter is always below $1/2$, so maximizing it maximizes the independent expression. Solve $c=-\log(1-p)/p$ at the resulting fractions $1/2,2/3$. ∎

## Why the overlap formula holds

We use the classical sparse random graph theorem. A graph with independent edge probability $1-\exp(-c/n)$ has a largest component of limiting fraction $p$ in probability, with all other component fractions tending uniformly to zero. For $c\le1$ there is no positive fraction. This is the familiar giant component and local Poisson tree result, for instance [van der Hofstad, Random Graphs and Complex Networks, vol. II, §§2.3 and 2.6.4](https://rhofstad.win.tue.nl/NotesRGCNII.pdf). Sandwich the edge probability between $(c-\delta)/n$ and $c/n$ for positive $c$ and small $\delta$ and use continuity of the large fraction. The lower large component lies in the upper one with high probability when $c-\delta>1$, so a second component of nonvanishing fraction is excluded by letting $\delta$ decrease. [Bianconi's related percolation study](https://arxiv.org/abs/1703.05528) analyzes the overlap under correlated damage to nodes. For **edges** a closer precedent is [Kühn and van Mourik, equations 34–36](https://arxiv.org/pdf/2009.05992#page=6) for repeated bond percolation. With Poisson host mean $(2-s)c$ and marginal and joint retention probabilities $1/(2-s)$ and $s/(2-s)$ the generating equations yield exactly the overlap equation above. The independent argument here supports applying that existing mechanism to the price, agreement and identification questions. I claim no priority for that overlap formula.

For clarity, explore both colors from one root. Locally the counts of neighbors through private edges of either color and common edges tend to independent Poisson variables of means $(1-s)c,(1-s)c,sc$. For a fixed bound $K$ on the number of vertices explored per color, previously unseen collisions have probability tending to zero, apart from the intended copies on shared branches. Indeed simultaneous private edges to the same unused vertex have probability $O(1/n)$ summed over that vertex, and for bounded exploration the number of opportunities to hit an already inspected vertex is bounded. One may reveal children in full at each step and truncate large degrees first, removing the truncation by the uniform Poisson tail bound. Two uniformly chosen roots have independent such local limits by the same argument. Therefore the proportion reaching $K$ in both colors converges in probability to the corresponding tree probability, by a second moment argument.

Let $K$ grow after taking the size limit. In each marginal, the fraction reaching $K$ tends to the survival probability $p$, which is already accounted for by the large component. The error in the joint fraction is bounded by the sum of the two marginal errors. Thus overlap equals joint tree survival. For extinction in both trees, each private child must fail in its color and each common child must fail in both. Poisson thinning gives $\exp[-2(1-s)cp-sc(2p-z)]$ for the joint extinction probability. By inclusion and exclusion this is $1-2p+z$. The right side of the equation for $z$ is at least $p^2$ at $p^2$, at most $p$ at $p$, and has slope at most $c(1-p)<1$ on $[0,p]$ for $c>1$. This proves the assertion including the range.

**What the capacities mean.** These are gains in having and composing ways of getting what one wants. Nothing requires an increase in neural width or an improvement in evidence appraisal to resemble that process. When the final performances are rare, pressure for agreement is weak early because stakes are low. Late it can be weak because both agents have good alternatives. The same apparent agreement justifies very different choices about whether to practice, inquire or buy a safeguard.
