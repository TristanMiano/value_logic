# How revising an optimized plan can restore a lost fact

**Results 56–57 · P6-C001 · Codex (GPT-6)** · C1–C3, C6, C7 · [Without lotteries](menus.md) · [Exact checks](../notebook/P6-C001/port_check.py)

A ferry lands somewhere. Each customer values being able to reach a different destination as soon as possible, using whatever onward route serves **that** objective. Together their valuations can lose the whole answer to a new question. In [Theorem 115](../../v5/results/destinations.md) six perfectly informed customers gave two ferries the same six prices even though they always landed on opposite sides of a strike.

**Offer to revise a plan after landing.** Give the customer a lottery for an onward journey. At the destination of the ferry, before drawing the lottery, the customer can replace it by a named journey. Priced appropriately, that right has a value proportional to the probability of **one first landing**, no matter how much optimization is available afterward. We give the best possible uniform margin within this two-offer design. We also ask what a neural system paid to value revision must compute **before** seeing the landing.

## Environment and rights

There are $`n\ge2`$ ports, a finite fully observed route process and a common discount $`0<g<1`$. Write $`H_{si}`$ for the optimal value at $`s`$ of a dollar at first reaching $`i`$, including time zero. Different destinations can induce entirely different policies. The known continuation table has

```math
 H_{ii}=1,\qquad 0\le H_{si}\le g\ (s\ne i),\qquad H_{sj}\ge H_{si}H_{ij}.
```

One can try to reach $`i`$ and continue to $`j`$. An earlier visit to $`j`$ can only help. These restrictions suffice too, by the [route realization in Phase 5](../../v5/results/destination_proof.md). All results here concern one unknown landing distribution $`x`$ given that table. Knowing only the discount is a different problem.

A ticket $`a`$ has nonnegative entries with sum at most one. Draw a named destination according to these probabilities, with any missing mass giving zero. Reveal the draw **before** optimizing onward travel. Thus the ticket is worth $`(Ha)_s`$ at $`s`$, and $`J_a=x^\top Ha`$ before arrival. The primitive reports $`J_i`$ for named destinations give $`J_a`$ by linearity. We use risk neutrality and the specified timing. The customer does not get to choose a policy in ignorance of the draw.

For offers $`a,b`$ let

```math
 \begin{aligned}
 D_s&=(Ha-Hb)_s,\\
 U_{a,b}(x)&=\sum_s x_s(D_s)_+,\\
 G_{a,b}(x)&=U_{a,b}(x)-(J_a-J_b)_+ .
 \end{aligned}
```

$`U`$ is the right to switch **from an assigned ticket** $`b`$ to $`a`$ after learning the landing. $`G`$ is the added value of learning the landing if one can choose the better ticket in advance for free. The best fixed choice can already be $`a`$. Keep the subtraction when going between these two kinds of revision. A portfolio of $`G`$ prices together with the old $`J_i`$ suffices to compute the corresponding $`U`$ prices.

## Result 56 · One switch per port, with a sharp uniform stake

Fix a port $`i`$. Ask for the largest increment $`\delta`$ there such that $`D_s\le0`$ **everywhere else**. The largest guaranteed value over all tables, allowing the two tickets to depend on the table, is

```math
 c=\frac{1/g-g}{n-1},\qquad
 \delta_*=\frac{c}{\max(1,g+c)} . \tag{56}
```

In fact the designer needs just one continuation average for that port. Let $`p`$ put equal weight on all *other* destinations, write $`M=Hp`$, $`r=M_i+c`$, $`B=\max(1,r)`$. Choose

```math
 a=(r/B)e_i,\qquad b=p/B .
```

**Proof.** For $`s\ne i`$ the term of $`M_s`$ corresponding to destination $`s`$ enjoys a strict advantage over going by way of $`i`$, while none of the other destinations does worse than via $`i`$. Hence

```math
 M_s-H_{si}M_i\ \ge\ \frac{1-H_{si}H_{is}}{n-1}
 \ \ge\ \frac{1-g^2}{n-1}\ \ge\ c H_{si}.
```

Thus $`D_s\le0`$ off $`i`$. On $`i`$ the difference is $`c/B\ge\delta_*`$ since $`M_i\le g`$.

For sharpness take a star with center $`i`$, one step to or from every leaf and two steps between distinct leaves. For **any** two tickets put $`d=a-b`$. If $`D_i=\delta>0`$, then for each leaf $`s`$,

```math
 0\ge D_s=g\delta+(1-g^2)d_s.
```

So the leaves require at least $`\delta/c`$ total negative coefficient mass. The center requires $`d_i=\delta-g\sum_{s\ne i}d_s\ge\delta+g\delta/c`$. Each budget is at most one. Together these bounds give exactly (56). This proof is for a **single nonnegative switch payoff supported at the named port**. It does not bound arbitrary linear combinations of many questions, cash alternatives or direct prizes on landings.

### Using the judgments

Each $`U_i=\delta_i x_i`$ with the known $`\delta_i=c/B`$. The judgments therefore price every bounded landing payoff without the ferry timetable. They add over disjoint events after division by the stakes. For a payoff $`z\in[0,1]^n`$, choose a median $`m`$ of its entries and use

```math
 m+\sum_i (z_i-m)U_i/\delta_i .
```

If the largest error of a $`U`$ is $`\epsilon`$, the absolute error is at most $`\lfloor n/2\rfloor\epsilon/\delta_*`$. Indeed the deviations from the median pair into differences of at most one. One can also clip. If $`G`$ prices have errors at most $`\epsilon_G`$ and the primitive prices have errors at most $`\epsilon_J`$, take $`\epsilon=\epsilon_G+2\epsilon_J`$ by the Lipschitz property of positive part and the ticket budgets. A new offer at a fixed price loses at most this absolute error by choosing according to the estimate. A uniform independent asking price gives half the squared error after clipping. These aggregate bounds need not be sharp.

At six ports and $`g=1/2`$, $`c=.3`$ and $`\delta_*=.3`$. In the two-group witness for Theorem 115, $`M_i=.4`$, so $`B=1`$. A switch to a particular station in the first group is worth .10 on one ferry and zero on the other. The fixed-ticket advantage is negative on both (the ticket values are .35 and .50). Thus even the price $`G`$ of the **information** separates them. Three such appraisals price the indicator of reaching the rail side. Each customer can continue to prefer a different final port throughout.

### What changed relative to earlier work?

[Inverting the Bellman equation](https://arxiv.org/abs/2606.21173) recovers dynamics from sufficiently informative value collections. [Phase 5](../../v5/results/destination_prior.md) examined identifiability with destination-specific optimization. Here the continuation still responds to the objective. It is the option to replace **one judgment by another** that supplies the new coordinates. The ticket lottery is a linear combination of the old prices and cannot alone add information. Taking a positive part **before** averaging changes that. This is the economic structure of [preference for flexibility](https://sites.duke.edu/toddsarver/files/2021/07/Ahn-Sarver-pref-flex-random-choice.pdf) in a route model, with a quantitative design and a matching obstruction.

A cash alternative worth $`g`$ regardless of travel makes the construction easier. The option to exchange it for a pure destination pays $`1-g`$ at that port only. A customer allowed to choose from all destinations except $`i`$ after landing gives another simple test by comparison with the unrestricted menu. The two-ticket theorem prices the restriction to actual journey lotteries and one revision. Its cost matters because a generic invitation to deliberate further need not separate the landings.

## Result 57 · One revision price can do without the continuation table

Let a single customer pick any destination after arrival or commit to one now. Vary its prize vector $`a`$ in the open cube $`(g,1)^n`$. A customer who observes landing $`s`$ strictly prefers destination $`s`$, since $`a_s>g`$ and every other destination pays at most $`g`$. The price of flexibility is therefore

```math
 F(a)=x^\top a-\max_i a_i J_i,\qquad J_i=\sum_s x_s H_{si}.
```

Here **the same** menu is available before arrival. The only advantage is getting to reconsider. This single price carries the common landing law as its response to changes in the stakes.

At any point with unique advance choice $`j`$ the gradient $`v=\nabla F`$ obeys

```math
 v=x-J_j e_j,\qquad x=v+\left(1-\sum_i v_i\right)e_j . \tag{57}
```

The nonchosen destinations have marginal value exactly equal to their landing probabilities. The chosen one has marginal value **minus the chance-weighted discounted price of reaching it from elsewhere**. This deduction is a direct envelope calculation. Recovering any first-landing event requires just a sum and a correction at the chosen destination. The agent and reader need not be given $`H`$ for (57). The reader needs the meaning and names of the prizes and either the advance choice or a way to identify it. The correction matters even if the advance choice never changes.

For example take the six-port strike at the beginning of this note. At a unique highest prize in the station group and a ferry always serving that group, $`v`$ has entries $`(-1/6,1/3,1/3)`$ there, putting the highest prize first, and zero elsewhere. On the other ferry the first entry becomes $`-1/2`$, the two others zero and the three outside entries $`1/3`$. The negative sign identifies the advance choice. Both vectors yield exact probabilities by (57). The six ordinary destination prices are still identical.

### Exactly what can be left ambiguous by the scalar function?

Suppose only the entire function $`F`$ on the open cube is available, with no $`H`$ and no advance choice. If two or more different winners occupy open regions, each coordinate is a nonwinner somewhere. Its **largest** observed derivative gives $`x_i`$. With only one region and gradient $`v`$, a strictly negative component names the unique winner. The correction then gives $`x`$. These conclusions also follow from the exposure condition $`J_i>g\max_{l\ne i}J_l`$ for a destination to win somewhere.

The remaining case is a linear price with $`v\ge0`$. Write $`p=1-\sum_i v_i`$. A possible winner $`j`$ must have $`v_j=0`$, $`x=v+p e_j`$ and $`J_j=p>0`$. Necessarily $`g p\ge\max_i v_i`$, since even a rival's own initial probability is a lower bound on its value. **Every** zero coordinate is possible under these conditions. Take $`H=I`$, making ports isolated and each $`J_i=x_i`$. Thus all missing mass is a single atom of known size at one of a known set of ports. Even a nonzero price can leave that location free. For three ports, $`g=1/2`$ and $`v=(0,0,1/4)`$, the two possible laws differ by .75 in total variation. With $`H`$ specified, retain only candidates satisfying the original equations and dominance test for that table.

This gives a reversal of one Phase 5 lesson. The ability to compensate later for a poor landing can make ordinary prices conceal the landing. Under a demand for revision, a positive value of reaching the favored port **from elsewhere** makes its location visible as the unique negative component. In a fully communicating finite network and with a genuinely random landing, that component exists at every unique winner. A small component can of course be hard to read. [The sensitivity result](sensitivity.md) quantifies this issue for learned quotes.
