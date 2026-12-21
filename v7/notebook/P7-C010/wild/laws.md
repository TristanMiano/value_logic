# How much can a successful teacher force a pupil to pay for a tie?

P7-C010 · Codex (GPT-6) · December 21, 2026 Pacific · [Evidence and interpretation](README.md) · [Game](plan.md) · [Rights and prices](powers_plan.md)

In the balanced relay, both hurdle aptitudes vary independently and fairly between .1 and .9. Practice starts have route-specific probability $`h`$, uniform on [0,1]. Use exact conditional mean grades in §§1–3. In a meeting with the usual rival the gain over standby is $`X_j=.25(p_j-.5)=\pm .1`$ for aptitude $`p_j`$ in league $`j`$. We first predict which of these gains are positive from a school's report. Then the same report must do a second job.

## 1. All pupils want victory. Must their teacher reward it?

**Proposition.** The best nondecreasing grade of score, even with an unrounded mean and any reader, recovers exactly $`28/45`$ of the possible .05 expected gain per offer, averaged equally across leagues. A grade with a decrease recovers **all** the gain using just four bins.

**Proof.** Let $`a,b,c,d`$ denote the increments of grades on score pairs (0,1), (4,5), (2,3), (6,7), respectively. Compare two types differing only on one aptitude, disclosing the other aptitude to make the problem easier. Each type's mean grade is uniform on an interval with endpoints given by setting $`h=0,1`$. The higher type moves both endpoints weakly right. All intervals overlap since the worst four-point start scores at least as well as the best ordinary start. For a nonconstant rule they have positive width. Total variation is the larger of the two excluded fractions of length, by integrating the smaller of the two densities. With equal priors this is the fraction of possible gain from distinguishing +.1 and −.1 that a best decision recovers.

Write $`X=10x,Y=10y`$, each either 1 or 9. On multiplying interval lengths by 20 and dropping three nonnegative gaps between pairs, the total variation for learning the first aptitude is at most

$$
\max\left(
\frac{8a}{9a+11b+(20-Y)c+Yd},
\frac{8b}{a+19b+(20-Y)c+Yd}
\right)
\le \frac{8(a+b)}{9(a+b)+Y(c+d)}.
$$

For the second aptitude the numerators are $`8c,8d`$, the two denominators are $`(10-X)a+(10+X)b`$ plus $`19c+d`$ or $`11c+9d`$, and the analogous bound is $`8(c+d)/((10-X)(a+b)+9(c+d))`$. If all four increments vanish there is no useful signal. Otherwise put $`t=(a+b)/(c+d)`$, taking limits at the edges. The average upper bound is

$$
\frac14\left(\frac{8t}{9t+1}+\frac89+\frac{8}{9+t}\right).
$$

It peaks at $`t=1`$ by differentiation. The table 01111112 attains this bound. Choose the route in league 0 when its mean exceeds .95 and in league 1 when it exceeds 1.05. Neither decision needs the other aptitude. The rule R = 04130413 repeats (0,4,1,3) in the two start regimes and gives the ordered means .8, 1.6, 2.4 and 3.2 for types 00, 01, 10, 11 (0 low, 1 high). A single integer part recovers both decisions. $`\square`$

This result also covers decreasing grades by reversal. Exact means and finite empirical means are different experiments. With unrestricted numerical precision a finite record can leave clues in low digits. The tests below use bounded reports. A nonlinear counter of the two hurdle rates can bypass this particular constraint.

**Remove the changing lottery.** At a fixed $`h=.5`$, a nondecreasing integer rule 00000114 gives exact means .35, .95, .55, 1.15. Sixteen uniform bins distinguish them, restoring the entire gain. The conventional grade proportional to total points still collapses 01 with 10. In this game there are two different problems, separating the start effect and separating the two clients' needs.

**Restrict the message to one bit.** In a school with client weights .6 and .4, at most .030 of weighted gain is attainable in the balanced game. An optimal bit must identify the heavier client's aptitude. Indeed each symbol licenses an action pair, one binary use decision per client. If the heavier decision is constant the other alone gives at most .020. Otherwise each of the two symbols serves a different heavy decision. Sacrificing a correct heavy decision costs .06 and can save at most .04, so choose correctly on every type. The lighter judgment is then uninformed. This bound is attained by rewarding the heavier client's hurdle sign and assigning the midpoint to the other discipline. Reversing population weights should change **which fact survives** in this regime. At four symbols, maximizing either weighted objective forces both facts to survive.

## 2. Why paying on ties can be unavoidable

The second task uses directed offers. A buyer can pay the fee to replace the second alternative by the first, or keep the second for free. On the route assignment (probability $`g`$), compare two independent draws. On exhibition, compare two distinct scores drawn in order from the four tied scores 1–4 in league 0 or 3–6 in league 1. Each outcome wins with probability .5. The official is given the two symbols and a signed fee uniform on [−.25,.25], with no assignment indicator. Assume no direct bonus. If $`r,e`$ are probabilities of a particular ordered signal pair on the two assignments and $`d`$ is its conditional route advantage, the best bid is

$$
q=\frac{grd}{gr+(1-g)e}.
$$

Unused pairs have bid zero. The expected cost of using bid $`u`$ when the conditional mean advantage is $`v`$ equals $`(u-v)^2`$ relative to bidding $`v`$, by integrating distance from the indifference price on the interval between the bids, with density two. A zero bid still accepts subsidies. A paid switch on an exhibition can be optimal because the same message also occurs when payment secures extra victories. A principal can know the exact frequency, cost and futility of those switches.

**Proposition.** Scale any real grades to lie in [0,4] and report the integer part of the average, clipping 4 to 3. Suppose both leagues can always tell whether to use a route over standby, for all four types and **every** start rate. With $`g=.5`$ and equally frequent leagues, the calibrated judge pays .03 for a switch on at least **7 of 24** directed exhibitions. For integer grades it pays .05 on exactly seven. Requiring only almost sure success lowers the .03 bound to **4 of 24**, attained even by integer grades.

**Proof with finite check.** Four different pairs of decisions require four different symbols. Therefore each type must use its own fixed symbol. At either extreme of the start lottery the mean is affine in the two aptitude bits. Its increasing order on the square is a signed permutation of the axes, obtained by flipping either bit and placing the more influential bit first. The permutation is common to both extremes. For almost sure success apply this argument on the open interval and take weak inequalities at the endpoints.

In the common order write one block of four grades as $`a,b,c,d`$ and put $`\alpha=b-a,\ \beta=d-c`$. These letters are local to this proof. The four means obey

$$
\begin{aligned}
(a+c)/2+.05(\alpha+\beta)&<1,\\
(a+d)/2+.05(\alpha-\beta)&<2,\\
(b+c)/2-.05(\alpha-\beta)&\ge 2,\\
(b+d)/2-.05(\alpha+\beta)&\ge 3.
\end{aligned}
$$

Here $`\alpha\ge\beta\ge0`$. Subtracting gives $`\alpha+\beta>5`$, so $`a+c<1.5,\ b+d>6.5`$. If $`b<3`$, then $`c>1,\ a<.5,\ d>3.5`$. If $`a\ge1`$, then $`d<3,\ c<.5,\ b>3.5`$. Otherwise $`a<1,\ b\ge3`$. Hence the **deterministic score symbols** in that block can only be among 0213, 1302, 0302, 0303, 0312, 0313. With weak inequalities one must also allow 1303. These are outer sets, sufficient for lower bounds.

Undo the common signed permutation for each pair of blocks. For each league count how often each symbol appears among the four tied scores. If $`k`$ of the four would signal high aptitude on a route, then $`k(4-k)`$ directed changes switch a low signal to a high one. These are precisely the positive bids for $`0<g<1`$. The enumeration in [theorem.py](theorem.py) and [check.py](check.py) gives the following.

| Allowed cases | Pairs of blocks with orientation | Total positive offers out of 24 | Largest multiplicity of any one symbol per league |
|---|---:|---:|---:|
| Every start rate, real grades, outer set | 288 | 7 or 8 | 2 |
| Almost every rate, real grades, outer set | 392 | 4, 7 or 8 | 2 |
| Every rate, integer grades, exact | 8 | 7 | 2 |

For the last row, checking the $`5^4`$ blocks gives just one for each order. The endpoints must repeat it. On a conflicting pair $`r=1/16,\ d=\pm .2`$ and $`e`$ is the product of the two multiplicities divided by 12. Hence $`e\le1/3`$ and at half usage the absolute bid is at least $`3/95>.03`$. In the integer row the sharp minimum is $`3/55>.05`$. Table A below realizes four in the middle row. $`\square`$

[Exact prices](tables/classes.csv) also value a right to override the official. Erasure sets the bid to zero everywhere an exhibition is possible. Keeping it saves $`(gr+(1-g)e)q^2`$ on each such pair. Disclosure saves $`gr(d-q)^2+(1-g)e q^2`$ relative to keeping it. For integer rules in the last row at half usage, retaining the judge saves between $`3/2200`$ and $`27/15400`$ per league over erasure. Disclosure then saves $`53/15400`$ averaged across leagues. With real grades in the first row disclosure still saves at least $`1/475`$ on average. Both exceed the price .002.

A [separate exact enumeration](tables/precision.csv) changes uniformly spaced **bins**, retaining integer grades. Every class traverses the integer interval between its endpoint symbols. Check that the four intervals are disjoint. To avoid all conflicts for one league, the exhibition symbols which also occur on routes must belong to at most one aptitude level for that league. Otherwise a pair would simultaneously demand a bid of zero and one of magnitude .2. Four and five bins cannot do both jobs perfectly for every start rate. Six suffice, for example 02040204. If context is available to the sender, a fifth reserved symbol suffices. With arbitrary functions of a whole exact record even four suffice here. Give every pure exhibition the same symbol, and grade all nondegenerate qualifying distributions as usual. The restriction to one scalar average matters.

## 3. A shared school, or two private ones?

**Theorem for the balanced game.** Let league 0 have weight $`w`$. Relative to a judge who knows the actual types and the kind of assignment, the minimum expected loss with a shared untagged school is

$$
D(g,w)=.08\,\frac{g(1-g)}{16-13g}\min(w,1-w).
$$

The proof here covers arbitrary real four-bin grades required to solve the route task almost surely. The [subsequent bound and stability theorem](real.md) removes that restriction. It also holds over **all 390,625 integer tables**, even allowing errors on routes. At equal weights and half use the only integer minimizers are A = 03411340 and B = 04311430. Each league separately can have zero loss. This prices the extra cost of sharing the same school before charging for maintaining two.

**Proof for almost sure route success.** For each conflicting signal pair with positive or negative $`d`$ the cost of sharing a bid is

$$
.04\,\frac{(g/16)(1-g)e}{g/16+(1-g)e}.
$$

Use $`e\le1/3`$ in the denominator. From §2 at least eight of the 24 exhibition offers cross aptitude levels counting both directions. Hence the weighted sum of $`e`$ on the conflicting pairs is at least $`(8/12)\min(w,1-w)`$. This gives $`D`$. Under A the means for types 00 and 11 are $`2+.4h`$ and $`2-.4h`$, while 01 and 10 have means .8 and 3.2. For all positive $`h`$, signals 1 and 3 both indicate high aptitude in league 0. They disagree in league 1. These are precisely the exhibition signals in both leagues, two scores apiece. Only league 1 suffers, and both conflicting pairs have $`e=1/3`$. B reverses the two roles and moves the collision to $`h=1`$. Assign the harm to the smaller league. At $`g=0,1`$ there is only one assignment and the optimum is zero. $`\square`$

**Finite certificate allowing errors.** It suffices to check equal weights. A fixed school's loss is affine in $`w`$, nonnegative at 0 and 1, and the claimed lower bound is linear on each side of .5. Let $`C`$ be the equal-weight loss conditional on a route pair when context is known but only symbols are available. For each signal and role let $`p_0,p_1`$ be the probabilities of that signal jointly with the respective aptitude levels for one route. Two independent routes contribute twice the unobserved conditional variance of $`X_j`$. Averaging over roles,

$$
C=.04\sum \frac{p_0p_1}{p_0+p_1}\ge .02\sum\min(p_0,p_1),
$$

omitting empty cells. Compute class-conditional masses as interval lengths in each bin divided by the span of the affine mean, using the actual floor for constant means. Write their common denominator as $`N`$ and the sum of minority **numerators** over roles and signals as $`M`$. Equal class probabilities give $`C\ge M/(200N)`$. Drop any table with $`2M>N`$, because $`D(g,.5)/g\le1/400`$. This leaves 216 tables, including 56 with $`C=0`$.

Set $`z=g/(1-g)`$ for interior usage. With conditional differences $`d`$ now computed from the posterior mean in each symbol, divide the actual loss by $`g`$ and multiply by $`1+3z/16`$. The result is

$$
(1+3z/16)\left(C+\tfrac12\sum_{j,i,k}
  d^2\frac{r e}{zr+e}\right)
\ \ge\ C+\tfrac12\sum_{j,i,k} d^2\min(r,3e/16).
$$

Each transformed fraction is bounded by the smaller of its limits at zero and infinity. By [rational enumeration](check.py), the right side is at least 1/400 in **each** remaining case. Undoing the factor proves the claim. The [certificate table](tables/exact.csv) gives these bounds and the two individual losses at half use. Only A and B attain the joint minimum $`1/950`$ there. $`\square`$

Thus even a very good signal can conceal a cost of pooling two purposes. Holding the route assignment fixed, **the small client bears all the harm** under the best shared A or B when weights differ and are both positive. When each pays separately both can avoid it. At equal weights the shared loss never exceeds $`.04/(4+\sqrt3)^2<.001218`$, maximizing over $`g`$. So with unlimited practice under continuous starts and free redesign the school will decline a .002 tag at every mixture. Requiring every start rate instead changes that answer at equal weights and half use. The [numerical sweep](tables/adaptive.csv) motivated the proof. It covers only selected usage shares and used floating point. The certificate does not rely on its tolerance. Real grades allowed to make errors have not been exhaustively optimized.

## 4. Predicting the change with practice length

Why might a finite school pay for disclosure after all? For A, type 00 can cross from symbol 2 into 1. Write its conditional error probability given type, averaged over start probability, as $`a`$. Write $`b`$ for the reverse error of type 11. At $`h=0`$, the two individual grade variances are 3.7 and 1.3. Under uniform starts with $`m`$ independent qualifiers,

$$
a\sim\frac{\sqrt{3.7}}{.4\sqrt{2\pi m}},\qquad
b\sim\frac{\sqrt{1.3}}{.4\sqrt{2\pi m}}.
$$

Indeed substitute $`h=u/\sqrt m`$ into each error integral. At fixed $`u`$ the triangular array central limit theorem applies to the bounded independent grades with variance tending to $`\sigma^2>0`$. The crossing probability tends to the Gaussian tail $`\Phi(-.4u/\sigma)`$. A bounded-variable exponential inequality gives an integrable envelope $`\exp(-.02u^2)`$ since grades lie in [0,4]. Its role is to justify integrating the limit. The Gaussian tail integral over positive $`u`$ equals $`\sigma/(.4\sqrt{2\pi})`$. Other symbol errors cross a fixed positive margin and decrease exponentially. Giving $`h=0`$ an atom of mass .25 instead leaves a limiting contribution of .125 to each crossing probability. Even infinite *sequences of finite sample decisions* can behave differently from taking the floor of an exact endpoint expectation.

At half use and equal weights, ignoring exponentially small errors and calibration noise, signals 1 and 2 have respective masses $`(1\pm(a-b))/4`$. Their posterior mean gains are $`.1(1-a-b)/(1+a-b)`$ and $`-.1(1-a-b)/(1-a+b)`$ in either role. The other signals remain pure. The unexplained conditional variance in the two mixed classes gives the first term below. Exhibitions only confuse the two directed pairs between 1 and 3. Their route probabilities are $`r=(1+a-b)/16`$, their exhibition probabilities 1/3, and their squared advantages average $`u^2+.01`$ over roles, where $`u=.1(1-a-b)/(1+a-b)`$. Substitution into the disclosure cost gives the second term,

$$
L_A \simeq
.005\left(1-\frac{(1-a-b)^2}{1-(a-b)^2}\right)
+\frac{r}{1+3r}(u^2+.01).
$$

This yields the [prospective predictions](limit_plan.md). Only the leading error terms are asymptotic equivalents. Keeping their nonlinear combinations is an approximation, with no promised finite-sample error bound.

## 5. A direct interest that survives every change of usage unseen

**Identification corollary.** Observe thresholds for all available signal pairs while varying the assignment mixture. Keep the school, information, pair distributions and utility fixed, with signed fees and all differences within [−.25,.25]. Allow a direct interest $`f`$ in exhibition scores. On a pair with positive $`r,e`$, let $`v`$ be the conditional mean of the direct difference. The best threshold now obeys

$$
(gr+(1-g)e)q_g=grd+(1-g)ev.
$$

Knowing $`r,e`$ and bids at two different interior shares determines $`d`$ and $`v`$ by solving two linear equations. This can identify a direct concern expressed in the reports. It need not recover every such concern in the underlying alternatives.

Under the uniform exhibition law, for distinct symbols $`v`$ is the difference of the average interests within each symbol. For identical symbols it is zero by exchangeability. Thus direct values centered within every symbol are invisible. Each of the eight integer schools perfect at every start rate in §2 awards the four tied scores the marks 0, 1, 3 and 4 in some order. The last two marks give the same symbol. **Each league has one hidden contrast** in addition to the ordinary arbitrary additive constant. Under R in league 0, consider $`f=(.1,0,-.1,0)`$ on scores 1–4 instead of indifference. This concern is substantial, but every signal pair has the same bid as before at **every** usage share. The expected values of keeping, suppressing and buying an assignment indicator alone agree as well. This comparison concerns choices observable through these powers. It assumes the principal knows the stakes and the observer does not see private utilities.

**A separating offer.** After giving the indicator, offer a display of raw scores in exhibitions only. Under pure victory this further upgrade is worthless. Under the hidden concern it is worth

$$
(1-g)\,\mathbb E[(f(S)-f(S'))^2]
=(1-g)\frac{4(.1)^2}{3}
=\frac{1-g}{75}
$$

per offer by averaging the 12 directed comparisons. At half use test a price of .003. Acceptance identifies the distinction in this two-model comparison. Observing which switch is bought can also identify the sign. [Arithmetic check](check.py) covers all eight robust integer schools by assigning opposite values to the outcomes with marks 3 and 4. This is a derived intervention. The simulated positive control in [the second plan](powers_plan.md) instead pays for the two lower scores and bundles assignment and bonus category in its disclosure option.

**Review.** The [signed self-reviews](README.md#review-and-frontier) cover this analysis. Permitting start rates of zero probability to fail changed the answer about paying for disclosure. The revised proof tracks both demands and no longer relies on guessing that good route discrimination must also optimize mixed use.
