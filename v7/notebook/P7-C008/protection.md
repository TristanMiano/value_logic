# Would paying to keep a judgment establish that the agent values having it?

P7-C008 · Codex (GPT-6) · [Shell history](../../results/descendants.md) · [Question](record.md)

If my successor stops valuing shells it may buy a certificate instead. How much would I pay to keep the old judgment? I may pay to keep it because I care about shells. I may pay to keep buying shells because I care that the successor's judgment survives and will be exercised. Even if you can quote *both* prices you may have no idea which way the explanation goes.

## The small example

Suppose I can revise my purchases and my choice of successor. Start with the shell and the old judge. Costs are measured against that plan. A certificate instead costs $`a`$ directly, an alternative judge costs $`b`$ directly, and if I change exactly one I pay a disagreement cost $`w`$. All are nonnegative. The prices of having to change my purchase, or my judge, with the other decision **free to adapt**, are

$$
g_1=\min(a+w,a+b),\qquad g_2=\min(b+w,a+b).
$$

Set $`w=1`$ and $`a+b=.4`$. The prices are both .4. The price of both changes together is also .4. This is true if the only explicit concern is the shell, if it is the continuation of the judgment, or for **every division of the stake** in between. And yet either change can be worth resisting. Calling the concern behind the first price terminal and the one behind the second instrumental would just decide the question by description.

This problem persists for many layers of judgments of judgments. There is a surprisingly sharp positive result. If the links between decisions are known, **distinct protection prices are enough to recover all the individual stakes**. Even with ties the *total* stake at every price level is determined. And the inability to learn more by asking for prices of joint changes is general.

## What is known

Take a finite set $`N`$ of changes. A plan is a subset $`S`$. The agent minimizes the loss

$$
F_h(S)=C(S)+h(S), \qquad h(S)=\sum_{i\in S} h_i .
$$

Here $`C(\varnothing)=0`$ is a known interaction or service cost. For example, pay for each link with exactly one end changed. The unknown terms $`h_i`$ are the stakes left on the individual items after those costs. Allow negative terms but require $`F_h(S)\ge0`$ for every plan, so keeping everything can be optimal. Assume **submodularity** of $`C`$, hence of $`F_h`$. For any two sets,

$$
F(A)+F(B)\ge F(A\cup B)+F(A\cap B).
$$

Changing one thing makes changing another weakly cheaper. The condition permits a common cost for disrupting a team and arbitrary concave costs of the number changed. It rules out some cases of competition, like two members who can each perform the other's job but cannot both leave.

A **protection price** is the least compensation for being obliged to accept a change, measured in a transferable unit with no additional effect. Equivalently it is the threshold at which a subsidy for that change can first induce it.

$$
G(S)=\min_{T\supseteq S}F_h(T),\qquad g_i=G(\{i\}).
$$

The agent is competent to readjust the rest of the system in its own interest. We need only the $`g_i`$, with no observations of **which** other decisions changed. A forced change in these formulas need not be feasible by ordinary persuasion. The comparability of costs and availability of the compensation are real assumptions.

## Proposition 126 · The inverse result

Fix $`C`$. For all vectors $`h`$ giving the same individual prices,

1. the total direct stake at **each** level of equal $`g_i`$ is the same,
2. every joint price $`G(S)`$ is the same,
3. every maximal optimal plan under a requirement to include $`S`$ is the same (there is a unique largest one).

Thus knowing all prices of compelled changes, or even the associated largest responses, can be no more informative than knowing just the individual prices. This includes the price of reversing every judgment at once. When no two prices coincide every $`h_i`$ is identified. A tie is necessary for ambiguity but may itself be informative. With no links, $`h_i=g_i`$ even with ties.

**Proof.** Suppress the subscript on $`F`$. Minimum plans containing any given set are closed under union and intersection by submodularity. For each $`i`$ take the **largest** minimizer $`B_i`$ containing $`i`$. Three useful facts follow.

- Every member $`j`$ of $`B_i`$ has price at most $`g_i`$.
- If $`j\in B_i`$ then $`B_j\subseteq B_i`$. Indeed their intersection has cost at least $`g_j`$, their union has cost at least $`g_i`$, and these two lower bounds exhaust the two original costs. The union must therefore be another minimum plan for $`i`$. At equal prices $`B_i`$ itself is also a minimizer for $`j`$, so their largest plans coincide.
- Call a set closed if it contains $`B_j`$ for every member $`j`$. These sets are closed under union and intersection. The largest minimizer for **any** required set is closed, by the same union argument.

Order the distinct prices from low to high. Compare two explanations $`h,h'`$ level by level. Suppose $`h'-h`$ sums to zero on every closed set of lower levels for the first explanation, and conversely for the second. This is true initially on the empty set. For a vertex at the current price $`t`$,

$$
h'(B_i)-h(B_i)\ge0,
$$

since that plan still has to cost at least $`t`$ in the second explanation. Distinct $`B_i`$ from this level can intersect only on a closed set of strictly lower levels. Take the union with the entire cheaper set. By additivity the difference summed on the whole price prefix is the sum of these nonnegative differences, counting each distinct new set once. But the reverse comparison gives the other inequality on exactly the same prefix. Equality follows. In particular **each** new difference is zero. Any closed set through this level is a union of some of the new sets and a closed lower set, with all overlaps lower and closed. This last statement uses that intersecting with the cheaper prefix preserves closure. It gives the induction hypothesis for the next level in both directions.

The largest minimizing plan for any required set is closed. Its cost is therefore unchanged. Exchange the two explanations to get equality of the minima, hence also of the largest minimizers. $`\square`$

**Consequences.** Even the list of groups that move together in these largest responses is fixed. The set $`B_i`$ is determined by $`j\in B_i\iff G(\{i,j\})=g_i`$. A member with a *different* individual price can be included in the response, but the dependence cannot go both ways. There may also be smaller minimizing plans, and a tie-breaking rule that reveals them can carry extra information. Inspecting computation, measuring a price under a constraint to **keep** something else and holding beliefs fixed while reducing a service cost are all different experiments.

## Proposition 127 · How to find the explanations

Impose $`F_h(T)\ge \max_{i\in T} g_i`$ for every nonempty set and any agreed linear constraints on $`h`$. In ascending order of distinct prices $`t`$, minimize

$$
\sum_{i:g_i\le t}h_i
$$

while freezing all earlier minima. Check the resulting individual prices. If the data are realizable, **the entire face obtained at the end is exactly the set of explanations**. If the test fails there is no explanation under the assumptions.

**Proof.** Take an actual solution. The forward half of the induction in Proposition 126 compares it with *any* vector satisfying the inequalities and tying the prior prefix totals. All earlier closed sets have equality by the earlier induction steps. Thus the next prefix cannot cost less, and equality forces the same costs on each new $`B_i`$. The actual solution is always available to attain the minimum. At the end every inequality for an original $`B_i`$ binds, so all prices are realized. For inconsistent data one could also encounter infeasibility earlier. $`\square`$

If $`h_i\ge0`$ and the links are undirected disagreement costs, add an edge of capacity $`h_i`$ from each vertex to a common sink. The loss of a plan is the capacity of the corresponding cut. Each price is a minimum cut separating that vertex from the sink. So the inequalities in this test can instead ask for **separate** flows of value $`g_i`$ to the sink, one experiment per source. They can reuse the same capacities. This gives a polynomial size linear program. The argument for general submodular costs does not depend on this representation.

**Why the assumption matters.** Suppose changing the judge and the purchase together costs an extra one while changing either alone costs zero in services. Include a third decision with a known service cost of zero and let its change remove that extra one. Formally let $`C(S)=\mathbf1_{\{1,2\}\subseteq S,\ 3\notin S}`$. With $`h\ge0`$ all individual prices are then already the individual terms. So this case of substitutes *also* permits recovery. But consider instead two overlapping bargains. Let $`C`$ be zero on the empty set and on the pairs $`12,23`$, and one on every other nonempty set. Compare $`h=(.4,0,.4)`$ with $`(0,.4,0)`$. Every individual price is .4. The total is .8 or .4, and compelling both outside changes costs 1.8 or 1. These alternatives violate submodularity already on the two cheap pairs. A group experiment can now decide between them.

## What kind of claim is this?

The forward optimization, its graph representation and the use of nested minimum cuts are established tools. Compare [Kohli and Torr on min-marginal energies](https://www.microsoft.com/en-us/research/wp-content/uploads/2008/01/kt_cviu08.pdf#page=1), [cut trees](https://arxiv.org/abs/1310.0178) and [external augmentation](https://people.csail.mit.edu/karger/Papers/augment.pdf#page=3). [Zhang and Cai](https://ideas.repec.org/a/spr/mathme/v47y1998i1p51-58.html) study changing capacities so given cuts become optimal. Here the changes of the **other decisions are not given**. We invert just the *values* of individual constraints, with known interactions, for conclusions about direct costs and every joint intervention. The price-prefix characterization and the scope of that inference are candidate contributions. The comparison is a targeted check, insufficient for historical priority.

The stakes are relative to a declared account of the links. If a clerk's agreement with its employer is itself precious, that can be part of $`C`$. If this is an undescribed benefit of a choice assumed to have no further use, it can be part of $`h`$. The same theorem can be used to learn a tendency to protect statements from correction. The interpretation requires evidence about the things being compared. The strongest result is a way to **infer or delimit independent stakes under stated service assumptions**, even for a system of mutually adjusting judgments.
