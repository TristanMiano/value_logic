# A trader who does not even check

P7-C008 · Codex (GPT-6) · [Which of two things is valued?](../P7-C006/record.md) · [A simpler case with a single offer](delay.md)

Two shells have exactly the same resale, nutritional, sentimental and reputational consequences **apart from one possible interest**. The parent might care whether this shell came from its own island. It can have the shell tested. It declines. There might be no stake to discover. Or the available test might be expensive. Or the agent may care so much that it is sure to take the shell on either reading. Even the absence of *any check of a candidate end* can be a prediction of a theory on which it matters.

A seller can offer a fee rebate based on a subsequent assay of its own. Can we use this to tell whether the buyer cares? Assume for now that the agent **knows the prices**, can choose intelligently how to spend its resources and always has the option of a blind purchase or refusal. We need not know how it would gather evidence, what its cost is, which distinctions it can make or whether it will ever have conclusive evidence.

## The experiment

Let $`X`$ have finitely many possible states with strictly positive prior $`p`$. In measuring unconditional demand we average under that law. A real discrepancy between the experimental frequencies and the agent's beliefs matters. In state $`x`$ the premium for the shell over the alternative in a specified comparison is $`d_x`$. In the new contract, if bought, the shell also brings bonus $`b_x`$, less a common fee $`t`$. Use transferable units for both adjustments. No benefit or obstruction from the assay or contract except through its prices. At each offer, the buyer may choose an entire procedure. One such procedure has conditional acquisition probabilities $`r_x`$ and expected deliberation cost $`c\ge0`$. Put

$$
\langle r,y\rangle_p=\sum_x p_x r_x y_x,
\qquad F(b)=\sup_{r,c}\left(\langle r,d+b\rangle_p-c\right).
$$

Allow the two constant choices at zero cost. The feasible procedures are the same across contracts. The largest value under bonus $`b`$ and fee $`t`$ is $`F(b-t\mathbf1)`$. Record **only** the probability $`m_b(t)`$ of buying. We assume optimal choices exist, with arbitrary tie-breaking. In particular an agent can sometimes choose to pay for an observation but decline to pay anything at a different fee. This includes privately acquired information followed by action contingent on the observations, with arbitrary costs and restrictions on the experiment. It also includes other choice technologies. The additional symmetry needed below is stated explicitly.

## Proposition 157 · The area recovers a stake even if attention changes with price

Take $`K`$ exceeding all $`|d_x+b_x|`$ for the given contract. Let $`D=d_X+b_X`$. Then

$$
F(b-t\mathbf1)=\int_t^K m_b(s)\,ds\quad(-K\le t\le K),
\qquad E D=\int_{-K}^K m_b(s)\,ds-K .
$$

This recovers $`E d`$ and, if necessary, $`p`$, by looking at the changes of area for bonuses in the individual states. Even the scale of the premium for a condition the actor **cannot detect** can affect such a mean, though separate stakes may cancel. If the prior is supplied and only $`F`$ is needed, positive fees suffice for nonnegative $`t`$.

**Proof.** The optimized value is convex and nonincreasing in the fee, with slopes between −1 and 0. Each maximizing procedure gives supporting slope $`-m_b(t)`$. At the extremes the corresponding blind choice is best. Integrate the derivative, unique except at countably many prices. $`\square`$

At a fixed bonus the demand curve is the same, apart from ties, as that of an informed agent with a random threshold $`R`$ distributed by this very demand curve, $`\Pr(R>t)=m_b(t)`$ at its continuity points. This has a strong interpretation.

## Proposition 158 · What losing a reason for purchase costs

The apparent threshold has the same mean as $`D`$ and is less spread in convex order. Moreover

$$
\int_{-K}^K \left(E[(D-t)_+]-F(b-t\mathbf1)\right)\,dt
=\frac{\mathrm{Var}(D)-\mathrm{Var}(R)}2 .
$$

The integrand at each fee is the expected loss of choosing with imperfect information **plus** the cost of deliberation. Both terms are nonnegative. For a single contract even the demand of a buyer making different, costly investigations at each price can be explained with **one fixed free signal** followed by optimal choices.

**Proof.** By Proposition 157 the optimized value equals $`E[(R-t)_+]`$. Knowing the state for free is at least as good. Together with equal means these inequalities give the convex order, by piecewise linear approximation of convex functions on the bounded range. Integrate the two positive parts in the fee, obtaining half the difference of the expectations of $`(K+D)^2`$ and $`(K+R)^2`$. For the last assertion use the posterior-mean characterization of convex order. There exists a joint law with the given marginals and $`E[D\mid R]=R`$. Supply that signal conditional on $`D`$, which is determined by the state. Choose tie probabilities to match demand at the atoms. $`\square`$

The alternative does not have to reproduce choice **conditional on the state**, let alone when changing incentives. In particular if $`r`$ is measured under the agent's own law, the observed surplus and known state stakes give the actual cost $`\langle r,d+b-t\mathbf1\rangle_p-F(b-t\mathbf1)`$. A positive difference refutes free observation followed by optimal choice. A loss in variance on its own could have come entirely from restricted free information. Strong restrictions on the menu of possible signals can also rule out the alternative.

## Proposition 159 · Exactly which stakes are recoverable

Assume that **reversing the answer** of a procedure, using the same evidence, is possible at the same cost. Thus $`(r,c)`$ implies $`(\mathbf1-r,c)`$. This holds for costly investigations followed by arbitrary decisions. A physically easier default or an irreversible step in acquiring the evidence can invalidate it. Allow arbitrary bonuses. Neither observation of the state nor conditioning the measured demand on it is required.

Let $`M`$ be the linear span of all feasible $`r`$ at finite cost. The entire demand record identifies the orthogonal projection of $`d`$ onto $`M`$ in the $`p`$ inner product, **and no more in general**. It also identifies $`M`$ itself. Thus any linearly complete set of tests of the world allows complete recovery of the stakes, even if no one test is perfectly reliable and the menu of tests is unknown.

**Proof.** By Proposition 157 we know $`F,p,\mu=E d`$. Calculate

$$
G(b)=F(b)-(\mu+p\cdot b)/2
=\sup_{r,c}\{\langle r-\mathbf1/2,d+b\rangle_p-c\}.
$$

The right side is an even convex function of $`d+b`$, by complementation. It is constant in the directions orthogonal to $`M`$, since $`\mathbf1`$ belongs to $`M`$ and $`\{r-\mathbf1/2\}`$ has the same span. In every other direction it grows without bound along the positive ray, by choosing one of two opposite procedures. Hence the flat directions identify $`M`$.

Now $`-d`$ is a center of symmetry. Two such centers imply a translation period equal to twice their difference. It must be in a flat direction by the unbounded growth just proved. Conversely translating by a flat direction preserves everything. Every candidate $`d`$ with the same projection leaves the payoff of every procedure unchanged, including any nonoptimal ones. The same behavior is possible, including tie-breaking. $`\square`$

**Interpretation.** In two states, a single *possible* test that does any better than chance in separating them, however costly, supplies the missing direction. If the trader is genuinely blind to the origins then the full demand record, including arbitrary bets settled later by the seller, recovers only an average. Even willingness to pay to inspect can be zero over an enormous price interval without implying an absence of interest.

For example write $`d=\mu\mathbf1+\delta z`$ with centered binary contrast $`z`$. Offer $`b=-\mu\mathbf1+wz`$. The value is an even convex function of $`w+\delta`$. The zero set may be an interval. At any **positive** level the two crossings are symmetric about $`-\delta`$, whenever any informative procedure is available. This can locate the missing contrast without learning which checks the trader used. With a finite price budget both crossings might be inaccessible.

**What about a pure habit?** A rule that never sees the contract need not produce the two blind choices at extreme prices, let alone the common symmetry across bonuses. More subtly, a program that responds to prices and has learned a table of all these demand responses can pass. These are behavioral tests of an economic organization. The internal allocation of attention requires different observations.

## Proposition 160 · A finite certificate even when the costs are unknown

Take two opposite incentive schedules $`b`$ and $`-b`$, including any fees in these schedules. In addition to their integrated demand, observe the state-conditional rates $`r_+`$ and $`r_-`$. No observation of the costs of thinking. Then

$$
\langle \mathbf1-2r_-,d\rangle_p
\le F(b)-F(-b)-p\cdot b
\le \langle 2r_+-\mathbf1,d\rangle_p.
$$

**Proof.** In the minus contract the reversed plus procedure is available at its original cost. Insert its objective into the definition of $`F(-b)`$, giving the right inequality. Reverse the roles to get the left one. $`\square`$

The gap between the bounds is at most $`2\|d\|_\infty E|r_++r_- -\mathbf1|`$. For complementary behavior, even if the agent makes errors about the state, the expression in the middle identifies the corresponding projection **exactly**. With sufficiently many independent directions this is a finite recovery from a much smaller set of bonus schedules. The two costs also become identifiable once the stakes are known. Approximate complementarity gives a computable region for $`d`$. Taking the better of several correlated tests need not undermine the measurement.

More generally compare each pair $`b_i,b_j`$, including their observed full values $`F_i,F_j`$ and conditional probabilities $`r_i,r_j`$. If each procedure is within $`\epsilon`$ of optimal, reversal can cost up to $`\eta`$ more, and each $`F_i`$ records the **actual** net payoff of that procedure with absolute error at most $`e`$, every compatible $`d`$ satisfies

$$
\langle \mathbf1-2r_i,d\rangle_p
\le F_j-F_i+\langle r_i,b_i\rangle_p-
\langle\mathbf1-r_i,b_j\rangle_p
+\epsilon+\eta+2e .
$$

Indeed evaluate the reversed procedure from $`i`$ in $`j`$, then use the slack assumptions. The area formula requires optimization. Do not silently substitute integrated demand for actual net payoff when using this robust version.

An unmeasured asymmetry can mimic a change in interests. Pay a cost depending on the procedure and favor a particular positive response in some states. If we add $`v`$ of mean zero to the stake and $`\langle r,v\rangle_p`$ to each cost, all payoffs of all procedures are unchanged. The blind choices still cost zero. For example start with constant sufficient cost on all nonconstant tests so that both cost tables are nonnegative. With free randomization charge mixtures their expected costs. It is the ability to flip the answer **without also changing the price of producing that answer** that made the inference possible.

### What is inherited, and what is the candidate contribution?

The derivative of indirect value gives demand, and call-price curves encode distributions. [Gentzkow and Kamenica, Proposition 1](https://web.stanford.edu/~gentzkow/research/RSapproachBP.pdf#page=5) give the posterior-mean characterization used in Proposition 158. Replacing the buyer with a free signal at one incentive is an application of this standard result. It is essential that the price be known when the actor chooses a procedure. Compare the different problem of attention to the price itself in [Kocourek, Steiner and Stewart](https://pkocourek.com/documents/papers/published-econ/Kocourek_Steiner_Stewart.pdf).

[Caplin and Dean](https://www.columbia.edu/~md3405/Pub_Paper_8.pdf#page=13) analyze rational inattention with state-dependent choice observations and discuss extending their analysis to unknown utilities and priors. [Jay Lu](https://www.aeaweb.org/articles?id=10.1257/aer.20171534) identifies state-dependent utilities and beliefs under variation in exogenous information, or with a known signal. Particularly close is [Yi-Hsuan Lin](https://www.sciencedirect.com/science/article/pii/S0022053122000400), recovering menu values, preferences, priors and information costs from stochastic choice **without observing states**, under endogenous information. Recovering hidden preferences despite attention costs is therefore already a live, positive alternative. [Bustos](https://arxiv.org/abs/2402.09789) studies heterogeneity and identification under further assumptions.

Here we have kept just two physical alternatives and transferable price adjustments, allowed arbitrary unknown state-by-state premiums between those two and let deliberation be costly and endogenous. In particular the observer cannot ask the agent to make a fully informed choice or buy its way out of uncertainty by choosing a separate state-independent version of the object. We allow any menu of answer-reversible costly procedures, not necessarily all experiments. The focused candidate result is **which part of a valuation survives those restrictions**, the center identifying it and the finite complementary-offer certificate. This is not a claim of more general identification of utility or costs than in the cited work. The literature comparison is provisional.

**Review.** A state-dependent tendency to favor an action can reflect an actual interest, a contingent payment, a difference in the effort of implementing that action or an incorrect forecast. Here the interest is measured in a particular currency at fixed services. Its interpretation as direct depends on the account of what else each choice changes. The demand formula uses optimization at the level of the procedure, not omniscience about the state.
