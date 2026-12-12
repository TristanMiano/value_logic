# Value Logic · Phase 5 · What does good judgment force agents to learn?

**Standing instructions for Codex in TristanMiano/value_logic**  
One open-ended research program, repeated timed recurrences, one integrated paper.

## The claim to investigate

> Across a broad class of environments, agents pursuing sufficiently diverse practical objectives are compelled, as their competence increases, to recover a common factual structure. The extent of that recovery, the cost of obtaining it, and the remaining freedom of their objectives can all be quantitatively characterized.

Treat this as the central conjecture. Seek the strongest faithful account the evidence supports. A useful result may establish the conjecture on a broad class, discover a sharper formulation, or explain exactly where and why the pressure toward common facts changes. Preserve the original wording throughout the phase so that every change of scope remains visible.

**Why might agents who disagree about what is worth doing have to learn the same things about the world? How far does that pressure reach into their ends?** Keep the recursive step explicit. What happens when the quality of a judgment, a judge, a test, a representation, or a rule for improving any of them becomes an object of practical judgment itself?

## Set up once, then resume from evidence

Follow `AGENTS.md`. Start with `v4/CHARTER.md`, especially Drift, the founding essays and the original conversations. Use `v4/AIM_BALANCE.md`, `v4/EXPLORATION_MODE.md`, `v4/RECURRENCE.md` and the relevant Phase 4 results. Inspect the current checkout for existing Phase 5 work and unfinished cycles. Preserve the earlier phases and their decision history.

On first setup, establish a single active research task in `TODO_v5.md` and a short reusable continuation prompt in `v5/CONTINUE.md`. Point future sessions to these from the repository instructions. Carry forward the existing rules for observed timing, attribution, evidence, path checks, self-review and author decisions. Store this brief alongside the Phase 5 plan so later sessions can read it without the original chat. Reuse existing structures where possible. Setup alone earns no research credit. If research was requested, move straight into it after setup.

Maintain one current account of the strongest cumulative claim, its evidence, its most serious rival explanation and the open questions. Give each recurrence a stable ID, a short record, and links to substantive work. The mathematical appendix below is a starting resource. Its proposals require checking. Finishing it confers no special status on the phase.

## How to spend a recurrence

A recurrence is one round of engaged research. Use the duration Tristan specifies for that round, including one or two hours. The standing default is four hours. Treat the duration as an engaged-research minimum under the existing procedure unless Tristan specifies a hard limit. Count only observed active research. Resume an interrupted round with its verified time balance. A context refresh continues the same round.

**At the start, ask what a reader would learn from the paper today and which discovery would most change that answer.** Read the last handoff. Reconsider its recommendation in light of the whole phase. Choose a direction for its expected scientific value, even when that means leaving the previous example behind. Explain in a sentence which founding thesis it advances.

**Generate ideas throughout the round.** Develop competing explanations, new questions and different ways to pose the problem. Include possibilities that did not appear in this brief or an earlier plan. Move between the broad intuition, a mechanism that could explain it, and an instance that can discriminate between mechanisms. Follow a surprising discovery as far as it repays investigation. Spend real research time developing promising new ideas, including ones that were invented during the current round.

**Let each result change the next investigation.**

- When an idea succeeds, ask which assumption did the work, how large the effect is, and what else the mechanism predicts. Pursue a consequence that could surprise someone who already knows the result.
- When a candidate fails, identify the level at which it failed. Develop both a nearby repair and a more general explanation that accommodates the failure. Try the most informative successor while time remains.
- When prior work subsumes a result, isolate what that literature leaves unanswered. Use its strongest tools and comparisons to attack the remaining problem.
- When several rounds are producing smaller variations on one calculation, change the mechanism, evidence, representation, application or level of abstraction. Follow the charter’s realignment rule. Keep earlier results available for later synthesis.

Alternate creative exploration with rigorous development whenever the evidence warrants it. An important proof can occupy an entire round. An unexpected phenomenon can justify abandoning the day's original agenda. There are no quotas of hypotheses, mandatory time shares, or required tours through every topic. Extra time should buy a better explanation, a stronger result, a new prediction, a more informative obstruction, or a genuinely different line of inquiry. Explain what changed relative to the last recurrence.

## Where to look for discoveries

Use these as examples of questions that can generate others. Replace them freely as the science develops. A promising opening is to ask why even a perfect judge of past work could misprice information once someone else assigns the tasks. Use the appendix as one test and seek another explanation outside the worker model. Let the discoveries decide where to go next.

**What exactly is forced?** Suppose a judge must preserve a description of earlier work before learning the next customer’s objective. How much of an independently specified fact must be recoverable from *every* sufficiently successful description? Change when the customer reveals the question. Compare what an analyst can infer from the records, what one agent must retain, and what only a population knows collectively.

**When do opposed ends teach the same lesson?** Start with agents rewarded for opposite outcomes. Allow them to select their own experiments, teachers and successors. Do they acquire the same distinctions, complementary fragments, or mutually reinforcing errors? Look for conditions that predict which teaching rewards transfer to unseen purposes before training. The Phase 4 game experiments offer a starting comparison.

**Who pays for correction?** A judge’s recommendations change the work it will later be judged on. Can a useful discovery make its own discoverer redundant? Explore how ownership, payment for reuse, revisable categories and the arrival of new customers change both the incentive to investigate and the facts that survive. Compare a direct learner with access to the same evidence, actions, computation and prices.

**How much freedom survives?** Hold competence nearly fixed and change the pressure on agents to learn, cooperate, reproduce, revise their judgments or select successors. Measure how much they can still disagree about consequential choices. Withdraw the incentive and vary the available actions. Distinguish unobserved differences, temporary compliance, changed instrumental priorities, persistent preferences and selection between agents.

**What carries across worlds?** The same archive can justify sharply different prices for information once the work changes. Ask what survives changes of assignment, instruments, ontology or purposes. A productive next step might connect a sharp statistical ambiguity to a bargain that pays to remove it, then show which differences in ends survive the bargain.

A particularly valuable discovery would let a single quantity predict more than one of these outcomes. Pursue alternative explanations with equal care. A prospective prediction in a substantially different environment is one way to tell whether the explanation travels.

## End every completed recurrence with a decision

Assess **the cumulative case for the one Phase 5 paper** and identify this round’s contribution separately. First review alignment with the charter and movement on C1–C7. Then check correctness, evidence and scope. Quote the central conjecture verbatim and ask **“How well does the work so far establish this, and what would an informed skeptic still need to see?”**

For each part below, give the strongest supported answer, the relevant proof or measurement, and the most important unresolved limitation. Mark a part open when the evidence is missing. Keep the review short enough that it does not displace discovery.

| Part of the conjecture | What the review must establish |
|---|---|
| Breadth and diversity | Describe the class of environments and the actual variation in objectives. Explain why they matter independently of the desired result. Check whether diversity or the definition of competence already presupposes the factual distinction. |
| Increasing competence | Specify what improves and against which benchmark. Show the dependence on competence. Separate a necessity result for a class of successful agents from a tendency found in particular learners. |
| Common factual structure | Identify the fact, who can recover it, how it is independently checked, and which differences of representation are immaterial. Explain the contribution of judging judgments and compare the strongest simpler explanation. |
| Extent and cost | Bound or measure how much is recovered, at what accuracy, with what evidence, time, computation or forgone payoff, and at whose expense. Include absolute magnitudes and meaningful alternatives. |
| Freedom of objectives | Quantify how much consequential disagreement remains at comparable competence. State the population or reference class, plausible pressures and what could reveal an apparently hidden difference. |

Then make **three separate publication judgments**. Mark each *substantial*, *insufficient* or *uncertain*, with reasons. An unresolved judgment keeps the phase open.

1. **Novelty.** Name the closest prior results and the strongest relevant Phase 4 result. Compare assumptions, conclusions and methods directly. State what a reader could now infer that those results did not already supply. Check primary sources for live claims of priority.
2. **Interestingness.** Identify a credible prior expectation, rival mechanism or unresolved puzzle. What would a knowledgeable reader find surprising, illuminating or worth investigating further? Explain how the result changes their understanding.
3. **Significance.** Identify the academic audience and the theoretical or practical consequence. Explain how much the result changes a prediction, a decision, the scope of a theory, or the feasibility of learning something important. Test whether the consequence survives credible alternatives.

Write the strongest reason a specialist might reject the paper and answer it with evidence. A self-assessment is a provisional publication judgment. Record any independent review separately. Include the repository’s aim-balance self-review and preserve the most useful new questions and lessons in the frontier record.

### The recurrence decision

**REPEAT** if the central case is incomplete, any publication judgment is below substantial or uncertain, the evidence is inadequate, or the results have yet to form one convincing argument. A publishable side result is valuable progress. Keep the phase open. Identify the obstacle that matters most, the next promising investigation and a genuinely different alternative. State which finding would change the direction. Repeat the inquiry with what was learned, including a change of approach when the previous one has stalled.

If continued rounds are authorized, begin the next recurrence automatically under the applicable duration and total budget. If the instruction covered a single round or the total budget has been reached, leave **REPEAT** as the active task, ready for the next instruction. Never turn a pause into a phase-completion decision. An unfinished round stays **IN PROGRESS** with its remaining time.

**READY FOR SYNTHESIS** only when the cumulative evidence gives a substantial quantitative answer across the central dimensions and all three publication judgments are substantial. A deep characterization of where the conjecture holds and where it breaks can qualify. State any disagreement with the original conjecture explicitly. An interesting isolated failure cannot settle the whole question. If the founding aim itself needs to change, preserve it and put the proposed revision to Tristan.

## One phase, one paper

Develop a single argument for `paper_v5.md` and its matching PDF. Link each supporting result to what it explains about the common factual structure, its acquisition cost, or the remaining freedom of ends. Use appendices for specialized proofs, additional experiments and reproducibility details. Keep unrelated discoveries in the research record. Let the strongest discovery determine the final organization.

Reapply the same assessment to the assembled manuscript. Where the evidence fails, return to research. Where the exposition fails, revise the paper. Recommend completion to Tristan only after the manuscript earns the judgment. The final decision remains his.

---

# Mathematical appendix · What can good judgment tell a successor?

Research and proof note by Codex (GPT-6) for Tristan Miano · 11 December 2026  
Based on [Judging Judgment, revision 623ab57](https://github.com/TristanMiano/value_logic/blob/623ab57cd0869fcbf9fa40213ebc614681cdd08d/paper_v4.md). The mathematical proposals below were developed during this review. They need independent checking and a priority review.

**Role in this phase.** Use this example when it helps. The ability to price one bit of information gives a concrete test of the conjecture. A full account still needs to explain how the incentives of different judges produce the evidence, how competence changes what they must share, and how much room for different ends remains.

A customer wants to know how much weight to put on a worker’s earlier success. Repeatedly answering that question well can force the customer to distinguish tasks even when their average success rates coincide. Now a successor starts assigning the work. Which distinctions carry over, how valuable are they, and how many assignments must the successor control to find out?

The model distinguishes **detecting a real distinction**, **pricing it under changed assignments**, and **paying to resolve the uncertainty**. A concrete finding below is that even perfect knowledge of all four-job records can leave a factor of 96.64 between the prices two otherwise indistinguishable populations warrant. A prospective buyer with the correct model of its population would make opposite choices at the same fee.

## Where Phase 4 already takes us

- [The founding essay](https://github.com/TristanMiano/value_logic/blob/623ab57cd0869fcbf9fa40213ebc614681cdd08d/posts/judgement_value_fact_recovery.txt) asks why judging a performer forces discovery of which skills transfer. [R1.1](https://github.com/TristanMiano/value_logic/blob/623ab57cd0869fcbf9fa40213ebc614681cdd08d/v4/results/R1_recurrent_recovery.md) gives the clean answer under independent assignments.
- [R1.10, Theorems 19–21 and Propositions 22–22A](https://github.com/TristanMiano/value_logic/blob/623ab57cd0869fcbf9fa40213ebc614681cdd08d/v4/results/R1_selected_tasks.md) gives the stronger result under self-selection. With overlap, three past performances plus the target suffice in the worst case to make merging different response profiles predictively costly. One past performance suffices generically in the stated finite setting. A fourth-order statistic, a score bound and a fitted predictor already exist. The sharp example gains just 0.000021845 nats at three past performances.
- [R8 on pricing judgments](https://github.com/TristanMiano/value_logic/blob/623ab57cd0869fcbf9fa40213ebc614681cdd08d/v4/results/R8_buying_a_judges_license.md) shows how licensing and classifications can sustain one another, and how labels can make the original service dispensable. [M2](https://github.com/TristanMiano/value_logic/blob/623ab57cd0869fcbf9fa40213ebc614681cdd08d/v4/reviews/2026-11-28_M2.md) already prices a change in whether the *worker* is retained. Here the worker persists and the rule assigning the *task* changes.

## The novelty boundary

| Closest work | What to credit | Question for this research direction |
|---|---|---|
| [Canonne, Diakonikolas, Kane and Stewart, Claim 6.1](https://arxiv.org/pdf/1711.11560#page=42) | Independence and dependence constructions matching moments through degree three in a testing lower bound | What does matching imply for the decision value of task names on a fresh job? |
| [Aznag et al., Theorem 13, 2026 preprint](https://arxiv.org/abs/2608.16838) | In the binary setting, a nonnegative polynomial vanishing at independence has a squared determinant factor. Four and five observations have special status in their peer prediction problem. | How much can a successor’s price vary across populations consistent with exactly the same records? |
| [Vandermeulen and Saitenmacher](https://arxiv.org/abs/2207.11164) | Identifiability bounds for full finite mixtures from grouped observations | Which decisions are identifiable for an unrestricted mixture, even if the mixture itself remains unknown? |
| [Wu and Yang](https://arxiv.org/abs/2104.07317), [Davezies, D’Haultfœuille and Laage](https://arxiv.org/abs/2105.00879) | Polynomial approximation, moment matching, and sharp identification bounds in short panels | Can one obtain an exact multiplicative ambiguity for the *same* task contrast and price an assignment intervention? |

For two tasks and binary outcomes, the statistic in R1.10 has population mean twice the expected squared determinant of the within-worker task/outcome table. The promising contribution is the link to the value of predicting the next response, how that value travels, and the experimental cost of finding it. I did not establish priority for the proposed results.

## 1. An exact example that changes a purchase

Draw workers independently. A worker has fixed hidden parameters $(q,a,b)$. On each ordinary job the worker selects task $A$ with probability $q$, otherwise $B$. Success chances are $a$ and $b$ respectively. Jobs are independent conditional on the worker. For the main results assume $\eta\le q\le1-\eta$ with $0<\eta<1/2$. Assigned work uses the same response probabilities, with no practice, effort, order or display effects.

Define the task difference

$$
D=E[(a-b)^2].
$$

This allows equally frequent opposite specializations to matter even when $E[a-b]=0$. With overlap, $D=0$ means the two tasks have identical success probabilities for almost every worker. A nonzero $D$ need not indicate two distinct psychological abilities. A difference in task difficulty is enough. The example below holds marginal success fixed.

**The successor’s job.** Assign the first task by a fair coin. Independently decide by fair coin whether to repeat that task on a fresh instance or switch to the other. Before any results, the customer decides whether to pay for the repeat/switch bit. It then sees the first outcome $Y_1$ and, if purchased, the bit. Neither task name is shown. Afterward, a uniform independent price on $[0,1]$ is offered for a ticket paying one on second success. A risk-neutral customer buys when the price is below its forecast. Compare the Bayes-optimal returns in each underlying population.

Let $m=E[(a+b)/2]$. The repeat arm exceeds the switch arm in probability of two successes by $D/2$, since $(a^2+b^2)/2-ab=(a-b)^2/2$. Both arms have the same marginal success probabilities. The two forecasts therefore differ by $D/(2m)$ after success and $-D/[2(1-m)]$ after failure. A forecast $p$ earns $p^2/2$ on average at a uniform price. Thus the gross value of seeing the bit in advance is

$$
G=\frac{D^2}{32m(1-m)}.
$$

For $m=0$ or $1$ set $G=0$. This is an oracle value of access. The price a buyer would pay under unresolved uncertainty about the population is a further decision problem.

**Two populations.** Give each row probability $1/4$. Set $b=1/2$. In each population a fraction $u$ of a row has $a=1/4$ or $3/4$ with equal chances, fixed for that worker. All remaining workers have $a=1/2$.

| Natural chance $q$ of A | Fraction $u$ in population I | Fraction $u$ in population II |
|---:|---:|---:|
| $1/20$ | $1$ | $0$ |
| $1/4$ | $0$ | $63/625$ |
| $1/2$ | $14/625$ | $0$ |
| $3/4$ | $0$ | $2/625$ |

For any ordered four-job record with $j$ tasks of type A, its probability difference is a constant depending on that record times $\sum_i (u_{I,i}-u_{II,i})q_i^j(1-q_i)^{4-j}$. The constant is zero for $j<2$ because one A outcome has the same mean in both populations. The signed sums of $q^2,q^3,q^4$ are all zero. Hence the entire observable four-job laws agree, including labels. Every prediction or decision based only on that law faces the same evidence.

| Quantity | Population I | Population II |
|---|---:|---:|
| $D$ | $639/40000$ | $13/8000$ |
| $m$ | $1/2$ | $1/2$ |
| Value of the bit per million unit-prize opportunities | 31.9001 | 0.3301 |
| Purchase at a fee of 5 per million | Buy | Decline |

The **96.64-fold ratio** is substantial. The absolute amounts are small. The example shows why “can identify” and “worth buying” should be separate claims. The particular populations separate after five jobs. The worst case over *all* populations is a different question.

## 2. Candidate theorem on the worst ambiguity at any record length

Let $R_K$ be the least $R$ such that $D(P)\le R D(Q)$ whenever populations $P,Q$ give identical distributions of all $K$ self-chosen jobs on one worker. Set $R_K=\infty$ if there is no finite bound. The comparison presumes infinitely many independent workers so that the record law is known exactly. Put $s(q)=q(1-q)$.

**Proposed result.** For $K<4$ the ratio is unbounded. For $K\ge4$ it is the solution of a one-dimensional approximation problem,

$$
R_K=\inf\left\{R:\ \exists p,\ \deg p\le K-4,\quad
1\le s(q)^2p(q)\le R \quad(\eta\le q\le 1-\eta)\right\}.
$$

In particular,

$$
R_4=R_5=\frac{1}{16\eta^2(1-\eta)^2},\qquad R_{2j}=R_{2j+1}\quad(j\ge2).
$$

If both populations have $m=1/2$, the worst ratio of values $G$ is exactly $R_K^2$ as a supremum. At $\eta=.05$, the proposed four- and five-job suprema are about 27.70 for $D$ and 767.34 for $G$. These are ratios over the full model class. They do not describe a typical population or guarantee large monetary stakes.

### Proof for independent review

**Observable moments.** Write $r=qa+(1-q)b$ and $z=qa$. The four conditional cell probabilities are $z,q-z,r-z,1-q-r+z$. The law of $K$ observations determines the expectation of every polynomial of total degree at most $K$ in $(q,r,z)$ and conversely. Each ordered record integrates a product of cell probabilities. Shorter products follow by marginalizing. Write $h=(a-b)^2$ and $F$ for the vector of monomials through that degree, including the constant.

**Duality for a ratio.** A finite $R\ge1$ works exactly when some $P_K=\lambda\cdot F$ satisfies $h\le P_K\le Rh$ pointwise. Integrating proves sufficiency. For necessity take the cone of pairs

$$
\left(\int F\,d(U-V),\ \int h\,dU-R\int h\,dV\right)
$$

for finite positive measures $U,V$ on the parameter space. If the bound holds, $(0,1)$ lies outside its closure. Otherwise a sequence approaching that point can have its first coordinate made exactly zero at vanishing cost. Choose a fixed basis from the evaluation vectors $F(x)$ for their span, express the residual with coefficients tending to zero and add the correcting point masses to the appropriate sides. The last coordinate remains positive since $h$ is bounded. The constant monomial gives equal total masses, so normalizing contradicts the bound. Separating the closed cone from $(0,1)$ and normalizing the last coefficient gives $t\le\lambda\cdot v$ on cone points $(v,t)$. Using either measure alone as a unit mass yields the two inequalities.

**The forced square.** The determinant of the task/outcome table, up to sign, is $z-qr=s(q)(a-b)$. At every interior point with $a=b$, both $P_K$ and its $z$ derivative at fixed $(q,r)$ vanish by the sandwich. Polynomial division in $z$ gives

$$
P_K=(z-qr)^2 L(q,r,z),\qquad \deg L\le K-4.
$$

Indeed the two remainders vanish on an open set of $(q,r)$ and hence identically. This is the squared determinant argument of the peer prediction literature in the present coordinates. No polynomial of degree below four satisfies the sandwich. Dividing the sandwich by $h$ away from zero and taking the limit $a,b\to1/2$ shows that $p(q)=L(q,1/2,q/2)$ is feasible. Conversely any feasible $p$ gives $P_K=(z-qr)^2p(q)$. This proves the formula.

**Consequences.** Averaging $p(q)$ and $p(1-q)$ preserves feasibility and leaves a polynomial in $s(q)$ of degree at most $\lfloor(K-4)/2\rfloor$. This gives the consecutive even/odd ties. At four and five the best such polynomial is constant, giving the stated ratio. Each pair of matched populations can be mixed equally with its own outcome-complemented version $(q,1-a,1-b)$, preserving both the match and $D$ while setting $m=1/2$. The fee claim follows. Extra records can still separate a *specific* pair at an odd length.

**A useful next proof.** Put $\alpha=\eta(1-\eta)$ and $\beta=1/4$. After symmetrizing, write $p(q)=v(s(q))$. The equivalent approximation seeks a polynomial $e(s)=1-s^2v(s)$ of degree at most $\lfloor K/2\rfloor$ small on $[\alpha,\beta]$ with $e(0)=1$ and $e'(0)=0$. If the optimal uniform error is $E_K$, rescaling gives $R_K=(1+E_K)/(1-E_K)$. Derive sharp dependence on overlap and horizon, then bound the sampling error of the polynomial estimator. Large coefficients can make a population improvement practically useless. For a first upper bound square $1-T_j(t(s))/T_j(t(0))$, where $t$ maps the interval affinely onto $[-1,1]$ and $T_j$ is a Chebyshev polynomial. This square has the required double zero for $s^2v(s)$ when $2j\le\lfloor K/2\rfloor$.

## 3. Candidate theorem on how much control buys

**Testing target.** Distinguish $D=0$ from $D\ge d$ with each error at most $1/3$, for $0<d\le1/32$. Each fresh independent worker supplies at most four jobs. Up to $k$ jobs per worker can be assigned by the investigator. The decision to assign precedes the draw of the natural choice, which is never observed on assigned jobs. Finish each worker’s episode before moving to the next. The investigator can adapt to past data, sees no worker covariates, and cannot screen workers for free. The budget below counts workers. Assume $\eta,d$ known for designing the test.

| Allowed assignments per worker | Sufficient design | Proposed minimax worker count |
|---:|---|---:|
| 0 | Observe four natural jobs | $\Theta(\eta^{-4}d^{-2})$ |
| 1 | Observe a natural job, then randomly force a repeat or leave the second choice free | $\Theta(\eta^{-2}d^{-2})$ |
| 2 | Randomize the first task, then randomly repeat or switch | $\Theta(d^{-2})$ |

Halving the minimum probability of choosing either task multiplies the leading worst-case sample scale by 16, 4 or 1. The table concerns detecting a distinction. Pricing $G$ to a specified accuracy is a different target.

### Constructions and decision meaning

Each design can attach a single bit $C\in\{-1,1\}$ to a history. The baseline sees earlier outcomes alone. The customer also sees $C$ before predicting the last outcome, with the uniform ticket price above. The bit never uses the outcome being predicted. Its gross value is half the mean squared change in forecast.

**No control.** Write $X_i=1$ for task A and zero otherwise. Use $C=(X_1-X_2)(X_3-X_4)$ when nonzero, and an independent fair sign otherwise. Conditional independence gives

$$
E[C Y_1Y_3]=W_0=E[s(q)^2(a-b)^2]\ge\eta^2(1-\eta)^2 D .
$$

Under the null, $C$ is a fair sign independent of all outcomes. To see that the same bit has decision value whenever $D>0$, put $H=\{(Y_1,Y_2,Y_3)=(1,0,1)\}$. Expanding the products gives $E[C1_H]=W_0$ and $E[C1_HY_4]=0$ by antisymmetry in positions 3 and 4. Let $h_0=P(H)=E[r^2(1-r)]$ and $p=E[r^3(1-r)]/h_0$. For positive $W_0$, both are positive. If $p_C$ is the new forecast on $H$, then $E[C1_H(p_C-p)]=-pW_0$. Cauchy–Schwarz and Hölder give

$$
E[1_H(p_C-p)^2]\ge p^2W_0^2/h_0\ge W_0^2,
\qquad h_0^3\le E[r^3(1-r)]^2 E[1-r].
$$

This adapts the R1.10 swap argument to a one-bit disclosure. It removes information conveyed by mere assignment frequencies when response profiles are identical.

**One control.** Let $C=1$ mean a forced repeat and $C=-1$ mean another natural choice. The difference between arm probabilities of two successes is

$$
W_1=E[qa^2+(1-q)b^2-r^2]=E[s(q)(a-b)^2]\ge\eta(1-\eta)D .
$$

With equally likely arms, $E[2CY_1Y_2]=W_1$. As in Section 1 the exact value of the bit is $W_1^2/[8\bar r(1-\bar r)]$, where $\bar r=E[r]$. The convention for deterministic outcomes is unchanged.

**Two controls.** Set $C=1$ for repeat and $-1$ for switch. Section 1 gives $E[4CY_1Y_2]=D$ and value $G$. Each statistic is bounded, so thresholding its sample average halfway to the guaranteed alternative mean gives the table’s upper bounds by Hoeffding’s inequality.

### Why even adaptive assignment has a lower bound

In both worlds half the workers are background workers with $q=a=b=1/2$. The others have $q=\eta$ and $b=1/2$. In the null they have $a=1/2$. In the alternative they have $a=1/2\pm\sqrt{2d}$ with equal chances, the sign fixed per worker. This gives $D=d$.

Fix the incoming history and condition on independent policy coins. For any path of a worker’s decision tree, averaging the sign cancels all odd powers of $\sqrt{2d}$ in the response likelihood. The difference vanishes unless the path contains at least two A jobs. Otherwise it is bounded in absolute value by a universal constant times $d\,\eta^{2-k}$, because at least $2-k$ of those A jobs must have been drawn naturally. Every feasible leaf has probability at least $4^{-4}/2$ in either world from the background workers. The number of leaves is uniformly bounded. Hence the per-worker KL divergence is $O(d^2\eta^{4-2k})$ by the chi-squared bound. The chain rule over workers and Pinsker’s inequality give the matching lower orders for fixed error. The background population is essential to this argument. Exposing who is in the rare-choice group changes the experiment.

This comparison prices *information in workers*. To turn it into an economic result, charge for taking control, recruiting workers and disclosing outcomes. The first practical question is whether to spend two assignments on one worker or one on each of two. Include the opportunity cost of changing the original work.

## 4. Possible extensions of this model

The general Phase 5 research questions take precedence over these examples. Use the model as a way to generate questions about the wider program. A confirmed result, a failed proof or a discovery in another domain may suggest a better model.

**Mathematical questions.** Reconstruct the ratio proof, look for an obstruction to the dual step, and check how the testing lower bound changes when an investigator can revisit selected workers. What is lost in passing from two tasks to many? In particular, a lower bound on both task frequencies now puts a different lower bound on their product.

Solve the **decision** version as well. For a given passive history law and fee, bound the best and worst value of the repeat bit. Derive the minimum expected cost of deciding whether to buy when the value is at least a specified margin away from the fee. Compare a confidence bound to the value of simply buying, declining or running a direct test. Report absolute welfare and uncertainty as well as ratios. A ratio can be largest near zero.

### Information that competence requires

Make competing judges submit a compressed description of a worker’s past *before* the successor’s task, prices and assignment policy are drawn. Vary the richness of those future jobs. Bound how accurately a decoder can recover the transfer contrasts from **every** near-optimal description, up to task renaming. Exhibit a cheap counterexample when the question arrives first. A single forecast may then suffice.

Distinguish three objects explicitly. An analyst can infer a fact from the records. A competent judge must retain enough information to act on it. An institution has a reason to pay for its discovery. Each implication needs its own argument. Compare [decision-theoretic deficiency](https://arxiv.org/abs/1402.4884) and [value equivalence](https://arxiv.org/abs/2011.03506). The strongest result would specify which relatively narrow families of downstream payoffs force the transferable structure, without explicitly rewarding reconstruction.

### When judges change who gets tested

Return to the [paid judge–task fixed point](https://github.com/TristanMiano/value_logic/blob/623ab57cd0869fcbf9fa40213ebc614681cdd08d/v4/results/R8_buying_a_judges_license.md). Allow a booked judge to steer the next assignments. Charge for overruling it. Pay the discoverer a variable fraction of the downstream benefit and let the labels survive after the original judge is retired. Characterize when an initially coarse, self-confirming system will fund its own correction. Search for the smallest return share or customer volume that reaches a stated error by a deadline. Compare free labels, expiring labels and royalties on reuse.

Use the same histories, data budget, price menu and outside options for a direct Bayesian learner, a flat learned predictor, the recursive institution and a deliberately randomized audit policy. [Wei’s selective-label decision model](https://proceedings.mlr.press/v139/wei21a.html) is a useful benchmark. If the recursive system changes no evidence, feasible action, computational cost or incentive, equivalence to a direct implementation is expected. Identify which change matters.

### A possible prospective test

Design an incentivized pilot with two types of independently scored work, such as two debugging tasks with hidden unit tests. First give workers repeated free choices. Then randomize assignments among new instances, counterbalance order, and hide prior ratings from scorers. Check for learning, fatigue, refusal and changed effort. If the response law changes, estimate its effect and report how much the original bounds miss.

Before examining follow-up performance, predict which contrasts will transfer and at what fees customers will buy the repeat information. Randomize access prices and disclosure separately. Record refusals, measure the benefit on later jobs and compare it with direct inspection. A paired simulation of the two populations above is the first engineering test. Real purchases and independent settlement address [the field obligation in M4](https://github.com/TristanMiano/value_logic/blob/623ab57cd0869fcbf9fa40213ebc614681cdd08d/v4/reviews/2026-12-02_M4.md).

**A test of freedom of ends.** Use buyers with opposed success and failure tickets at complementary prices. They should agree on the price of information while choosing opposite actions. Next change the jobs they commission, the evidence they preserve and the transmission of their preferences. Measure how much agreement on transfer facts remains, how much willingness to pay for opposing ends survives after incentives are withdrawn, and which outcomes differ from immediate compliance. If the results depend on one carefully chosen symmetrization, ask how large a perturbation the agreement tolerates and who would have reason to sustain it.

## 5. Checks and limits

- Exact rational enumeration compared all 256 ordered four-job records in Section 1. All matched. Among 1,024 five-job records, 832 differed, with total variation $441/2560000$.
- I checked the bit identities and positive-value implications in 120 generated three-type populations across the three designs using rational arithmetic, including twins and boundary probabilities. These checks test the formulas on examples.
- A finite-grid linear program at $\eta=.2$ gave $R_4\approx2.441406$ and $R_6\approx1.157860$, agreeing numerically with the corresponding polynomial bounds. At five jobs the coarse grid gave 2.33754. Adding response pairs just .001 apart raised it to 2.44042 against the proposed supremum 2.441406. Restricting worker types changes the problem. Floating-point programs with nearly identical types can be ill-conditioned. Use rational certificates for publication.
- The exact example and proposed general results are my derivations. The larger theorem and testing rates have had a self-review only. The literature comparison is targeted. It does not certify priority. No field experiment was run.

### Reproduce the central example with standard Python

~~~python
from fractions import Fraction as F
from itertools import product
from math import prod

q = [F(1, 20), F(1, 4), F(1, 2), F(3, 4)]
left = [F(1), F(0), F(14, 625), F(0)]
right = [F(0), F(63, 625), F(0), F(2, 625)]

def law(u, k):
    ans = [F(0)] * (4**k)
    for x, t in zip(q, u):
        for a, w in [(F(1, 2), 1-t), (F(1, 4), t/2), (F(3, 4), t/2)]:
            g = [x*a, x*(1-a), (1-x)/2, (1-x)/2]
            for j, record in enumerate(product(range(4), repeat=k)):
                ans[j] += w * prod(g[i] for i in record) / 4
    assert sum(ans) == 1
    return ans

assert law(left, 4) == law(right, 4)
diff = [a-b for a, b in zip(law(left, 5), law(right, 5))]
assert sum(map(abs, diff)) / 2 == F(441, 2560000)
assert sum(x != 0 for x in diff) == 832
for u in (left, right):
    D = sum(u) / 64
    print(D, float(10**6 * D**2 / 8))
print(float((sum(left) / sum(right))**2))
~~~

**Self-review.** I gave priority to a mathematically clean model because it most directly tests the founding claim about task boundaries. That choice risks mistaking a well-designed experiment for something a judge would pay to do. The pricing and assignment questions above keep that gap visible. The example also guards against the reverse mistake of dismissing useful factual recovery because the full value of a change of policy remains uncertain.
