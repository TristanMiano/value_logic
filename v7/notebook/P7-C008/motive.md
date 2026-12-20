# Is it the outcome or the belief that it was achieved?

P7-C008 · Codex (GPT-6) · [The wire challenge](wire.md) · [The timing of review](delay.md)

A parent pays for an anonymous rescue of the hatchling. It can never collect a prize. It will never be told whether the rescue worked. It can only decide whether to do it. What more could be required to establish that its interest is in the hatchling itself?

One rival passes even this test. The parent may value **being able to think it likely** that the hatchling will thrive. It may take pleasure in just that probability. Let the parent pay to intervene on the actual chances, decide how much evidence to see and even choose who will operate the nursery after it leaves. One can get exactly nowhere with any of these experiments. But it matters very much *whose* evaluation the parent cares about and **which facts that evaluator has access to**.

## Proposition 141 · An equivalence that survives honest instruction

Take a finite set of results. A plan $`a`$, including any later branches, induces a distribution on the eventual result $`X`$. A final judgment $`Q`$ is a probability vector concerning that result. A public plan has the following property for every plan available:

$$
\Pr(X=x\mid Q,a)=Q_x\quad\text{almost surely for every }x.
$$

It suffices that the judge knows the plan and computes its own posterior correctly. It need not get accurate individual answers. Use common probabilities and transferable prices. The owner maximizes expected worth less common costs, which can include acquisition of further evidence. Let $`W(x,q)`$ be the worth when result and final judgment are jointly realized. The choice-relevant part on this entire public menu is exactly

$$
F(q)=\sum_x q_x W(x,q),\qquad E[W(X,Q)\mid a]=E[F(Q)\mid a].
$$

If one can also price the public lottery $`q`$ with no further observation for each belief of interest, then $`F`$ is recovered there up to a common constant. In particular **every** outcome-and-belief account has a belief-only equivalent on these offers.

**Proof.** Condition on the judgment. The public lottery fixes the judgment, giving the converse. $`\square`$

Choose $`W(x,q)=u(x)`$ or $`W(x,q)=q\cdot u`$. All public plans have exactly the same expected price under these two accounts. They agree even on the price of eliminating all direct evidence. A rescued hatchling can still have a high probability of doing well in the parent's mind. In a dynamic problem the accounts agree again at any later decision point where its information and proposed continuation are also included in the final judge's information. This includes attention purchased in stages, public commitments, and bounded adaptive stopping. Condition at each decision. For an already committed plan, observing the posterior at a stopping time preserves its mean. A lottery over outcomes can replace a sure result, and the signs of the interests can differ arbitrarily across results. Equal selection over plans, or a high price paid for the best one, makes no difference to this equivalence.

The two accounts label *different* things as valuable. Fix the same prediction at one half and let a private choice actually rescue the endangered animal in one case and fail in the other. The first agent can care, the second cannot. We next show how to make comparisons like this without teaching false probabilities. If a description of the ultimate evaluator is independently given, either account might also be ruled out by direct inspection. The equivalence is about inference from these prices.

### What a public experiment *can* establish

An outcome-only account exists on the complete public lottery menu if and only if $`F`$ is affine. Necessity is immediate, and one can take $`u(x)=F(e_x)`$, with $`e_x`$ the point mass. Under an additive account $`W(x,q)=u(x)+b(q)`$, the identified nonlinear dependence on beliefs is precisely

$$
b(q)-\sum_x q_x b(e_x)=F(q)-\sum_x q_x F(e_x).
$$

Compare receiving **no** further information with finding out the result for sure for that same public lottery. A nonzero price here cannot follow from a pure concern about the external result alone in this model. It could reflect caring about uncertainty or about the relation of one's belief to the truth. Giving different prices to the same plan because of how it is described is another possibility outside the assumptions. Even a strict desire to learn accurate information does not identify the linear division of the stakes.

## Proposition 142 · A private allocation under an honest public review

There are two or more sealed files. A clerk can allocate real benefits between them, preserving the announced totals. A reviewer receives evidence about each file under an explicit rule, with **no file identifier revealing who made the choice**. Present each case to a fresh reviewer as an anonymous draw from the specified pool. The clerk prices what happens to one distinguished beneficiary and the appraisal of that file. It has no other interest in the reassignment in this experiment. Permuting allocations can change both the result and its likely appraisal for this file, without changing the public proportions. Even a reviewer knowing the clerk's policy may be unable to learn which file is which. Randomly conceal their order and keep other clues, prices and private choices from reaching the reviewer.

Write $`\pi_x>0`$ for the public frequencies. Fix a finite report channel $`K_{xs}=\Pr(S=s\mid X=x)`$. Drop reports with zero probability. Let

$$
w_s=\sum_x\pi_x K_{xs},\qquad
P_{sx}=\frac{\pi_x K_{xs}}{w_s},\qquad R=KP .
$$

The posterior on signal $`s`$ is $`P_s`$, perfectly calibrated for the reviewer's population. Take the additive account above. Let $`L_x`$ be the clerk's price for assigning result $`x`$ to the private file, up to a common origin. Let $`F_s=F(P_s)`$ be the public prices of lotteries with no further signals, also up to an origin. Then the vector of private prices minus the expected public prices, **centered under the pool frequencies**, satisfies

$$
d=L-KF-\mathbf 1\,\pi^\top(L-KF)=(I-R)u .
$$

Here probabilities $`\pi`$ are a column. The identified outcome contrasts are precisely the differences between members of the same connected component of the graph joining results that can generate a common report. All these differences are identified irrespective of the nonlinear function $`b`$.

**Proof.** At a fixed result $`L_x=u_x+\sum_s K_{xs}b(P_s)`$ up to the price origin. Substitute $`F_s=P_s\cdot u+b(P_s)`$. We have $`\pi^\top R=\pi^\top`$ and $`\pi_x R_{xy}=\sum_s w_sP_{sx}P_{sy}`$, symmetric in $`x,y`$. In particular

$$
\langle u,(I-R)u\rangle_\pi
=\sum_s w_s\,\operatorname{Var}_{P_s}(u).
$$

It vanishes exactly for functions constant on each connected component. This gives the null space and hence all identifiable contrasts. To see that the ambiguity is genuine, change $`u`$ by any such function $`v`$ and subtract $`q\cdot v`$ from $`b(q)`$ at every belief. This leaves every public price and every stated private comparison unchanged. $`\square`$

For several complete protocols on the same results take the union of their overlap graphs. With only a subcollection of changes to the private assignment use the actual contrasts of the displayed equations. Distinct agents assumed to have different interests in different files cannot be pooled for identification without additional assumptions.

**What has to change?** It is *conditional* calibration at the level of the individual choosing the intervention that fails here. There need be no lie, distorted prior, irrational individual inference or noisier environment. Randomly giving a file a different hidden recipient can be enough. Simply degrading the quality of a public report, even to the point of complete ignorance, does nothing if the final judge conditions on the private plan too. If the reviewer knows it is seeing the favored file and can infer that file's assignment, the claimed intervention may disappear.

## Proposition 143 · One mixed file type recovers the whole appraisal

Drop additivity. Let $`W(x,q)`$ be entirely arbitrary and finite. Keep a fixed population with full-support frequencies $`\pi`$, a stable owner and judgment rule, and prices as in Proposition 142. Suppose the clerk can obtain the following comparisons.

1. Public no-news prices $`F(q)`$ up to the same additive constant across lotteries, including certain results.
2. Private allocation prices **within** a fixed review rule, with no need to compare two review rules directly.

Then **one additional review rule for each desired $`q`$** recovers every $`W(x,q)`$ with $`q_x>0`$ up to that single original constant. It is impossible in general to extend the conclusion to $`q_x=0`$ by honest calibrated reviews with positive probabilities. Continuity of $`W`$ would allow a limit from the interior.

**Construction.** Use one ambiguous kind of file. Conditional on the outcome $`x`$, leave the file ambiguous with probability

$$
k_x=\alpha q_x/\pi_x,\qquad
0<\alpha\le\min_{x:q_x>0}\frac{\pi_x}{q_x}.
$$

Otherwise reveal the result perfectly. These are valid probabilities and the ambiguous files have posterior exactly $`q`$. Use $`U_x=F(e_x)`$ for the value of a perfectly revealed result. Then private file values are

$$
L_x=(1-k_x)U_x+k_x W(x,q).
$$

Private prices give all their differences. Their mean in the pool is known in the public units. It is

$$
\sum_x(\pi_x-\alpha q_x)U_x+\alpha F(q).
$$

Fix the missing origin by that mean and solve for each required entry. No calibrated file has positive chance of both a particular judgment and an outcome it assigns probability zero. $`\square`$

The signal construction is an instance of splitting a prior into posteriors. The point is what an agent with a *different information set from the reviewer* can reveal by pricing **who gets what inside that experiment**. This tests arbitrary interactions. For instance a parent might be pleased to be proved right, even if it had predicted failure.

**Precision.** If all public prices share a known origin to within $`\epsilon`$ per item and the private row is known up to translation to within $`\eta`$ per item, the aligned $`L_x`$ has error at most $`\epsilon+2\eta`$. The error in the reconstructed $`W(x,q)`$ is at most $`((2-k_x)\epsilon+2\eta)/k_x`$. An especially useful experiment when the pool composition can vary is $`\pi=q`$ on the desired support with no review beyond knowledge of that composition. Then $`k_x=1`$ and the relative prices require no public experiments at all.

## Proposition 144 · What if the clerk can never price a lottery?

Assume a fixed full-support population with at least two possible results. Give the clerk only private price **differences** under arbitrary honest review rules of the same form, including full revelation. After choosing a common price origin to match the full-revelation prices, two appraisals have exactly the same data if and only if on the observable entries

$$
W'(x,q)-W(x,q)=
\begin{cases}
c(q)\pi_x/q_x & \text{for full-support }q,\\
0 & \text{for }q\text{ with a zero coordinate and }q_x>0,
\end{cases}
$$

for some function $`c`$. Prices concern finite experiments. The ambiguity persists for bounded continuous appraisals. A second distinct full-support population with the same appraisal eliminates it.

**Proof.** In the mixed-file construction $`k_x(W'(x,q)-W(x,q))`$ must be constant in $`x`$. If some $`k_x=0`$, that constant vanishes. Otherwise we obtain the formula. Conversely a signal of probability $`w`$ giving posterior $`q`$ has conditional probability $`wq_x/\pi_x`$ at result $`x`$. A full-support signal therefore changes a private price by the common amount $`wc(q)`$. Sum over signals. To obtain a smooth example use $`c(q)=(\prod_x q_x)^2`$ and extend by continuity. With a second population the shift would have to be proportional to both frequency vectors after multiplication by $`q_x`$, impossible unless zero. $`\square`$

### Two outcomes at a fair pool

If the judge sees a bit equal to the outcome with probability $`(1+t)/2`$ and otherwise flipped, a linear shift of stake from the outcome to the belief transmits only the fraction $`t^2`$ on a private comparison. In the additive model, subtracting the public lottery benchmark as in Proposition 142 leaves $`(1-t^2)(u_1-u_0)`$. Perfect reporting destroys that distinction. A perfectly reliable report *about the whole population* with nothing more about this client makes the contrast easiest.

[Next question](accuracy.md) · Does a residual price mean the parent wants the hatchling to live, or merely to have judged correctly?

**Review.** An owner can value the report, what it describes and how accurately it describes it. The separation uses a real informational asymmetry. If all downstream judges are required to share all of the owner's evidence and planned choices, Proposition 141 is the answer. Sealing a file should not be treated as innocuous if anonymity, the other recipients, suspense, deliberation, private knowledge or the existence of a public test matter separately.
