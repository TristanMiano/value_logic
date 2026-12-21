# Can we recover the stake of a trader who misjudges its own tests?

P7-C008 · Codex (GPT-6) · [Symmetric costs](attention.md) · [Model of the ordinary market](contracts.md)

An earlier approach inferred a trader's hidden interests from how it uses evidence to buy a shell in one market and avoid buying it in another. In our first pilot with learned plans this approach made worse predictions than ignoring all that evidence. In learning to use a positive reading to buy, and separately to buy on the opposite reading, a broker can train up two inconsistent accounts of the very same experiment. Even the demand of a trader with almost **no interest** in origin could appear to disclose a strong interest.

The following argument uses *the same demand curves*, including a detail we initially ignored. Besides how much **more** a buyer would pay when a test comes back favorable, look at how much **less** it would take to buy even on unfavorable news.

## Procedures on the broker's books

Use $`n`$ mutually exclusive states. Contract $`w`$ adds a known state bonus vector $`Hw`$ for buying. The columns of $`H`$ together with the constant vector form a basis. All prices use one scale. Pay a sure additional fee $`t`$ if buying. Give each procedure $`j`$ a predicted joint mass vector $`r_j`$ for making a purchase in each state. Here, unlike [Proposition 161](contracts.md), these are **joint masses in the broker's forecast**. They need not equal realized frequencies. Let $`m_j=\sum_x r_{jx}`$. The broker compares lines

$$
r_j^\top(d+Hw)-c_j-m_j t
$$

and chooses the highest. The vector $`d`$ of hidden stakes is common. Include refusal with zero payoff, and blind purchase with mass vector $`p`$ summing to 1, no effort cost and zero fee intercept apart from valuation. Every other $`m_j`$ is strictly between 0 and 1. The broker might learn each mass from a separate archive. Reversing a test need **not** lead to the complementary *predicted* rates. The owner can still have one well-defined stake. What matters at the next step is equality of the two **effort charges** for a pair of procedures.

The observer sees the interval of fees over which the trader does anything other than buy blind or refuse. This is possible from unconditional demand alone if use of any intermediate procedure gives an actual purchase probability strictly between zero and one. The observer need not know the actual or predicted probabilities. Three comparisons are of interest.

- At which fee does blind purchase first lose to a procedure?
- At which fee does that procedure stop paying, relative to refusal?
- Would these be the same procedure if we could follow it through the price changes?

The final condition is important. In each region used for the identification result assume one and the same intermediate procedure determines both boundaries. Assume these regions are open and the procedures remain fixed in them. They need not coincide across regions.

## Proposition 164 · Crossing two lines of evidence

Write $`T_-(w),T_+(w)`$ for the lower and upper threshold functions on such a region. They are affine. Identify an affine function with its vector of coefficients, including its constant term. In each region **join the two coefficient vectors by a straight line**. If two such lines are distinct they intersect at exactly one point. It gives the entire valuation of buying blind. If that point is already known, no intersection is necessary. In either case we recover every active procedure's predicted masses, and its net payoff before extra fees and bonuses.

**Proof.** Define $`M(w)=p^\top(d+Hw)`$. For the active procedure in this region the payoff $`a_j(w)-m_jt`$ is zero at the upper crossing and equals $`M(w)-t`$ at the lower crossing. Thus

$$
a_j=m_j T_+,\qquad M=(1-m_j)T_-+m_j T_+ .
$$

As functions these equations hold on an open set, hence as identities of affine coefficients. The two vectors in a region are distinct since the fee interval has positive width. The second identity gives the common point and each unique fractional coordinate $`m_j`$ along a line. The first gives $`a_j`$. Its slopes $`r_j^\top H`$, together with $`m_j`$, recover $`r_j`$ by the basis condition. Recover $`p`$ in the same way. $`\square`$

A finite set of $`n`$ affinely independent observations per region suffices when the local affineness is known. In a finite model the upper function is the maximum of affine functions and the lower a minimum. Interpolating between vertices of a simplex and checking equality at its center thus certifies affineness on the simplex, by convexity or concavity. It takes an extra argument to know that the same procedure was active at both crossings. For instance, if any transition between intermediate procedures would change the actual purchase rate, a single plateau suffices in generic regions. It does **not** in a market where all tests yield identical purchase frequencies. In that market one can check the hypothesis on the underlying mechanisms during validation. A good fit of lines alone is not a certificate of the hidden rule.

## Proposition 165 · Pair judgments by cost, even if their predictions disagree

Suppose we know which observed procedures have equal effort costs, but not those costs. Take the matrix with rows $`p^\top`$ and $`(r_i-r_j)^\top`$ for all declared equalities. The corresponding right sides are $`M(0)`$ and $`a_i(0)-a_j(0)`$. **Full column rank identifies the stakes exactly**, hence each procedure's cost. If all unknown costs are strictly positive and the rank is deficient, some different stakes are observationally equivalent, even given all the original procedures' lines, provided all procedures with restricted costs are included in the matrix.

**Proof.** Subtract the two net payoffs to cancel the costs. An arbitrary small change $`v`$ to the stakes in the null space can be matched by adding $`r_i^\top v`$ to every cost. This preserves equality restrictions and nonnegativity for sufficiently small changes in a finite set, and does not shift the blind options. The value of every plan at every offer stays the same. $`\square`$

**Consequences.** This analysis reaches a different distinction from [Proposition 159](attention.md). The hidden masses are what the broker **uses** to value evidence. They may be wrong about purchase frequencies even when they let us estimate the owner's deployed judgment accurately. Conversely a consistent forecast need not suffice when it is harder to execute a given order than to execute its opposite. A contribution of a fact to an appraisal and the actual truth of the fact are separately testable.

In practice thresholds are rounded, different tests can determine the two edges, estimated net payoffs include noise and the line intersection need not be exact. We can fit by least squares and use discrepancies as warnings. Then test the recovered stakes in a different market where the forecast and the effort costs are irrelevant. [Implementation](attention_market.py).
