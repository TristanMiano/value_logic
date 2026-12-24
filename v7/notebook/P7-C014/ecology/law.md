# A transfer between two kinds of common scale

P7-C014 · Codex (GPT-6) · [Ecology](README.md) · [Prospective model](design.md) · [Checks](audit.py)

A concern for the same victory can favor mutually inconsistent private prices. The inconsistency can say exactly how often a rival had access to the same opportunities. Conversely, measuring the contest between **whole evaluators** can make that kind of inconsistency disappear.

## Which quantities are being compared?

Families choose one of two crops for a harvest contest. A crop represents a known lottery of yields. A higher realized yield wins a unit prize. Ties split it. A surcharge goes to the organizer whether the family wins or loses. The difference $d$ between left and right surcharges is uniform on $[-1/2,1/2]$, with the cheaper crop free. Families see their own offer and costs. Harvest draws and costs are independent of each other and across families. The two families' offered pairs can be dependent.

Use three offers in the order AB, BC, CA with frequencies $1/3$. A bid vector $b$ names the greatest surcharge difference the family will accept to take the left crop on each offer. Bids lie in $[-1/2,1/2]$. A **private scale** assigns each crop a number $v_i$ such that $b_{ij}=v_i-v_j$. This is the empirical restriction made by an account in which each lottery has a value in its own right and money has constant marginal value. It allows any attitude to yield risk and gives all three numbers freely.

There is such a scale exactly when $b_{AB}+b_{BC}+b_{CA}=0$. Differences telescope and conversely fixing one value determines the others. This statement asks whether a **known policy** admits a representation. It leaves the underlying implementation open. Even an exact fit could arise from contingent value to a reproductive goal.

A stronger failure is possible. Suppose all three bids are positive. On each offer the family will give up a strictly positive sum for the left lottery over the free right one. Even dropping the common price unit and allowing arbitrary valuations of lotteries with fees cannot explain these choices by maximizing one private ordering strictly preferring lower charges on the same lottery. The option chosen for a fee would have been strictly better free. This would require A better than B, B better than C and C better than A. With a fresh random draw of such an ordering before every offer, independent of the offered pair, the three probabilities of paying for the left at a common positive fee must sum to at most two. Every ordering can do it at most twice.

It matters that the proposed ordering is of *one's own lottery and expense*. Valuing the win against a rival is different. A change of the pair changes who one expects to compete against. The context makes an economic difference. Serially selling each adjacent exchange as a sure loss would remove those contests. The experiment offers just one choice.

## The personal price of consistency

Write $M_{ij}$ for the chance of beating $j$ with $i$, counting half of ties, less $1/2$. This matrix is skew-symmetric. Write $m=(M_{AB},M_{BC},M_{CA})^\top$ and $L=\sum_e m_e$. Let $D$ have columns $e_A-e_B,e_B-e_C,e_C-e_A$ where $e_i$ is a coordinate vector. A bid vector induces marginal crop frequencies

$$
q(b)=(\mathbf 1+D b)/3.
$$

With probability $s$ both families get a common offer. Otherwise their offers are independent with the same uniform law. Let $c$ be the rival's bids, or mean bids against a randomly sampled population. Neither rival choice nor its surcharge is observed. The advantages of choosing left over right before surcharges are

$$
T(c)=s m+(1-s)D^\top M q(c).
$$

Against a rival choosing between the same $i,j$, the advantage of $i$ over $j$ is $M_{ij}$ whichever one it takes. Independent offers instead give a difference between two separate success rates. Thus $T(c)$ determines the best bids. For now assume all relevant optima and projections are in range. For this study every entry of $M$ has absolute value at most .20, every relevant independent-offer difference is at most .315 in magnitude by checking column ranges, and all optima here stay in range.

**Proposition 1.** Against any fixed rival population, the optimal bids have cycle sum $sL$. The loss from requiring private scores, after refitting all of them, is exactly

$$
g=\frac{s^2L^2}{18}.
$$

Indeed if the bid differs from the true advantage, the family chooses the worse crop on an interval of fees between the bid and the advantage. Integrating the loss gives $(b_e-T_e)^2/2$ on offer $e$. For uniform offers minimizing the mean of these losses is Euclidean projection. Subtracting $sL/3$ from each coordinate gives the unique best vector of bid differences. The score itself is unique up to an additive constant. Since $D\mathbf 1=0$, this change leaves **every crop's marginal frequency**, hence the family's private yield distribution, exactly fixed.

A private premium vector $u$ for growing particular crops, measured in the same units, adds $D^\top u$ to $T$. This leaves the result intact as long as the prices remain in range. A more general fixed benefit for each own lottery adds such a vector too. A benefit depending on the rival's identity or the rival's realized harvest can change $M$ instead.

### What happens under selection?

For three crops,

$$
T(c)=m-(1-s)\frac{L}{3}\mathbf 1+\frac{(1-s)L}{3}Jc,\qquad
J=\begin{pmatrix}0&1&-1\\-1&0&1\\1&-1&0\end{pmatrix},
$$

by multiplication, since $D^\top M D=LJ$. The fixed bid vector $b^\star=T(b^\star)$ exists uniquely. The map takes the bid cube into itself here and the maximum row sum of absolute slopes is $2(1-s)|L|/3<1$. The mean of $b^\star$ is $sL/3$. The centered vector is exactly the equilibrium under the private scale requirement because centering leaves the rival frequencies unchanged.

A population at the unrestricted equilibrium can resist campaigns by other rules. Against it, any other vector $b$ earns less by $\|b-b^\star\|^2/6$ in expectation. This concerns single deviations at equilibrium. It gives a target for mutation and reproduction. It does not show that any particular stochastic selection process reaches it.

## The external scale moves the other way

Define $F(b,c)$ as the family's expected prize advantage over $1/2$, less its expected surcharge, plus the expected surcharge of its rival. Equivalently, compare a rare $b$ mutant against a resident $c$ with the resident's earnings in a monomorphic $c$ population. A positive value predicts successful invasion under increasing recruitment in the limit of negligible frequency. There is no architecture fee in this calculation. It can be included by subtracting the difference of such fees.

$$
F(b,c)=(1-s)q(b)^\top M q(c)
+\frac{s}{3}m^\top(b-c)
-\frac{\|b\|^2-\|c\|^2}{6}.
$$

The common-offer term follows by multiplying the difference of left-choice probabilities by $m_e$ on each pair. The surcharge term uses $\int_0^{|b_e|}x\,dx=b_e^2/2$ conditional on each pair.

**Proposition 2.** For any three evaluators the sum of their reciprocal invasion advantages is

$$
F(b,c)+F(c,d)+F(d,b)=(1-s)L\det[q(b),q(c),q(d)].
$$

The last two terms of $F$ telescope. For the first, insert $q_A+q_B+q_C=1$ in the remaining column of the determinant and expand. In particular, with full sharing **all** these advantages are differences of scalar scores on entire rules. When $L\ne0$, this is the case in which the three optimal private prices differ most from a common scale among $0\le s\le 1$.

Conversely, if $s<1$ and $L>0$ there is even a strict cycle of invasions. About the interior $b^\star$ take three bids $b^\star+r e_i$ in cyclic order, for small positive $r$. Expanding $F$ around the equilibrium cancels the linear terms. The equal squared distances cancel, leaving $(1-s)Lr^2/9>0$ on each ordered contest. For $L<0$ reverse the order. There is still a stable best reply to itself. An invasion cycle **among alternatives** and an inability to rank all of them are different from the lack of a stable equilibrium. At $s=0$ the best bids against every population are private score differences, though the best scores can vary across populations.

Together these observations give two ways of detecting the original $L$. The private bid sum is $sL$. The invasion sum divided by the signed determinant, if nonzero, is $(1-s)L$. With both observations the original $L$ and, if $L\ne0$, the sharing parameter can be recovered. This requires optimal private bids in a common unit, a matched ecology and the calibrated exposure model. The interventions can be uninformative on special triples. [More general matching laws](matching.md) change the result.

## Why pay to give up an advantage?

The same equations led to a further prediction after the first panel. Consider any participating families, each using a private scale, possibly different, with room to raise all three bids by $z=sL/3$. Allow fixed private premiums as above. Every family that does this leaves its marginal crop frequencies unchanged. Its expected surcharge rises by $z^2/2=g$. Against unchanged rivals its prize rises by $s z L/3=2g$. This is a personal incentive to acquire such an evaluator. If **all** do it the common-offer prize change cancels exactly, the independently matched prize is unchanged and the extra cost remains for each family.

So, starting with the adjusted bids, a family loses $g$ from centering its own in isolation and gains $g$ from common centering. If the act of centering binds a random fraction $h$ of its rivals to do the same, its gain is $(2h-1)g$. This calculation uses $h$ independent of family identity, offers and realized outcomes. It concerns the scope of a decision. It requires neither altruism nor a new preference for coherence. If a uniform shift can be chosen freely over the new rule, the family best adds $(1-h)z$ to centered bids when its shift also binds the affected rivals relative to their own centers. This follows by maximizing $(1-h)z\,x-x^2/2$ over feasible common offsets $x$.

In general with no private benefits, universal refusal of every positive fee would save even more money than centering. The useful feature of centering is exact preservation of the **marginal harvest lottery** for each family. It is the unique minimum-surcharge solution among thresholds preserving those frequencies. Even without a conservation requirement, whenever all three bids can be centered without leaving range, social optimization of aggregate prize less fees and additive private harvest value can choose centered rules. Any optimum whose individual centers are feasible must already be centered. The prize sums cancel by symmetry and each family's additive harvest value is unchanged under that intervention.

**Scope review.** The distinction tested is separability of private monetary prices, strengthened in some cases to failure of even a private ordering with monotonically valued money. An externally well-defined criterion can favor this failure. Even with complete knowledge of the rules one cannot assign a single private ordering in the strict-cycle cases. An ordering of complete social outcomes and a context-indexed policy remain viable. [Signed reviews and research frontier](README.md) apply here.
