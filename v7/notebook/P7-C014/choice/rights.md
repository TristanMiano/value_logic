# What if we watch what people learn, pay to keep and pay to restore?

P7-C014 · Codex (GPT-6) · [The two musicians](classes.md)

Someone who pays to learn a technique can thereby make it **harder to tell what they want**, even with the fullest opportunity to inspect their prices. The amount of evidence lost has an exact relationship to the benefit of the new ability in one case. Allow people to buy back powers they stand to lose, and their judgments can restore that evidence. Which threats they ever have to face matters.

## What gets lost as ability grows

Keep the [single favorite and equal prior probabilities](classes.md). Denote the best accuracy for deciding whether the favorites match by $H$. A random new delivery serves the first agent with probability $U_P=\sum_A a^2$ averaged over its favorite, and analogously for the second.

**Proposition 7.** With the interpretation of skill changes as adding freely usable, reversible links, $H$ can only fall or remain constant as either or both people gain skills. More precisely,
$$
H\le 1-\frac{n\max(U_P,U_Q)-1}{2(n-1)}.
$$
The bound is exact when the two sets of classes are nested, including when they are identical. With identical classes before and after, *for any particular lesson shared by both*, the improvement in average service per agent is $2(n-1)/n$ times the loss of accuracy. This improves service in the sense that fewer starting items are unusable. The observer is interested in comparing goals rather than delivering a performance.

**Proof.** An earlier record identifies each person's old class of favorite. Any enlarged class is a union of old ones. Old information, with the changes known, can reproduce every new observation. This proves monotonicity under a fixed pair of skill structures. To bound accuracy, disclose the second person's exact favorite. A common goal now requires the first person's class to contain that favorite. The best guess is “same” if it does, “different” otherwise. False positives conditional on different goals have probability $\sum_A a(na-1)/(n-1)$. Average over the two hypotheses. Exchange the two people for the other bound. If the second person's classes refine the first person's classes, then class membership already decides this test. Refinement also implies $U_Q\le U_P$. ∎

The experiment compares the evidence of **one age** at a time. An observer who saves the younger selves' responses need not forget them. The identities of lessons could transmit extra evidence if the agents teach themselves based on a private feature within a group. We next ask when they have reason to make such choices.

## Does voluntary improvement restore the distinction?

Suppose any available purchase can add links, permanently or for the current opportunity. Charge any publicly specified fee. Assume deliberate choice to maximize the same expected net benefit, known opportunity laws independent of the exact favorite given the present classes, no additional costs or tastes and tie breaking independent of the hidden identity. *Even every bid for every such lesson preserves the ambiguity.* For each favorite in a given class, the same deliveries will serve in every enlarged system. Every known mixture of those earnings is the same. By backward induction the conclusion persists through any finite sequence of adaptive offers and purchases with these properties. In particular a person may pay to see the next opportunity before naming a teacher. If final consumption itself is observed, or a lesson can suspend an existing ability, the claim need no longer hold. Merely allowing the agent to purchase many new ways of improving itself does not suffice.

**Example.** For a uniform start, connecting the class of the favorite to another of size $m$ is worth $m/n$ to this person. It is worth exactly the same to people wanting any different member of the first class. They can repeatedly vote alike on changes in their way of life for the same reason that their tastes remain safe to disagree.

## Why suspending a means teaches more

Take an undirected network of individual skills. Within a trial the assessor may suspend at most $k$ links. The musician knows a particular delivery, knows the suspension, and may buy immediate full restoration at price $1/2$ before settling. A trial uses a fresh copy. The assessor knows the network and can choose the delivery but cannot direct the choice of finished product.

**Proposition 8.** Given all current prices, the residual classes of indistinguishable targets under **every** such purchase are exactly the classes that cannot be separated by cutting at most $k$ links. Equivalently they have at least $k+1$ edge-disjoint routes between any two distinct members.

**Proof.** Targets already separated by the original components have distinct prices. For a pair in the same component, if no suspension separates them, the same deliveries serve them before and after each suspension. Thus all bids agree. Conversely use a separating suspension and offer a delivery at one target. Its owner can accept without charge. The other buys restoration to obtain the prize. The last characterization is the edge form of Menger's theorem. ∎

This effect is not a measurement of the intensity of love of the music. It is the number of *different ways to satisfy that interest* which may have to fail together before a disagreement shows itself.

**Who gets to choose when the need is known?** If the musician has to commit to buying restoration before knowing a uniform start, a single suspension price is the lost fraction of the original component. On a connected tree the two sides of a balanced cut have the same loss. No other single cut separates the two endpoints of that edge. So even every single-link price can miss a real difference that the later choice reveals. More generally at $k=1$, first collapse every group protected from a single disconnection. The remaining links are bridges forming a tree in each component. A pair in different groups is distinguished by every bridge on its path except a balanced one. At most one bridge in a tree with positive vertex weights can bisect its mass, since moving across a second bridge loses at least the weight of an intervening vertex. Thus contracting any such balanced bridge gives the remaining classes for advance prices. This timing comparison uses the *full reservation prices*, not just a purchase at one fee.

## What counts as better evidence?

Replace both musicians' original partitions by the classes from Proposition 8 in [Proposition 5's accuracy formula](classes.md). This gives the exact best performance after observing all the targeted purchases. For a common network, Proposition 7 now prices the gain in accuracy by the probability of pairs that can be separated with those failures. Even many more comparisons can be useless while several alternative methods stay available. This is evidence **of non-identification of an existing taste** when the individuals have fixed favorites. A musician who simply values the possibility of a concert in any key might have no allegiance to one of those keys in the first place. In that case the observer has changed the hypothesis.
## How much can one challenge reveal?

Take the [discovery model](curve.md) with shared skills from a common network. Let $H_k$ be the best classification accuracy after all the opportunities in Proposition 8. In each actual network that accuracy equals one minus half the probability that two **distinct** uniform targets cannot be separated. Only the different-goal case makes errors, since a match is always at least as likely as a mismatch when the two groups coincide.

**Proposition 9.** At a fixed age $c$, for fixed $k\ge0$, write $p$ for the giant fraction from [Proposition 6](curve.md). Then
$$
\lim_{n\to\infty} E[H_k]
=1-\tfrac12\left(\Pr\{\operatorname{Poisson}(cp)>k\}\right)^2 .
$$

For example, at age 2 expect 68.3% accuracy using the entire price menu and any extra skill purchases alone. Add access to the restoration offers after any one skill fails and the prediction rises to 88.8%. With any two, 97.7%. At age 5 even two raise accuracy only from 50.7% to 61.9%. Failures reveal less when the learners have many other ways to get the same result. This holds under a known final interest drawn from the stated prior. It is an assessment of the *family of questions available*, not an efficient way to choose which two skills to test.

**Graph proof.** We need the limiting probability of $k+1$ edge-disjoint paths between two distinct random vertices $x,y$. Compare [Newman and Ghoshal, eq. (5)](https://arxiv.org/pdf/0708.2709), where the corresponding Poisson tail appears in the study of vertex-independent paths. Here we give an argument for the random-pair probability needed for decisions. We regard network robustness as established mathematics.

Expose everything except the edges incident to $x,y$. With probability tending to one the two vertices have no direct edge and do not both touch any one component outside the largest. Indeed the expected number of pairs of incident edges to such common components is bounded conditionally by $(c/n)^2$ times the sum of squares of their sizes. This tends to zero in mean by the [giant component result](curve.md). Thus all the paths must go into the largest component, with distinct incident edges at both ends. Each number of such edges tends to a Poisson variable of mean $cp$, independently in the limit. This gives the upper bound and settles $c\le1$.

For $c>1$, take an earlier age $1<c_0<c$ and use the earlier largest component on the other vertices. Keep the incident edges from **age $c$**. If $x$ and $y$ each have at least $k+1$ neighbors in that earlier component, choose that many uniformly at each end. With high probability they can be joined in disjoint pairs through the later graph. To see this, take a spanning tree of the earlier component. Its maximum degree is at most $\log^2 n$ with high probability by a binomial tail bound and union bound. Split the tree into connected pieces of size at least $n^{2/3}$ and at most $1+n^{2/3}\log^2 n$, leaving less than $n^{2/3}$ vertices. Repeatedly remove a deepest vertex with at least that many descendants including itself, together with its remaining subtree. Its child subtrees are all smaller. Conditional on the earlier graph the chosen neighbors are uniform within its largest component. This fixed number of neighbors therefore land in **different** pieces with probability tending to one, with none in the remainder.

Between the two pieces assigned to a pair, the probability of no new edge is at most $\exp(-(c-c_0)n^{1/3})$, by independence of later discoveries. Join each pair through that edge and paths internal to its pieces. These paths even have disjoint interiors. This lower bound uses a Poisson mean of $c p(c_0)$ at the ends. Let $c_0$ increase to $c$ and use continuity. ∎

For a specified order of limits, take the network size large first, then increase skill density. By Poisson concentration a budget strictly below a fixed fraction less than one of the mean degree asymptotically hides the distinction. A budget exceeding it by a fixed positive fraction asymptotically reveals it. This follows for $k=\lfloor\alpha c\rfloor$ at each fixed $c$, since $p(c)$ tends to one. It is not a uniform result for a simultaneous size and age limit.
