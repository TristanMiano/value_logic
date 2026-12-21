# Does valuing something entail acting for that reason now?

P7-C008 · Codex (GPT-6) · [What looking can cost](attention.md) · [Motivation and explanation](antecedents.md)

A trader would buy the shell for its own sake even if it couldn't be sold. The shell can also be resold at a profit. In this particular trade the trader saw the profit first, stopped thinking and bought. Did a concern about the shell motivate this purchase? The answer need not follow from the entire schedule of prices the trader would quote if made to consider the alternatives.

Consider three progressively stronger claims.

1. **A term of trade.** Change the object at fixed resale and a judgment changes somewhere. This can be evidence about a standing concern, including one the agent would apply across many routes.
2. **A reason sufficient in this case.** At the goods, beliefs and price actually faced the direct interest would justify buying even with no resale. The interest might also contribute without sufficing.
3. **A consideration actually consulted.** The agent examined the object's own merits and used that information to settle this question.

Even the first two together need not imply the third. And an agent can spend substantial resources on consulting a judgment that could never change what it ought to do even according to its own criterion. Start with what behavioral evidence can force.

## Proposition 169 · The least possible consultation on this occasion

Hold the available other evidence fixed at $`z`$. Let $`x`$ be information that can reach the agent only by a specific query. No leakage, even via the timing of the other evidence. Consider all feasible interventions changing $`x`$ while keeping $`z`$ fixed. Let $`p_x(a)`$ denote the corresponding probability of final action $`a`$, with finite inputs and outputs and common independent randomness available. Imagine knowing this table exactly.

In every implementation the probability of reading the file is at least

$$
1-\sum_a \min_x p_x(a).
$$

Conditional on actually seeing action $`a`$ with $`p_x(a)>0`$ at $`x`$, it is at least

$$
1-\frac{\min_{x'} p_{x'}(a)}{p_x(a)}.
$$

For a single specified query these bounds are sharp simultaneously at every input and action, if the other inputs can all be examined first.

**Proof.** For each action the mass of paths ending in it without a read is common across the interventions. It cannot exceed the minimum probability of that action. To attain equality draw this common part immediately, then examine $`x`$ only on remaining paths and sample the corresponding residual. $`\square`$

This is the common-mass argument of [maximal coupling](https://japneet644.github.io/files/DoeblinCoef.pdf#page=3), applied to access to a consideration. It is a worst-case inference over programs. The bound for one file need not be simultaneously attainable with those for others. Reading in this sense includes processing whose effect is later canceled. Forcing a signal to be received does not establish intentional pursuit of its referent.

**Two sufficient reasons.** Let each favorable reading, liking and resale, independently be enough to cover the price. The decision is Boolean OR. At two favorable readings, the lower bound is zero for each. The program cannot stop without *some* evidence while remaining correct on all inputs. It could end the entire inquiry with just one favorable answer. With independent favorable probabilities $`p_i`$ and positive query costs $`c_i`$, checking the lower $`c_i/p_i`$ first is optimal among exact procedures. Compare $`c_1+(1-p_1)c_2`$ with $`c_2+(1-p_2)c_1`$. This is the ordinary [optimal order for OR](https://arxiv.org/pdf/2111.08793#page=4). Changing only the effort of introspection can change which of the two sufficient reasons is actually examined, leaving all fully considered judgments and all final actions fixed.

## An even stronger rival

A reviewer needs to decide whether to approve a plan. There are $`n`$ proposals with $`n`$ requirements each. Approve if **any** proposal satisfies **all** its requirements. Every check costs one. Each decision may be adaptive and randomized. A guide points to one requirement in each proposal. It is expensive to preserve the guide, and the reviewer's own judgments favor keeping it. Does it indicate what the reviewer values?

Consider first these cases, using independent randomness for the decision procedure.

- Pick a guide $`H`$ by choosing one column independently and uniformly in each row. Choose an independent fair bit $`B`$.
- For rejection ($`B=0`$), every proposal fails just the requirement the guide points to.
- For approval ($`B=1`$), use the same construction but repair the indicated defect in one independent uniformly selected row $`J`$. Now that proposal passes everything.

With probability $`\epsilon`$ instead, keep a uniform independent guide and fair decision bit, and draw a random matrix giving the specified answer, with positive probability for every such matrix. For positive $`\epsilon`$ every possible matrix occurs with every guide. Thus there is **no logical constraint** allowing the reviewer to infer approval directly from the mere existence of the guide. In fact the guide alone is statistically independent of approval even in the ordinary population. Altering it alone never changes the correct answer.

## Proposition 170 · Near-unavoidable attention to an answer-irrelevant judgment

Let a policy make a decision with overall error probability at most $`\eta`$ on this population. If $`C`$ is its expected number of requirement checks, then

$$
\Pr(\text{consults the guide})+
\frac{4C}{n(n+1)}
\ge 1-\epsilon-2\eta .
$$

With the guide, **exact** decisions on all inputs are possible in at most $`2n-1+\epsilon n^2`$ expected checks. Without the guide even modestly fallible policies require quadratically many checks. With $`\epsilon=n^{-2}`$, any nearly error-free policy using a subquadratic expected number of checks must consult the guide on nearly every instance, as $`n`$ increases.

**Proof.** Work first outside the exceptional fraction. Couple a negative and a positive instance, using the same guide, algorithmic randomness and repaired row $`J`$. Only the indicated entry in that row differs. To give different answers the policy must check that entry. In particular it must either consult the guide before the paths diverge, or hit that entry without first consulting the guide. The probability of this disjunction must be at least $`1-2\eta/(1-\epsilon)`$, since on these coupled runs the sum of error probabilities is at most $`2\eta/(1-\epsilon)`$. Use $`\epsilon<1`$.

On the negative run, count the distinct rows in which a defect is found before any consultation. Conditional on this search its chance of containing row $`J`$ is the count divided by $`n`$. It costs on average at least $`(n+1)/2`$ checks per defect so found. To see this, fix all other rows and the random tape. In a given row consider the distinct queries before stopping or consulting the guide if the row kept passing. If there would be $`k`$ such checks, success has probability $`k/n`$. Until the defect or the cutoff, the expected number in that row is at least

$$
\sum_{i=1}^{k}(n-i+1)/n
=\frac{k(2n-k+1)}{2n}
\ge\frac{n+1}{2}\,\frac{k}{n}.
$$

Adaptation and revisiting a cell cannot improve the inequality. Thus hitting the particular defect before consultation has probability at most twice the conditional expected check count on the negative run divided by $`n(n+1)`$. That run has population weight $`(1-\epsilon)/2`$. Consultation before divergence occurs on both runs or neither. Multiplying by $`1-\epsilon`$ proves the bound.

With the guide, check the indicated requirement of each row. Whenever it passes, verify the rest of the row until a failure or certification of the row. Approve on the first certified row, otherwise reject. This is always correct. Outside the exceptional fraction it needs at most $`n`$ indicated cells and one set of $`n-1`$ other checks, and otherwise at most $`n^2`$ distinct checks. $`\square`$

**How much would the judge pay?** For an organization minimizing effort subject to an error requirement, with $`n=100`$, $`\epsilon=.0001`$ and $`\eta=.05`$, abandoning the guide requires at least 2,272 checks on average. Keeping it requires at most 200 for a zero-error procedure. In units of check cost the judge could rationally pay over 2,000 per case for a clue with **zero** mutual information about the verdict. Charging one check per entry of the guide still leaves a large gain. This is a comparison at a given standard of performance. An unlimited sacrifice to keep an aid does not follow when the loss of making the wrong decision remains bounded in the same units.

**How is this different from an end?** The organization has ample reason to preserve, voluntarily buy and act on the recommendation about which conditions to examine. It can do so every day and pass the guide on to its successors. Every term in this explanation can nevertheless be derived from the fixed requirement to adjudicate correctly at low cost. The guide's *contents* can be changed on any one case without changing the fully informed verdict. An answer about **what to examine next** can be essential for pursuing a goal while being wholly irrelevant to **what counts as success**. Conversely a genuine direct interest in the object need never be consulted in many ordinary purchases. Those are distinct directions of failure for a proposed test of terminality.

**Review.** The measured importance of a signal depends on the other available experiments and how it can change the strategy for obtaining them. This does not establish the absence of an end, or even the absence of a distinct preference for keeping particular files in an actual agent. It tells us why such data alone could be quite uninformative about that preference. A controller can have quite different reasons for its present purchase, its method of shopping and the preservation of its ability to shop.
