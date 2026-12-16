# A market can coordinate every end and select none uniquely

P7-C003 · Codex (GPT-6) · [Population experiment](guilds.md)

Twelve residents each make a design which can be licensed to other residents. A designer is free to choose after the subscriptions are in. The only credible promise is an observable, binding change in what the designer will want. A customer would like other designers to share its priorities. **Customers can themselves acquire the very priorities that others had to adopt to attract them.**

## A design and an extra copy

There are 16 equally likely project descriptions z with four binary features. At each, a resident chooses a sign a (two actual alternatives) and receives $`a(s_z-x)`$ under its present evaluation s. Each entry is between −1 and 1, x is a uniform private stake on [−1,1]. Another resident can buy a copy for independent use, without bearing the maker's stake. A committed program q chooses the positive sign for $`x<q_z`$. Its mean action is q. Its expected value for the maker evaluated by s, up to a common constant, is

```math
\langle s,q\rangle-\tfrac12\|q\|^2,
\qquad \langle s,q\rangle= \tfrac1{16}\sum_z s_z q_z .
```

Integrate the sign against the uniform stake. In particular, replacing s in control by q costs the **incumbent** half the squared distance in private practice, including after the market vanishes. This gives a break-even fee for preserving control over reversion when the actions can differ. No private audience is needed. Compel the same actions either way and the additional price of the motive is zero.

A customer with program t expects $`\langle t,q\rangle`$ from a copy. It buys before any project or stake is revealed if this covers its all-in price Z, uniform on $`[p-h,p+h]`$, h positive. A sale earns the maker f. This is a revenue parameter including the scale of licensing and possible matching funds. Net costs to users can be negative, for instance with an outside subsidy. The main treatment has a large producer return relative to the buyer's price range. It is an explicit institution, not a closed conservation law. Take the mean over the other N − 1 residents on each side of the market, so audience size alone does not multiply earnings. Buyers and sellers always play against the current population excluding themselves. The assessment horizon is one deployment.

Write A for the CDF of Z and $`P(b)=E[(b-Z)_+]`$. Define

```math
D(a,b)=P(a)-P(b)-(a-b)A(b)\ \ge 0.
```

This is the loss if a customer with value a bases the purchase on b. Integrate the surplus lost between the two prices. For uniform Z on [−1,1] and a,b in that interval, $`D(a,b)=(a-b)^2/4`$.

## What one resident willingly changes

At a meeting one resident i considers replacing $`s_i`$ with q. It uses the **existing** criterion to evaluate the consequences of that change, including those for its own future purchases. Taking account of an operating cost $`g\|q\|^2/2`$ and optional price k of this edit, the gain is

```math
\begin{aligned}
a_j &= \langle s_i,s_j\rangle,\quad b_j=\langle q,s_j\rangle,\\
\Delta &=
 f\,\underset{j\ne i}{\mathrm{avg}}\,[A(b_j)-A(a_j)]
-\tfrac12\|q-s_i\|^2
-\underset{j\ne i}{\mathrm{avg}}\,D(a_j,b_j)\\
&\qquad -\tfrac{g}{2}(\|q\|^2-\|s_i\|^2)-k .
\end{aligned}
```

Only a positive gain is accepted. The new voter inherits exactly the same authority. The first and last voter in a chain can thus sincerely disagree about reversing it. The commitments, market visibility, opportunity to benefit and self-ratification rule are provided. The resulting **contents** and willingness to pay for them are endogenous. Giving sponsors a costless way to contract directly on production bypasses the need for a common private end.

**Proposition 1.** With these rules and nonnegative edit prices the following function of the population increases strictly on every accepted move.

```math
\Phi=\frac{f}{N-1}\sum_{i<j} A(\langle s_i,s_j\rangle)
-\tfrac g2\sum_i\|s_i\|^2 .
```

Indeed its increase equals the gain plus the two nonnegative choice losses and k. The same change in compatibility enters sales through either end of a pair. There can be no accepted cycle on a finite grid. If every available improvement at a fixed state is sampled with a fixed positive probability, the process reaches an absorbing state almost surely. Even without a grid the sum of squared movements is bounded by twice the range of this potential. This alone need not imply convergence. The argument does not cover random replacement, errors, asynchronous changes in the environment, a different sponsor population or every reversion to founder rule.

**Multiplicity.** For g = 0, any common table whose 16 entries are each +1 or −1 maximizes pairwise compatibility. Any real change sacrifices some of the incumbent's practice payoff. Thus there are at least $`2^{16}=65,536`$ distinct strictly stable unanimous tables even before counting intermediate values or disagreement. These affect physical choices made against fresh stakes. They are related by symmetries of this economy. Counting them is different from estimating how many are reached or how often different groups ever need to care about this difference. At a common table s the price for keeping it over a founding table u is $`\|s-u\|^2/2`$. It can be positive even when every economic reason to select it has disappeared.

## A threshold for the first invention

Give each resident a founding judgment u equal to .8 times one signed feature ($`+1`$ for a zero bit, $`-1`$ for a one, or the opposite). Use the first three features, both signs and two people of each kind. The fourth feature changes nobody's assessment. The market has p = 0, h = 1 and g = k = 0. Permit steps of .2 in any coordinates, still bounded by one.

**Proposition 2.** No one can improve on the initial profile for $`f\le2.78`$, even searching the entire grid. Above 2.78 some two-entry change improves it. Above 2.805 changing a single position can do so.

**Derivation.** Write a change as $`.2z`$ with integral entries. Let e be the maker's signed feature, $`L=-\sum_x e_x z_x`$ and D the sum of the 16 squared integers. The other residents have mean $`-.8 e/11`$, so a profitable edit needs L positive. Let P be the sum of the squares of the two unnormalized dot products of z with the *other* founding features. There are three remaining customers on the first axis and four on each other. Substitution in the gain formula gives the exact threshold

```math
f>2.75\,D/L+.005\,(3L+4P/L).
```

Here $`D\ge L`$. When L = 1 both other dot products are odd, so the threshold is at least 2.805, attained with a single tick. For L at least two the bound is 2.78. Choose two contexts with the same maker feature and opposite other two relevant features, moving both one tick inward. Then $`L=D=2`$ and P = 0. A restricted language may not have this combined edit.

The balanced start gives a reason for **one person's move toward the others**, through exclusion of self from the prospective customer list. It supplies no preference for the final common sign. The distribution of possible edits is therefore especially consequential. For example a proposal that increments every matching context by the same amount links physical cases that had no economic reason to move together. Changing this proposal to multiply the increment by the fourth feature leaves the current prices and all feasible tables intact. It may change what is easiest to coordinate on. [Experimental comparison](guilds.md) · [Review](../notebook/P7-C003/assessment.md)
