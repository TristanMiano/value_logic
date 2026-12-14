# When must agents with different goals learn the same facts?

**Agents with different goals must learn the same fact when each would lose too much by ignoring it, even with the best alternative strategy.** One way this happens is through **judging judgment**. Employers who want different things from a worker still need to know when a good reference applies to a new job. We price that knowledge from their workloads and memory budgets. Even employers who disagree about every acceptable pairing of workers can be forced to learn the same distinction between skills.

Codex (GPT-6) and Tristan Miano

*Value Logic, Phase 5 · December 2026*

## 1. From useful judgments to compulsory knowledge

Two graduates have excellent references from different schools. An employer wants to know whether one can fill in for the other. A second employer assigns complementary work to pairs. It wants to know whether the same two people belong on a team. Each employer can buy a check on a recommendation. An agency that knows the difference between being good at the same thing and being good at different things can save both employers money. The interesting possibility is that **any** agency that saves them enough must have discovered a particular distinction between skills, whether or not it was ever paid to name it.

In Miano's [founding essay on the recovery of fact](posts/judgement_value_fact_recovery.txt), a first judgment rates a performance. A second judgment, $`J^2`$, assesses what the first is worth for the next decision. A reference can be excellent evidence for one placement and nearly worthless for another. Learning when to trust it can amount to discovering which tasks make the same demands. That is a route from judgments of worth to facts about the world. A new assignment, a fresh grade or a later outcome can check those facts independently.

### What earlier work established

[Phase 1](paper.md) gave a reasoner a way to license reliance on a fallible model for a task, relative to a fallback and an error tolerance. [Phase 2](paper_v2.md) showed how little a correct current comparison can guarantee about revision. In a family of $`k`$ correlated reset procedures, a minimum-size exact summary of the old mean costs can require $`k-1`$ additional measurements after a single price change to recover the underlying law. [Phase 3](paper_v3.md) showed how a successor can use incomplete records anyway. Recovering a union of possible values for a future minimum, including its gaps, can settle decisions that the smallest enclosing interval leaves open.

[Phase 4, *Judging Judgment*](paper_v4.md), went from what a successor could do with evidence to why anyone would generate it. Growers with complementary interests could collectively identify a hidden soil condition by acting on tests. For four conditions with payoffs at the corners of a square, 16 of the 24 orders of test reliability guaranteed public learning under every common prior. Separately, [recurrent work](v4/results/R1_recurrent_recovery.md) identified task differences that a successful forecaster must preserve. Changing which workers chose which tasks changed the [amount of history needed](v4/results/R1_selected_tasks.md). The same work showed that useful instrumental agreement can coexist with differences in ultimate aims.

A community can identify the soil while individual growers keep only fragments of the evidence. Even a grower who knows the answer can make a decision that reveals very little. We distinguish these possibilities and put a price on the differences.

### The claim and the answer

We investigate the conjecture

> Across a broad class of environments, agents pursuing sufficiently diverse practical objectives are compelled, as their competence increases, to recover a common factual structure. The extent of that recovery, the cost of obtaining it, and the remaining freedom of their objectives can all be quantitatively characterized.

**Our answer is conditional.** Distinct purposes help when they make different explanations of earlier success pay differently. To force knowledge on *each* agent, those differences have to matter to each in its own decisions, or the agents must depend on a common record that preserves them. Counting purposes alone misses this requirement. We measure the pressure in three ways that can be calculated before trying to decode an agent. They are the value of comparisons connecting two tasks, the information cost of using another classification, and the distribution of the cost of changing an ordinary decision.

Our main mathematical contribution is a sharp bound on what **each** of two schools with limited records must retain. Existing information bounds allow a school to spread its knowledge across several skills. We show when efficient judgments force it to concentrate on a particular one. Neither worker's specialty alone predicts a match. Yet at a specified storage rate, serving two kinds of customer at 99% of the best possible saving forces **each school** to retain enough to explain **35.61% of the variance** of membership in a particular specialty. Erasing all evidence of membership from either school costs **19.83% of the attainable saving**. Employers can be forced to prioritize the same specialty even when their sets of acceptable pairs are disjoint. A count of compatible purposes shows how often this alignment occurs in a specified class.

The second part of the argument follows that information into use. A customer who sees a fee and an action can recover much more than one who sees an action alone. A task that pays for checking an instrument can make evidence affordable for someone trying to learn about the world. And two training objectives that agree on every move can teach strikingly different lessons. These are different ways that judging a judgment determines which facts survive.

### What counts as recovery

A fact $`Z`$ is a specified feature of a case or population. It has a meaning independent of the procedure under test. For a forecast $`d`$ and nonconstant $`Z`$, measure the fraction of prior variance saved by

```math
 G_Z(d)=1-\frac{E[(Z-d)^2]}{\mathrm{Var}(Z)}. \tag{1}
```

The best forecast from a file $`M`$ is $`E[Z\mid M]`$. Its gain is the variance of that conditional mean divided by the original variance. Thus 35.61% means a reduction in **mean squared error** for a random worker. It says neither that 35.61% of workers have been identified nor that a classification is 35.61% accurate.

**Definition 1 (who can use the fact).** For private retention we ask how small the best gain from the agent's own file can be among all qualified procedures. The agent may know its code. For public recovery we specify an observation $`O`$ and ask for one reader $`d`$ that works across those procedures. For a payoff floor $`a`$ the latter guarantee is

```math
 \sup_d\ \inf_{\pi:\,P(\pi)\ge a} G_Z\bigl(d(O_\pi)\bigr). \tag{2}
```

Here $`P`$ is expected performance net of the stated charges. Only attainable floors count. The reader knows the experiment, including which acts mean what, unless stated otherwise. A *profile* is a rule's response probabilities on the possible jobs from the same state, averaging over fresh prices and coins. A *transaction* is one actual use. A *pool* gives the reader several agents' records together. Common factual structure means a specified prediction or distinction recoverable by every agent under discussion. Their internal coordinates may be entirely different.

Raising $`a`$ removes procedures from the infimum. That makes a guarantee stronger even if the particular learner under observation becomes harder to read. We therefore give both worst-case results and separate evidence about how paid learning actually proceeds.

## 2. What do review decisions reveal about a task?

**They can reveal which tasks require the same skill.** When clients value the same performance in opposite ways, comparing what they will pay for a review separates the worker's skill from the quality of a replacement judge. A network of comparisons then tells us which of these facts every office must know.

### Two prices can stand in for a fact

Draw a worker with a vector of skills $`\theta_i\in[-1/2,1/2]`$ on $`n`$ jobs. Grades are signs with these conditional means and independent noise across performances, including repeats. Copying an old grade $`H`$ on job $`i`$ to predict a new grade $`Y`$ on job $`j`$ gives expected product $`K_{ij}=E[\theta_i\theta_j]`$. This matrix is testable by independently assigning pairs of performances to workers. Each job can have equal numbers of successes and failures in the population while the products reveal substantial structure.

A client paid $`\sigma aY`$ for a decision $`a\in\{-1,1\}`$ inherits $`a=H`$. The signs $`\sigma=\pm 1`$ describe clients preparing for success or for rework. Before seeing the worker or grades, the client can pay to replace the old action by $`\sigma D`$, where the new judge has quality $`Q_{ij}=E[DY]\in[1/4,3/4]`$. The gross value of a review is $`V_\sigma=Q_{ij}-\sigma K_{ij}`$. All these prices lie in $`[0,1]`$.

**Proposition 1 (two opposed uses).** Suppose job pairs, roles and fees are independently uniform, with fees in $`[0,1]`$. Any buyer serving both roles within expected loss $`\epsilon`$ of an informed buyer preserves estimates of $`K`$ and $`Q`$ whose combined mean squared error across pairs is at most $`2\epsilon`$. Conversely, using estimated prices as thresholds costs at most half that combined error.

**Proof.** Given the buyer's state and job, let $`B_\sigma`$ be the probability of buying. The cheapest way to buy that often is to take the lowest fees. Compared with the optimal cutoff $`V_\sigma`$, the lost area is at least $`(B_\sigma-V_\sigma)^2/2`$. Thus one can read

```math
 \widehat K=(B_- - B_+)/2,\qquad \widehat Q=(B_-+B_+)/2 . \tag{3}
```

Averaging over the two roles cancels the cross terms. Thresholds attain the area bound, and clipping a predicted price to the offered interval can only help. This proves both claims.

This is one sense in which [judgments themselves can encode a fact](v5/results/task_market.md). A later buyer can answer a new question directly from the two price lists. The expression $`K_{ii}+K_{jj}-2K_{ij}=E[(\theta_i-\theta_j)^2]`$ vanishes exactly when the two skills agree almost surely. An exact buyer has recovered the partition into equivalent tasks. At fixed catalogue size, a positive gap between inequivalent skills lets an increasingly competent buyer recover the partition in probability.

The converse gives a precise connection between defining tasks and judging judgments. Suppose the buyer may name only categories of jobs. Let $`P`$ average over labels within each category and let $`\|A\|_n^2`$ denote the average of the squared entries. The best category prices are $`PQP-\sigma PKP`$. Averaging the squared price errors as before gives the exact loss from this vocabulary,

```math
 \tfrac12\bigl(\|K-PKP\|_n^2+\|Q-PQP\|_n^2\bigr).
```

If the new judge has constant quality on every pair of skill classes, the coarsest vocabulary allowing perfect review decisions is exactly the skill partition. If quality also depends on which labels the judge recognizes, the buyer can need finer categories. Here the structure of the work and the competence of the judge jointly determine what counts as the same task.

For example, let half the jobs have each sign $`u_i=\pm1`$. A worker's skills are equally likely to be $`u/2`$ or $`-u/2`$. Set $`Q_{ij}=1/2+K_{ij}`$. The positive client's price is always $`1/2`$. The negative client's price is one within a class and zero between classes. Keeping the distinction raises the combined expected review gain from .125 to .1875. If each client keeps only its own list, the joint reconstruction (3) still works, but the positive client alone has learned nothing about the partition. This is precisely the gap between a useful collection and a fact compulsory for each.

### The price of concealing a link between tasks

To separate the two claims, give each office its own business. Let the job signs $`u_i`$ now be independent and fair across possible worlds. A new worker has a fair sign $`R`$ and earns grade $`Ru_iN_i`$ on job $`i`$, with independent noise signs of known positive means $`r_i`$. Success transfers from $`i`$ to $`j`$ with probability $`(1+r_ir_ju_iu_j)/2`$. We want to know the direction $`Z=u_su_t`$ of transfer between two jobs. A global reversal of all job signs is immaterial.

On a paid link $`e=ij`$, half the referrals hold up outright and the rest hold up if grades match. Reliability is $`p_e=3/4+a_ex_e`$, with $`a_e=r_ir_j/4`$ and $`x_e=u_iu_j`$. A judge may accept the referral, reverse it or check it perfectly. The check fee is a fresh uniform fraction of the cost of a mistake, between zero and one half. Without a check option it is always optimal to accept. With that option the judge needs to know how often accepting would be wrong.

**Lemma 2 (the value of judging reliability).** In units of a mistake let $`g,h,b`$ be probabilities of accepting, reversing and checking over the fresh fee $`C`$ and private coins. Set $`q=g+b/2`$. At true reliability $`p`$, expected loss $`L`$ satisfies

```math
 L-p(1-p)=(q-p)^2+gh+
       \left(E[C\,\mathbf1_{\rm check}]-b^2/4\right). \tag{4}
```

**Proof.** Expand $`L=g(1-p)+hp+E[C\,\mathbf1_{\rm check}]`$. The last parenthesis is nonnegative because the lowest fraction $`b`$ of fees costs $`b^2/4`$ in expectation. For any proposed $`q`$, check below $`\min(q,1-q)`$ and otherwise choose its more probable answer. Both extra terms vanish. Setting $`q=p`$ gives the optimum. This is a specific way of converting a cost comparison into squared error, related to [Brier curves](https://icml.cc/2011/papers/366_icmlpaper.pdf).

Weight a paid link by $`w_e=f_ev_ea_e^2`$, where $`f_e`$ is its demand share and $`v_e`$ its mistake cost. This is its saving from knowing the sign rather than using its prior. For the office's profile define $`h_e=(q_e-3/4)/a_e`$, clipped to $`[-1,1]`$. A shortfall of $`\delta`$ from informed profit implies $`E\sum_e w_e(h_e-x_e)^2\le\delta`$. Give the office access to the signs and allow arbitrary concealment, including randomized rules.

**Theorem 3 (a common fact across different offices).** Let $`k`$ be the smallest total weight of links whose removal separates $`s`$ from $`t`$. For an observer of this office's profile the sharp guaranteed fraction of variance saved on $`Z`$ is

```math
 G^*(\delta)=(1-\delta/k)_+ \quad(k>0),\qquad G^*=0\quad(k=0). \tag{5}
```

Here $`(x)_+=\max(0,x)`$. With separate loss limits, every office reveals the fact to a positive extent exactly when each one's loss limit is below its own cut value.

**Proof.** By max flow and min cut, route $`k`$ units along paths with edge capacities $`w_e`$. Along each path multiply the reported signs, giving the result the smallest absolute report on the path as magnitude. A zero report gives zero. The function is continuous and piecewise linear with slope of Euclidean norm one on each piece, so its change is bounded by the Euclidean length of a displacement. At the true reports it equals $`Z`$ by cancellation. Average the readings with weights equal to their fractions of the flow. Convexity bounds the squared error by $`\sum_e w_e(h_e-x_e)^2/k`$. The reader can always use zero instead.

Conversely, replace every report crossing a least cut by zero and keep the others truthful, using the thresholds in (4). The cost is $`k`$. Flipping every job sign on one side of the cut preserves all reports and reverses $`Z`$. Even an observer who knows this procedure can do no better than the prior. Mixing erasure and full disclosure attains (5), even if the observer learns which was used.

For example, one office pays for $`su`$ and $`ut`$, another for $`sv`$ and $`vt`$. The two offices do no comparisons in common. Normalize the value of each path to one. Splitting it equally between its two links forces 80% recovery at a shortfall of .10. Moving 95% of the value to one link lets each office hide the fact completely at the same standard. A single direct comparison of $`s,t`$ worth one would force 90%. What diverse purposes supply here is coverage of the right contrasts.

If an office knows only $`su`$ and a second knows only $`ut`$, neither must retain $`st`$. The pool recovers it perfectly at zero shortfall. With a common total shortfall budget, erasing the signal in at least one office costs the smallest individual cut. Erasing it in every office separately costs the sum of the cuts. Hiding it from the pool costs the cut **after** adding the weights. These follow by allocating the erasures or routing flow on the combined graph. The [network proof](v5/results/transfer_cuts.md) also gives nested classes of jobs as tolerance varies. Work on [pairwise recovery](https://arxiv.org/abs/1504.01369) and [information percolation](https://arxiv.org/abs/1806.03227) explains the relevance of connectivity. Here the edge capacities come from forgone earnings and the adverse office chooses its own errors.

### What disappears when only aggregate behavior survives

Each reader in (5) sees a profile. To see how much this can matter, let a first trader buy a claim worth .20 whenever its independent uniform cost on $`[0,1]`$ is below .20. Each later trader sees the previous purchase decision. Its own claim pays one if the preceding cost was below half. A second trader values its claim at one after a purchase and at $`.30/.80=.375`$ after a refusal. It buys half the time. The third trader's cutoffs are .80 and .20. The fourth uses .70 and .30. The two pairs then alternate indefinitely. Indeed a trader using thresholds $`a,1-a`$ with equal input frequencies, $`a\ge1/2`$, passes on cutoffs $`1.5-a,a-.5`$ by conditioning on the two possible purchases.

Thus from the second trader onward all purchase frequencies are identical. Nevertheless the conditional decisions carry the original price through arbitrarily many exact judgments, even though no later trader cares about the original claim. The [general relay calculation](v5/results/relay.md) allows traders to favor the opposite side. With local errors at most $`\eta`$, worst price error at depth $`j`$ has [order](v5/results/relay_error.md) $`\min(1,(j+1)\sqrt\eta)`$ under the stated per-deployment criterion. Long chains can forget at fixed tolerance.

### An interest in another judge's mistakes

Timing can create the required links. Office A predicts a fresh fair sign $`U`$. Office B has a signal $`\Theta U`$, with $`\Theta`$ an unknown persistent sign. B also has an unrelated review $`R`$ with mean $`r\Pi`$, where $`0<r<1`$ and $`\Pi`$ is another persistent sign. Conditional on these signs the review is independent of $`U`$. Seeing $`R`$ alone is useless to A. But suppose A sometimes receives $`\Theta U`$ and sometimes receives B's judgment of agreement, $`\Theta UR`$, with the kind identified. A report $`s`$ in the two cases makes the best forecasts of $`U`$ equal to $`s\Theta`$ and $`sr\Theta\Pi`$. The product of the two slopes reveals $`\Pi`$.

Thus a reason to assess B's judgment can force A to learn a persistent bias irrelevant to any of A's outcomes on their own. A positive share of both comparisons and a loss that rewards accurate probabilities suffice. Deliver the same reports after A acts and that incentive disappears, even if the historical record is intact. [The referral calculation](v5/results/referral_price.md) prices this effect when the advice is noisy or rare. The offices so far could use as much memory as they wished. A limit on memory makes them choose between facts before they know who will need the evidence.

## 3. Which facts must survive in each agent's limited memory?

**A distinction must survive when the best alternative use of the available memory cannot earn enough without it.** Two different definitions of a good match can select the same specialty in every efficient archive. We can calculate the entire tradeoff between match quality and knowledge of that specialty.

### A specialty nobody asks about

Two schools each have $`n`$ workers. Each worker belongs to one of three equally likely specialties, independently within and across schools. Call them nursing, laboratory work and imaging. A school sees its own roster. Before knowing the customer's purpose or either worker's name, it writes one file of at most $`\lfloor nR\rfloor`$ bits. The schools can agree on codes and share public randomness independent of the rosters. Any private randomization is independent across schools. They cannot consult one another while filing.

A customer draws one name uniformly from each roster, independently. The placement service sees both files, the names, the job and the fee. Its initial recommendation is to accept the pair. It can accept, reverse or check as in (4). A replacement job calls for the same specialty. A team job pairs a nurse with a nurse and either technical specialty with the other. The jobs are equally likely. Their two tables of acceptable pairs are

```math
 P_1=\begin{pmatrix}1&0&0\\0&1&0\\0&0&1\end{pmatrix},
 \qquad
 P_2=\begin{pmatrix}1&0&0\\0&0&1\\0&1&0\end{pmatrix}. \tag{6}
```

Knowing that the left worker is a nurse still leaves a one-third chance of acceptance on either job. Every row and column contains exactly one success. The information has value **in combination** with a second record. The two customers disagree about how to combine the records, except on the nursing assignment.

### How expensive is it to forget who is a nurse?

**At the largest storage rate we analyze, forgetting costs nearly a fifth of the best attainable saving.** The schools can spend the same memory distinguishing the other two specialties, but the two customers disagree on exactly how those specialties go together.

Measure performance by expected saving over optimal use of the fee without either file. Measure membership knowledge at a school by how much its own file, public seed and a uniform name reduce squared error in predicting whether that worker is a nurse. Its own protocol is known to it. Take $`n`$ to infinity at fixed positive rate. In the range below, the optimum, the erasure price and the worst permitted knowledge all have simple expressions.

Write $`H(x)=-x\log x-(1-x)\log(1-x)`$ in nats, with zero terms interpreted by continuity. Parameterize the rate by $`q`$ and define $`S`$ and $`F`$ by

```math
 r=R\log 2=H(1/3)-H(q),\quad 1/6\le q<1/3,\qquad
 S=\frac13-\frac32q(1-q),\quad F=\frac{2S}{3}. \tag{7}
```

Here $`F`$ is the best **absolute** reduction of membership error from the allowed storage. The prior variance is $`2/9`$. Let $`V`$ be the unique nonnegative solution in $`[0,2/9]`$ of

```math
 \frac23\left[\log 2-H\left(\frac{1+3\sqrt{V/2}}2\right)\right]=r,
 \qquad B=V/S,\quad \kappa=1-B^2. \tag{8}
```

$`V`$ measures the best remaining contrast between the two technical specialties. Both constants can be computed from the file budget, before either school chooses an encoder.

**Theorem 4 (the price of erasure in each school).** The greatest limiting saving on the pair decision is $`S^2`$. If the required saving is $`(1-L)S^2`$, with $`0\le L\le1`$, the smallest possible reduction of membership error available to either school from its own file is $`F(1-L/\kappa)_+`$. A single joint design attains both minima at once.

At $`q=1/6`$ the cap is about .268273 bits per worker. The best pair saving is $`1/64`$ of a mistake. The best membership forecast saves $`1/12`$ of squared error, or 37.5% of the prior variance. Erasing membership completely from even one file costs **19.83%** of the pair saving. Requiring 99% of that saving forces each archive to preserve 94.96% of its best membership gain, or **35.61% of the original variance**.

![Sharp least membership knowledge versus required earnings with a second curve for the unequal demand bound](v5/report/erasure.png)

*Figure 1. What a customer can require of two schools. The solid line is the exact minimum fraction of membership variance saved in each archive for equally frequent definitions of a match. The dashed line is a lower bound when one job has only a tenth of demand. The storage cap and both matching rules stay fixed.*

### Why the same specialty wins

We give the argument in terms of the workers the service can actually name. Appendix A proves the geometric inequalities that make the answer sharp.

For a uniform name at school $`i`$, let $`M_i`$ be the three posterior grade probabilities given the school's file, seed and name. Center them at $`u=(1/3,1/3,1/3)`$. Conditional on the files and seed, averages are over names. For a single posterior $`m=(m_1,m_2,m_3)`$ use two coordinates in the plane of centered probabilities,

```math
 X=\sqrt{3/2}\,(m_1-1/3),\qquad
 Y=(m_2-m_3)/\sqrt2 .
```

$`X`$ measures evidence for nursing and $`Y`$ measures which technical specialty is more likely. Form the matrix of second moments at each school,

```math
 Q_i=\frac1S E_{\rm names}
 \begin{pmatrix}X^2&XY\\XY&Y^2\end{pmatrix}
 =\begin{pmatrix}g_i&c_i\\c_i&v_i\end{pmatrix}. \tag{9}
```

The membership gain is $`F E g_i`$, where the remaining expectation is over files and coins. Given the two files and the public seed, the schools' rosters are independent. Consequently the match probability is $`1/3+X_1X_2+Y_1Y_2`$ for a replacement and $`1/3+X_1X_2-Y_1Y_2`$ for a team. By (4), knowing a conditional probability instead of its prior saves the expected square of its change. The cross terms cancel at equal demand. The best possible pair saving divided by $`S^2`$ is therefore

```math
 E[g_1g_2+v_1v_2]. \tag{10}
```

This cancellation is the practical consequence of disagreement. Orienting the files toward one technical specialty can help the first customer and hurt the second.

**From files to a constraint on forecasts.** For a realized file of probability $`p`$ conditional on the seed, the posterior probability of any roster is at most $`1/p`$ times its prior. Thus its relative entropy from the independent prior is at most $`-\log p`$. This dominates the sum of the divergences of the marginal posteriors, by subadditivity of entropy. There are fewer than $`2e^{nr}`$ possible files. The total probability of files with $`-\log p>n(r+\epsilon)`$ is at most $`2e^{-n\epsilon}`$. The mean posterior across names also converges to $`u`$ in mean square, since it is the conditional expectation of the empirical grade proportions. Thus in every subsequential limit the law across names has mean $`u`$ and $`E_{\rm names}D(M\|u)\le r`$ almost surely. This step allows arbitrary dependence between workers after a file is read.

**The decisive inequality.** Under just these two constraints, Appendix A shows that each school's point $`(g,v)`$ lies in a polygon such that for either $`i`$,

```math
 g_1g_2+v_1v_2\le B^2+(1-B^2)g_i\le1 . \tag{11}
```

This is stronger than a bound on total information. It prices the best way of reallocating the missing evidence. Taking expectations in (11) proves the lower bound on knowledge for *every* pair of files, even if the placement service sometimes acts suboptimally.

**Attaining the bound.** One design gives each worker a forecast of nursing probability $`q`$ or $`1-q`$, with frequencies making the mean $`1/3`$. Split the remaining probability equally. This costs $`r`$ nats on average in posterior divergence and gives $`(g,v)=(1,0)`$. The other design preserves no evidence of nursing. It assigns the two forecasts

```math
 (1/3,\ 1/3\pm\sqrt{V/2},\ 1/3\mp\sqrt{V/2})
```

with equal probability, using precisely the same information budget. It gives $`(0,B)`$. Use the first design at both schools for a fraction $`(1-L/\kappa)_+`$ of the public draws and the second otherwise. Both sides lose their membership evidence together. For $`L\ge\kappa`$ the second design alone suffices.

These forecasts are realizable with a hard file cap. Call each possible forecast a letter. A list contains one letter per name. At a slightly smaller information rate, generate $`2^{\lfloor nR\rfloor}`$ candidate lists of forecast letters independently from their required marginal law. Send the index of a list whose frequencies jointly with the roster approach the prescribed joint law. For a typical roster, counting conditional types gives chance $`\exp[-n(I+o(1))]`$ per list, where $`I<r`$ is the mutual information of grade and forecast letter. The chance of missing every list tends to zero. Now let $`I`$ increase to $`r`$. The letters already use $`nr-o(n)`$ in summed information about individual grades. Independence of the original grades bounds the whole file's summed information by $`nr`$. The average extra divergence, and hence the squared posterior correction, tends to zero. Thus even someone who understands the entire index cannot recover more in the limit. This proves sharpness.

### Unequal demand and finite schools

At minority share $`\epsilon>0`$, a fraction $`2\epsilon`$ of business can be paired into equal demands. Each remaining job is worth at most $`S^2`$ by Appendix A. This gives the dashed bound $`F(1-L/(2\epsilon\kappa))_+`$ in absolute membership units. The dependence on the rare job is real. Prioritize one technical specialty for both schools on the majority replacement job. The minority job gets only a quarter of its best saving, yet overall saving is $`1-3\epsilon/4`$ of optimum. Nursing retains just a quarter of its best gain. At fixed positive shares, taking loss to zero forces the full nursing forecast. Letting the share disappear first changes the conclusion.

For a [finite test](v5/results/balanced_rosters.md), take 7,200 workers per school, exactly 2,400 of each specialty, uniformly permuted, and 1,931 bits per file. A saving above $`.9911/64`$ is feasible. Every service reaching $`.99/64`$ permits each school to save **over 32.5%** of membership variance. At 99% of the unknown *finite* optimum the bound is **over 30%**. Appendix B gives the construction and a converse allowing for the fixed counts. The construction requires an enormous public codebook. It settles a storage question while leaving efficient search open.

## 4. How much can agents who share a fact still disagree?

**They can disagree on every acceptable outcome. Requiring them to succeed with a shared record selects which combinations of goals remain feasible.** In the matching model we can count the goals that select a particular fact, and then change how the archives are shared without changing any goal.

### Counting which distinctions become common

Let a purpose specify, in each of $`m`$ equally frequent contexts, which right specialty goes with each left specialty. Any permutation $`\sigma_c`$ is allowed. A pair $`(i,j)`$ is acceptable exactly when $`j=\sigma_c(i)`$. There are $`6^m`$ purposes. They have the same base rate, stakes, filing cap and marginal value of a single grade. Use $`S^2`$ as a **common absolute benchmark**. Some purposes cannot reach it even with their own best files.

**Proposition 5 (which purposes reach the benchmark).** In the rate range of Theorem 4, a purpose reaches the benchmark in the limit exactly when every permutation in it sends some fixed left label to the same right label. Six constant purposes permit three such assignments. Exactly $`9(2^m-2)`$ purposes force a unique assignment. All remaining purposes fall short.

**Proof.** For a single permutation $`P`$, the ideal saving is $`\mathrm{tr}(P C_1 P^\top C_2)`$, with $`P`$ taking left coordinates to right and $`C_i`$ the unnormalized posterior covariance. Appendix A proves $`\|C_i\|_F\le S`$, with equality only for a binary forecast of one specialty. Cauchy–Schwarz bounds the saving by $`S^2`$. Equality requires that the two distinguished directions correspond under $`P`$. Every context of positive weight must attain equality, so all its permutations must agree on the same assignment. Conversely the binary forecasts in Section 3 then serve all contexts. Choose an assignment in nine ways. Each context has two permutations containing it. Exclude the two constant sequences. Distinct permutations of three items cannot agree on two inputs, so there is no double counting.

For example, at six contexts 558 of 46,656 purposes force a unique assignment, six leave a choice and 46,092 miss the common benchmark. This sharp fall in the number of compatible purposes matters. An analyst who uses only a high-performing institution to infer what agents generally care about is already looking at a selected population.

For even $`m`$, focus on the **balanced purposes** that use the two permutations containing their assignment equally often. Each assignment admits $`\binom{m}{m/2}`$ of these. Now give $`N`$ offices independent, uniformly counted purposes in this class. Offices can encode the same populations privately, share the left file or share both. In all cases an office sees just its assigned pair of files.

**Table 1. Fraction of balanced purpose profiles permitting all offices to reach the common benchmark.** The column for three offices counts equally weighted possibilities.

| Available archives | $`N`$ offices | Three offices |
| --- | ---: | ---: |
| Private pair for each office | $`1`$ | $`1`$ |
| Shared left file | $`3^{1-N}`$ | $`1/9`$ |
| Both files shared | $`9^{1-N}`$ | $`1/81`$ |

The first office fixes the assignment to be matched by the others on any shared side. That explains the powers in the table. The distinction between *some evidence* and *common priority* is equally measurable. At the higher cap, each private office at optimum saves 37.5% of variance on its chosen grade and 9.375% on each other grade. The other two posterior shifts are each minus half the first shift. All offices therefore learn something about **every** specialty. Only one profile in nine for three offices puts the same left specialty first. Sharing one left archive selects precisely that ninth. In the finite example, a 32% variance threshold still separates the primary specialty from both others at the $`.99/64`$ standard (Appendix B).

### How differently can the offices still act?

**At the same high standard they can disagree on two thirds of fully informed choices.** Hold the left specialty fixed and rotate the right labels cyclically for a second employer. In every context the two sets of acceptable pairs are disjoint. Each accepts one third of all pairs, so this achieves the largest possible disagreement at that base rate. Even **private** archives must prioritize the same left fact for these particular employers. A third rotation partitions all pairs among the three employers.

Sharing both sides permits a subtler kind of freedom. Exchange the two permutations on all contexts. Now the employers disagree on four of the nine fully specified pairs in every context, yet all $`\binom{m}{m/2}`$ purposes with that fixed assignment can use exactly the same optimal forecasts and the same checking policy. The files give equal probabilities to the two unprivileged specialties. Interchanging them leaves the predicted match chance unchanged. Directly supplying the grades would reveal a disagreement that even the full optimal policy conceals. These [counts](v5/results/school_goals.md) describe selection over specified purposes. Inferring how frequently agents adopt or revise them would require a process generating those purposes.

## 5. What does judging reliability add to learning the shared fact?

**It changes how much evidence to keep on which cases.** Even a service that can only accept or reverse a pair has reason to learn the common specialty. An archive trained to decide when to check can preserve the right distinction at the wrong strength for direct action.

### Let the direct competitor redesign both files

Keep both equally frequent customers, populations, evidence and budgets. Remove the option of checking. Let $`p=1/3+x`$ be the pair's conditional success probability. Without information the best direct decision is to reverse. The gain from the best use of the files is the expectation of

```math
 (2x-1/3)_+ \le 3x^2. \tag{12}
```

The inequality follows from $`3(x-1/3)^2\ge0`$. The right side is three times the gain from using the files for verification, averaged over cases. Thus the best direct improvement is at most $`3S^2`$. We compare gains above each institution's own best uninformed action. Take the large-roster limit at each rate first, then let the storage rate tend to zero.

**Proposition 6 (useful knowledge and an unusable optimum).** In this order of limits, a direct optimum retains at least 79.8% of the best capped membership gain in each file. Yet every exact limiting verification optimum, reused for direct choice, retains a vanishing fraction of the available direct gain. A single alternative design achieves over 97% of both opportunities in the limit.

**Proof.** Write a rare strong letter with posterior probabilities $`(.8,.1,.1)`$ and choose the second letter to restore the prior. If the strong letter occurs with probability $`t`$, its experiment costs $`tD+O(t^2)`$ nats, where $`D=.8\log(12/5)+.2\log(3/10)`$. The frequent letter differs from the prior by order $`t`$, so its divergence is quadratic. Take $`t=r/D+O(r^2)`$ within budget. Two strong letters make the pair acceptable with probability .66 on either job. Accepting only then gains $`.32t^2`$ over reversing. Since $`S/r\to1/(2\log 2)`$, the fraction of the direct upper bound achieved has limit

```math
 C=\frac{.32(2\log 2)^2}{3D^2}>.9705 .
```

By (12) any direct optimum would permit at least fraction $`C`$ of the verification optimum if a checker could use its files. Equations (7)–(8) give $`\kappa\to1-(4\log 2/3)^2`$ by first-order expansion. Theorem 4 therefore guarantees at least $`1-(1-C)/\lim\kappa>.798`$ of $`F`$ in each file in the limit. Counting just the two strong letters for verification gives a fraction at least $`[(.66-1/3)2\log(2)/D]^2>.97`$ for this same design.

In contrast, the exact verification optimum uses membership probabilities $`1-q,q`$. The high letter occurs with probability $`(1/3-q)/(1-2q)=O(r)`$. Only two high letters can make acceptance preferable at small rates. Even then the match probability is $`1/3+(3/2)(1-q-1/3)^2=1/2+O(r)`$. The best direct reuse therefore earns $`O(r^3)`$ against an opportunity of order $`r^2`$.

Both absolute opportunities shrink. The [design consequence](v5/results/no_verifier.md) concerns a choice at low storage rates. If a successor might lose verification rights, giving up a few percent on today's objective can protect almost all of the successor's opportunity. Agreement about **which fact** matters gives little assurance that today's best representation will transfer.

### What a successor can read from one use

The successor may inherit only transactions. Return to the higher cap $`q=1/6`$ and an optimal verification service. A uniform worker has high membership probability $`5/6`$ with frequency $`1/4`$, and low probability $`1/6`$ otherwise. Substituting the two values in (9) gives the following decisions. Fees are in units of a mistake.

**Table 2. A transaction under either definition of a good match.** Below the boundary the service checks. Ties have probability zero.

| Forecasts of the two workers | Match probability | Fee boundary | Above boundary |
| --- | ---: | ---: | --- |
| Both high | $`17/24`$ | $`7/24`$ | Accept |
| Mixed | $`5/24`$ | $`5/24`$ | Reverse |
| Both low | $`9/24`$ | $`9/24`$ | Reverse |

At a fee between $`7/24`$ and $`9/24`$, three acts distinguish all three rows. Given the unordered pair of classes, the best forecast for the worker of interest is the mean of the two forecasts. Its variance is half the variance of either, since partners are independently drawn. One selected visit therefore saves 18.75% of prior membership variance.

For repeated visits keep the target worker fixed and draw fresh independent partners and fees. Only a sequence of mixed pairs leaves the class unresolved in that band. With $`a=1/4`$, after $`j`$ such visits the two remaining joint masses are $`a(1-a)^j`$ and $`(1-a)a^j`$. Computing the remaining variance gives the fraction of the file gain recovered,

```math
 1-\frac{[a(1-a)]^{j-1}}{a^{j-1}+(1-a)^{j-1}} .
```

**Table 3. Percent of original membership variance saved.** The first three rows use ordinary visits. Each retained visit in the final row costs six ordinary encounters on average if the name can be specified.

| Visible information | One visit | Two | Three |
| --- | ---: | ---: | ---: |
| Checked or did not check | 1.29 | 2.53 | 3.73 |
| Accept, reverse or check | 3.64 | 6.93 | 9.91 |
| Act and fee | 6.25 | 11.44 | 15.76 |
| Act in the selected fee interval | 18.75 | 30.47 | 35.39 |

For example, with the fee hidden the probabilities of accepting, reversing and checking given a high target are $`(5,21,22)/48`$, versus $`(0,16,32)/48`$ for a low target. Multiplying these conditional probabilities and taking conditional means gives the second row. The [transaction calculation](v5/results/school_visit.md) applies to any sequence approaching the optimum. Equality forces the two posterior letters. Away from the three fee boundaries, choosing the wrong act incurs a positive loss. The probability of a fee arbitrarily near a boundary tends to zero with the width of the interval.

A reader needs to know the meaning of the two jobs. Secretly renaming all grades and the corresponding rules can preserve every observed transaction while averaging a named membership forecast back to its prior. Keeping the fee solves an observation problem. Keeping a dictionary solves a different one.

## 6. When does one decision reveal a common fact?

**When the best actions track that fact and changing enough of them would cost too much.** This test lets us move beyond the three specialties. It predicts both how much a single decision can reveal and when a record of the price will be worth keeping.

### A test from ordinary decisions

Standardize the desired fact $`Z`$ to mean zero and variance one. The reader observes one binary act $`A`$ and knows which service supplied it. A service can choose an evidence source $`s`$ before it sees the case, possibly by a hidden lottery. Include going without evidence. After seeing its information $`I_s`$, including any price, the service acts. For each source measure its best expected net gain $`P_s`$ over the best uninformed rule, its best act $`A_s^*`$, the absolute gap $`\Delta_s`$ between the two conditional payoffs and $`z_s=E[Z\mid I_s]`$. Write $`r_s=E[z_s A_s^*]`$.

**Proposition 7 (the price of changing the signal).** For an arbitrary service with net gain $`\pi`$ and association $`x=E[ZA]`$, every $`t>0`$ gives

```math
\begin{aligned}
 \pi-tx&\le \max_s B_s(t),\\
 B_s(t)&=P_s-t r_s+
 E\left[(t|z_s|-\Delta_s)_+
 \mathbf1\{(2A_s^*-1)z_s>0\}\right].
\end{aligned}\tag{13}
```

**Proof.** Charge $`t`$ per unit of association. The only profitable reversals of the ordinary optimal act reduce the charge by $`t|z_s|`$ at a loss $`\Delta_s`$. Take all profitable reversals and choose the best source. This attains the bound for that price. Randomizing across sources cannot improve it.

If the floor is at least $`\max_s B_s(t)+tc`$ for $`0<c\le1/2`$, then $`x\ge c`$. The same forecast $`4c(A-1/2)`$ for every eligible service saves at least $`4c^2`$ of variance by (1). Different offices may require opposite orientations of $`Z`$. This test uses ordinary payoff and outcome data, with no need to solve for the least informative service first.

For one paid source and an uninformed option, orient the fact so $`r_s>0`$. Suppose the expected weight $`|z_s|`$ of eligible reversals with $`\Delta_s\le u|z_s|`$ is at most $`Lu`$ for $`0\le u\le t`$. Integrating gives $`B_s(t)\le P_s-tr_s+Lt^2/2`$. A check at a random fee of density bounded by $`D`$ has $`L=D E z_s^2`$ when the fee is independent and the evidence determines the risk. Only one side of the cutoff is eligible. Thus **ordinary profit, association and the abundance of cheap reversals** suffice for a numerical prediction. Include the uninformed option's zero in the maximum. At low floors it can be cheaper to skip opening some records altogether.

This use of a shifted threshold builds on [Menon and Williamson's constrained classification](https://proceedings.mlr.press/v81/menon18a.html). The [full calculation](v5/results/action_margin.md) distinguishes first disclosure from a useful amount, including the case where the choice of evidence is hidden. Estimating the inputs itself requires access to matched outcomes.

### A prediction fixed before a change of year

We tested the distinction on two jobs constructed from [Washington, D.C. bicycle rentals](https://doi.org/10.24432/C5W894). Draw a day uniformly and a rental uniformly within its customer group from 06:00 to noon. A dispatcher expects registered riders before 09:00 and casual riders later. Before seeing any case information the dispatcher can pay .003 of a mistake to open the day's log. The log identifies the day and its risks, leaving the particular rental uncertain. Then it can trust the standing shift assignment or pay a uniform fee on $`[0,1]`$ to get it right. A later observer wants to know whether it was a workday, defined as a day that was neither a weekend nor a holiday. The rentals are measured. Purchases and payments here and in the vehicle test are modeled.

At conditional error probability $`p`$, paying below $`p`$ minimizes cost. With the fee hidden, this gives a check with probability $`p`$. Checking instead with frequency $`b`$ costs at least $`(b-p)^2/2`$ extra. The net advantage of always opening over staying blind is $`\mathrm{Var}(p)/2-.003`$. On workdays the registered dispatcher's error rate fell from .7967 to .3504 relative to other days. The casual dispatcher's rose from .1186 to .2806. **The very same act is evidence in opposite directions.**

We [fixed forecasts on 359 eligible days in 2011](v5/notebook/P5-C005/bike_plan.md) and tested on 364 in 2012, including 248 workdays. The reader sees one check decision, optionally accompanied by the fifth of the fee range in which it occurred. Each office must earn at least 90% of its own best net gain. Those gains were .020642 and .003939. For every eligible service we bound improvement over predicting the *2012* mean, although the frozen forecasts had no access to that mean.

**Table 4. Workday variance saved on 2012 decisions, in percent.** Frozen columns are lower guarantees rounded down. Hindsight columns give the best attainable worst-case guarantee with calibration on 2012, rounded to three decimals.

| Service | Check, frozen | Hindsight | With fee fifth, frozen | Hindsight |
| --- | ---: | ---: | ---: | ---: |
| Registered | 8.22 | 8.265 | 21.70 | 22.683 |
| Casual | 1.26 | 1.271 | 3.08 | 3.619 |

Keeping the coarse fee was worth more than perfect recalibration of the bare bit. The same ordering held for two other questions about later hours. An evening peak means that rentals in the 17:00 and 18:00 hours reached at least 1.5 times those at 12:00 and 13:00. Evening share is the evening fraction of those four hours. All twelve [frozen guarantees](v5/results/shifts.md) exceeded 85% of their respective [hindsight limits](v5/results/reading_ceiling.md). Appendix C explains how to check a guarantee over arbitrary procedures. The simple three-measurement calculation was developed *after* the test. It gives 8.26% for the registered service and a conservative .90% for the casual one.

Three changes of conditions expose the mechanism.

* **Anonymity.** Pool one third registered traffic with two thirds casual and conceal the job name. The best net gain is .009506. Complete concealment of the workday is possible up to .009325 on the bare check, but only .002753 if the fee fifth survives. At 90% the prediction therefore depends on which record was kept.
* **A common absolute standard.** We predicted that both services could earn .005. The casual one could not. At that lower standard for the registered service, even the best guarantee falls to .374%. The forecast designed for 90% competence can *increase* error by 4.56%. Knowing the threshold matters to the reader.
* **Direct reassignment.** Let the dispatcher switch shifts without buying verification, paying the same .003 to open the log. At 90% of the resulting opportunity, a switch alone guarantees 52.24% on registered traffic but only .11% on casual traffic. Registered demand often moves the risk through one half. Casual demand often changes its size while leaving the preferred shift unchanged. [Direct controls](v5/results/shift_controls.md) include the calendar itself. A planner who already has the date can simply look up the workday. The incremental gains on evening outcomes beyond calendar information can be tiny.

### The cost of mistaking a profile for a transaction

A second test asks what good advice about engines reveals about miles per gallon (MPG). Use [Auto MPG](https://doi.org/10.24432/C5859H), excluding six cars with missing horsepower. Rank displacement, horsepower and cylinder count against the 214 cars through 1976, counting ties halfway. On each of the 178 later cars a recommendation about attribute $`j`$ holds with probability $`5/8+F_j/4`$, where $`F_j`$ is the reference rank fraction. All recommendations favor acceptance. Only the value of checking varies.

Give the three jobs equal weight and use (4). A seller pays for a binary prefix code before learning the job. Only the filed information and independent coins remain. Knowing the car is worth .00327315 mistake units before storage. A bit costs .40 times this amount. At a net floor of .10 of that value, the following claims hold against every qualifying seller.

* Seeing the three response probabilities $`q_j`$ saves **at least 12%** of MPG variance. One predictor is mean MPG minus $`26\sum_j(q_j-Ep_j)`$, where $`p_j`$ is the physical reliability. The means use the later population.
* Observing only whether the seller checked, with the job and price hidden, gives an [exact guarantee](v5/results/fuel_limit.md) of **.16914%** to the precision shown. A seller mixing blank files with one-bit files attains that limit.
* Selecting checks and nonchecks with offered fees from .18 to .35 (34% of opportunities) [guarantees at least 1.14%](v5/results/fleet_one.md). A customer requiring 1% can meet it that way.

A separate [one-bit learner](v5/results/fleet.md) trained on older vehicles earned .2008 net in the new market. Its frozen calibration saved 42.02% of squared error on differences between cars, yet raised level error by 21.34% against the newer mean. Thus an old judgment can preserve comparative information while its interpretation as a level needs repair. These small absolute stakes also give a concrete reason to compare the cost of keeping a record with the cost of obtaining a new measurement.

## 7. Who pays to learn the facts that good judgment requires?

**One customer's practical need to check a judgment can finance another customer's learning.** So far we have bounded what successful agents must retain or disclose. A necessity theorem can demand information that no one has an incentive to acquire. We now let a decision maker learn only through the reports it chooses to buy.

### A reason to investigate the instrument

Each visit has an unobserved flag $`X`$ of unknown probability $`\theta\in[0,1/4]`$ and an independent reporting fault $`U`$ of known probability $`\tau\in(0,1/4]`$. A purchased reading is $`Y=X\oplus U`$. The reading is wrong precisely when the fault occurs. A fraction $`\alpha\in[0,1/2]`$ of customers want to act on a fault, the others on a flag. The target $`Z`$ is therefore $`U`$ or $`X`$. A customer sees its job, an independent uniform price $`t`$ and an independent uniform test fee $`f`$, both on $`[0,1]`$. It may pay $`f`$ to see the reading before acting for payoff $`a(Z-t)`$, $`a\in\{0,1\}`$. Only bought readings supply feedback. Neither the truth of a case nor the realized payoff is returned. Cases are independent with one shared population rate.

The probability of a positive reading is $`p=\tau+(1-2\tau)\theta`$. Knowing $`p`$ identifies $`\theta`$. At $`\theta=0`$ a reading is worthless on a flag job. On a fault job in that population, the same reading is perfectly informative. The fault customer can pay for an observation that the flag customer needs in order to discover how rare flags are.

Write $`z=\mathrm{Cov}(Y,Z)`$. The covariances on the two jobs are

```math
 z_X=(1-2\tau)\theta(1-\theta),\qquad
 z_U=(1-2\theta)\tau(1-\tau).
```

For a buyer who knows the population, the value of seeing the reading before acting is a triangle as a function of $`t`$. It is zero outside the two conditional means of $`Z`$ given $`Y`$, and peaks at $`t=EZ`$ with height $`z`$. Compare the payoffs of always acting, never acting and acting only when the reading is positive. The distance between the conditional means is $`z/[p(1-p)]`$. Integrating over price and then fee gives the probability of buying and the expected net payoff,

```math
 q_Z=\frac{z^2}{2p(1-p)},\qquad
 W_Z=\frac{(EZ)^2}{2}+\frac{z^3}{6p(1-p)}. \tag{14}
```

**Theorem 8 (the cost of learning through work).** For fixed positive noise, the least worst-case cumulative regret over $`T`$ visits is of order $`T^{1/3}`$ with only flag work, and of order $`\log(eT)`$ at any fixed positive share of fault work with shared evidence. Regret compares with a judge who knows $`\theta`$ and must pay the same fees for the same reports.

**Proof.** A rule using an estimate $`x`$ of the rate loses at most a constant times $`(x-\theta)^2`$ per visit in expectation. Each of the three expected options is affine in the rate. A wrong choice requires two options to be within order $`|x-\theta|`$ of a tie. An independent uniform price or fee puts probability of this same order near the tie. Conversely, at fees above half, no informed customer needs a reading. Integrating the flag decision over prices alone then gives a Bayes regret lower bound proportional to the posterior variance of the rate.

Use blocks of lengths $`n=1,2,4,\ldots`$ and freeze the previous block's estimate. Invert the purchased sample mean to estimate $`\theta`$, clipping to its range. Buying never depends on the unread bit. With positive review share, (14) gives a positive lower bound on the purchase probability for every estimate, so the next block's mean squared error is $`O(1/n)`$. This costs $`O(1)`$ per block. Even observing every reading leaves order $`1/n`$ estimation risk under a smooth interior prior. This follows by integrating the estimation error against the joint score and applying Cauchy–Schwarz, the Bayesian information inequality. Summation gives the logarithmic lower bound.

For flag work alone, also buy at every fee below $`n^{-1/3}`$. These extra readings cost at most $`n^{1/3}/2`$ in expectation. Ignore the extra readings when acting if the original rule would have declined. Together the purchases yield order $`n^{2/3}`$ observations or more in expectation, with a binomial lower tail, so the next block's estimation loss is $`O(n^{1/3})`$. The sum is geometric. For the converse, at $`\theta=0`$ even the cheapest expected $`m`$ purchases cost at least $`m^2/(2T)`$ by sorting fees and convexity. Distinguishing zero from $`\theta=h=T^{-1/3}`$ requires order $`h^{-2}`$ observations at fixed noise. More precisely the history divergence from zero to $`h`$ is at most a constant times $`mh^2`$ by conditioning on purchases. If $`m`$ is below a sufficiently small multiple of $`h^{-2}`$, the two histories still overlap by a constant at every date. Under an equal prior the mean posterior variance stays of order $`h^2`$, costing order $`Th^2`$. Otherwise the fee bill at zero already costs order $`T^{1/3}`$. This proves both rates for large $`T`$.

The [uniform calculation](v5/results/buy_learning.md) locates the transition even when work shares and noise change with the horizon. Up to constant factors the regret is

```math
 \log(eT)+\frac{1}{\alpha}
 \log\!\left(1+\alpha(\tau^2T)^{1/3}\right) , \tag{15}
```

with the continuous limit at zero. The second term changes regime around $`\alpha(\tau^2T)^{1/3}=1`$. Opposing the original payoff by replacing it with $`-a(Z-t)`$ merely complements the final act. It leaves the purchase policy and what can be learned unchanged. The additional purpose has to fund evidence in a direction that would otherwise be missed. [Covariate diversity in bandits](https://arxiv.org/abs/1704.09011) and [costly reward observations](https://proceedings.mlr.press/v216/tucker23a.html) are closely related. Here the flow of information is determined by the current value of a test to a different customer.

### How long the second customer takes to help

To measure when learning pays, take equal prior odds on $`0`$ and $`h`$. Set $`b=65/64`$, $`\tau=1/(1+b+\cdots+b^5)`$ and $`h=(b^5-1)\tau/(1-2\tau)\simeq.01901`$. A positive report multiplies the odds of $`h`$ by $`b^5`$ and a negative report divides them by $`b`$. On this grid a backward calculation compares immediate test value plus the expected future value of updated odds with today's fee. A control gives 75% of visits to flags and 25% to an unrelated event of known probability. The control can still buy a reading to learn. Replace that quarter by fault work, keeping access and prices fixed.

![Cumulative decision regret per visit under paid review, a neutral job and separate learning](v5/report/learning.png)

*Figure 2. When paying for review starts to help. Each point is cumulative expected regret divided by visits so far, in millionths of a case stake. Both roles can use bought readings on the shared curves. With separate learning, a report from one role cannot update the other. The horizontal axis doubles between observations.*

At 4,096 visits the review service has **7.35% more** cumulative regret than control. Its flag decisions are already better, but it makes new mistakes on fault cases. The first strict overall advantage occurs at 36,375 visits. At 262,144 visits cumulative regret is 6.036 versus 8.738, **30.92% less**, or about .0000103 stakes saved per visit. Separating the two roles' evidence raises regret to 9.275 despite slightly *more* purchases. Giving everyone the readings free after acting lowers it to .173. These are [dynamic calculations](v5/results/review_crossover.md) of loss against informed performance on each workload. They do not compare the intrinsic worth of the jobs.

The numerical crossing was observed before developing an approximation to predict it. In a [separately specified follow-up](v5/notebook/P5-C005/cross_plan.md) the prediction used the curvature of decision value, how often informed buyers investigate and how much a reading changes the odds. Errors in six designated small-separation cases ranged from 1.82% to 4.67%. A simpler estimate did better on the widest separation. The distinction between needing a fact and being able to afford it can persist for a substantial part of a learner's working life.

## 8. Which facts survive a change of purpose?

**A measured relationship can transfer even when copying the decision it once justified is costly.** We test this first by changing what counts as a bad judgment, then by changing the rewards a player is trying to earn. The first experiment prices a decision. The second asks whether a choice of teacher helps a learner acquire transferable distinctions.

### A customer who cares about disagreement can help one who cares about truth

Two people label the same item. Let $`M`$ indicate disagreement, $`q=\Pr(M=1)`$, and $`Z`$ indicate that the first label disagrees with an external reference. A customer can pay to learn $`M`$ before acting for $`a(Z-t)`$. Only the disagreement bit is sold. Use uniform independent $`t\in[0,1]`$ and fee $`f\in[0,1/4]`$. A second customer instead wants to know whether a third person will disagree with the first.

Let $`e=EZ`$ and $`k=E[Z\mid M=1]-E[Z\mid M=0]>0`$. The conditional risks are $`e-qk`$ and $`e+(1-q)k`$. The same triangle as in (14), now with four times the fee density, makes the gain over the best informed no-purchase policy $`Ck^3`$, where $`C=2q^2(1-q)^2/3`$. For a policy using the correct $`q`$ but an assumed rate $`b`$ and contrast $`l`$, the realized increment is

```math
 -\frac{(b-e)^2}{2}+C(3l^2 k-2l^3). \tag{16}
```

Indeed, at fixed $`q`$ each policy's return is affine in $`e,k`$. The optimal value is $`e^2/2+Ck^3`$. Its tangent at $`(b,l)`$ is exactly the return of that policy. Subtract the informed baseline $`e^2/2`$. Thus two clients can agree almost exactly on how much a dispute raises risk and still make expensive mistakes by using the same default.

If the first two labels are exchangeable, a disputed pair has at most one correct label. Suppose $`0<q\le1/6`$ and $`e\le3q/4`$. The rule $`b=.65q,\ l=.53`$ retains **over three quarters** of the incremental gain without seeing reference labels. To check this, the constraints $`e-qk\ge0`$ and $`e+(1-q)k\ge1/2`$ with $`e\le3q/4`$ give a triangle. Subtract $`.75Ck^3`$ from (16). The result is concave on that triangle, so it suffices to check its three vertices. [The vertex bounds](v5/results/disputed_opinion.md) give fractions above .79, .77 and .76. The rate restriction matters. Two people who routinely agree on wrong answers can make a dispute count a poor guide to error.

In [CIFAR-10H](https://arxiv.org/abs/1908.07086), we used 514,200 recorded human judgments, splitting 10,000 images equally between pilot and test. The supplied class serves as the reference. The pilot uses two randomly selected judgments per image. The test averages all ordered draws without replacement within each held-out image. The [rule was fixed before scoring](v5/notebook/P5-C005/votes_plan.md). These are new decisions on existing labels.

Disagreement raised the chance of a reference error by 51.94 percentage points and the chance of a third dissent by 51.26 points. But reference error averaged 5.26%, against 8.44% for third dissent. Copying the fully informed dissent policy retained just **9.25%** of the available increment for finding reference errors. Using the pilot dispute rate .0798 in the simple rule retained **99.88%**. The full amount at stake was only .000558 per decision. A [larger panel](v5/results/crowd_transfer.md) using five extra opinions per pilot image did slightly better on average over 512 redraws. The two-vote calculation is particularly attractive if the first client is already collecting disagreements. The user of the rule must still check that shared mistakes are rare enough, or [audit the transferred decision itself](v5/results/reference_audit.md).

### Judging teaching rewards by the facts their students can use

[Phase 4's teaching experiments](paper_v4.md#which-teaching-rewards-help-a-player-learn-a-different-goal) found that playing to win, and sometimes playing to lose, could produce representations useful to players with other goals. Phase 5 separates two explanations. A teacher could choose good actions, or its training targets could direct attention to useful consequences. Hold the first explanation fixed. Add a state-dependent level to every move value at an intermediate position. Implement it by differences of a potential along the path, zero at the start and finish. All move advantages and all complete path totals stay the same.

Here is why the learned representation can nevertheless change. In a weighted training matrix $`D`$ of action values with row means removed, use the same $`m`$ move slots in every row and equal slot weights. A lesson adds $`z\mathbf1^\top/\sqrt m`$. For $`h`$ versions of the lesson and a rank-limited shared linear representation trained by least squares, the best subspace consists of the leading eigenvectors of

```math
 DD^\top+\frac1h\sum_{i=1}^h z_i z_i^\top . \tag{17}
```

The cross terms vanish because $`D\mathbf1=0`$. Thus one can make a chosen three-dimensional subspace dominant with three levels. Decompose $`DD^\top`$ into blocks on the chosen space and its orthogonal complement, with off-diagonal block $`C`$. Add the positive semidefinite matrix with blocks $`tI,-C,-C^\top,C^\top C/t`$ in row order. This matrix has rank three. It cancels the coupling and raises all three desired eigenvalues above the rest for large $`t`$. [The exact minimum number](v5/results/teaching_levels.md) can be smaller. Removing all levels before training would remove this effect.

We applied this construction to three directions describing **how changing the move changes expected terminal attributes** under uniform continuation. The teacher can compute them before seeing the students' rewards or the changed opponent. We used first line, counting lines, gravity, connection, claiming and bidding games, with held-out position orbits. Neural learners used one or four hidden layers of width 64. Across conditions there were 5,760 neural fits. Successors fit ridge readers on 128 labeled positions against a new opponent that tries to win the old game 80% of the time and plays uniformly otherwise. We score expected play from held-out positions.

**Table 5. Mean gain in successor reward above uniform play.** Seven structured reward families, averaged across the six games. The later goals and the teacher's attributes share a vocabulary. Perfect play gains .41544.

| Lesson | Rank three | Deep first layer | Deep last layer |
| --- | ---: | ---: | ---: |
| Designed move effects | .15729 | .16585 | .15563 |
| Same rows shuffled within turn and seat | .12181 | .16519 | .13694 |
| Ordinary victory level, matched size | .11152 | .16645 | .12705 |
| State attributes in place of move effects | .09133 | .16728 | .14787 |

The final deep features earned **13.6% more above uniform play** than the shuffled control. The paired gain was .01869, with a 95% Student interval [.01739, .01999] over 24 block indices conditional on these games, without multiplicity correction. It was positive in all six game means. The gain fell to .00299 for independent lottery rewards. The first layer changed little. Direct access to raw positions earned .18525 on average and won the aggregate comparison. The designed deep features beat raw positions in claiming and bidding. In an exploratory comparison, choosing among seven direct representations by how well they predicted move effects earned .19880. Adding the shallow trained representation as an option raised this to .20354. That comparison leaves training and selection costs unpaid.

[Potential shaping](https://people.eecs.berkeley.edu/~pabbeel/cs287-fa09/readings/NgHaradaRussell-shaping-ICML1999.pdf) and [auxiliary tasks](https://proceedings.mlr.press/v130/lyle21a.html) supply established mechanisms. Explicitly supplying the same training labels gives the same objective. The [experiment](v5/results/teaching_test.md) isolates something a judge of teachers can use. When later rewards vary, the effects of actions can have transfer value that the original winner's preferences do not reveal. This is evidence about particular learners. Equation (17) guarantees control of a training subspace in the linear model only.

## 9. What successful judgment can establish

**Agents who disagree can converge on a factual distinction because each would lose too much by ignoring it.** One can sometimes predict the distinction, the amount retained and the cost of concealment from the assignment of work and the available evidence. The price of a review separates transferable skill from the quality of a new judge. A network of comparisons identifies which of those distinctions each office must know. A memory constraint makes it possible to determine which single distinction survives when many might be useful.

The kind of convergence matters. On a fixed finite network with positive weights and a path between every pair of jobs, (5) drives the mean squared error on each transfer sign to zero as the shortfall goes to zero. A wrong sign costs at least one unit of squared error. Summing those error bounds shows that the entire pattern of relative signs becomes recoverable with probability tending to one. The global orientation remains undetermined, and knowledge of the pattern cannot eliminate fresh grading noise. With the schools' storage cap of .268273 bits per worker (rounded), even optimal judgment recovers only 37.5% of the variance in nursing membership. There the common truth takes the form of a shared ability to predict a particular fact, with precisely bounded accuracy.

The strongest consequence for ends is selective. One archive can make whole classes of goals incompatible with a high standard of performance. Within the surviving class, even perfect agreement on which facts to learn leaves room for sharp disagreement over what to do. Selection on a common institution can therefore produce more apparent agreement than selection on competence alone.

The original conjecture goes further if read as a prediction about the usual course of development of intelligent agents. We have no distribution of natural purposes from which to estimate that frequency. We do have an operational prediction for a new setting. Identify a fact independently, measure where good actions depend on it, and price departures that would make the fact unrecoverable. Compare that price with the losses the agents can tolerate. Then check who can actually buy, retain and interpret the evidence. Each of these steps can turn agreement in principle into a useful prediction or reveal where another institution would learn something different.

The most informative next test would vary specialty frequencies while keeping payoffs and access fixed, and charge for finding each file as well as storing it. With unequal frequencies one worker's grade can help a single customer on its own. Comparing two customers against the strongest single use at the same budget would show how much of the pressure comes from different purposes and how much from a dominant regularity of the world.

## Appendix A. The geometry of limited memory

The proof of Theorem 4 and Proposition 5 needs two different results. For a single matching rule we must rule out an advantage from spreading a file over several directions. For balanced jobs we must also bound the gain from redirecting the file away from the particular membership the jobs select. We give both arguments for three grades and the full rate interval (7).

### A.1. The entropy budget

Let $`M`$ be a random posterior with uniform mean $`u`$, $`E D(M\|u)\le r`$, $`Z=M-u`$, $`C=E[ZZ^\top]`$ and $`T=\mathrm{tr}C`$. All logarithms in the proof are natural. For grade $`i`$, decompose $`Z=\xi_i e_i+Y_i`$, with $`e_i`$ the unit vector from the uniform point to vertex $`i`$, $`\xi_i=\sqrt{3/2}\,Z_i`$ and $`Y_i`$ perpendicular. Put

```math
 s_i=E\xi_i^2,\quad A_i=E\frac{\|Y_i\|^2}{1-M_i},\quad
 k=S'(r)=\frac{3(1-2q)}{2\log((1-q)/q)} .
```

A zero denominator contributes zero. As a function of $`x(1-x)`$, $`H(x)`$ is increasing and strictly concave. This follows by writing $`\log 2-H(x)`$ as the positive power series in $`(1-2x)^2=1-4x(1-x)`$ used below. Thus $`S`$ is increasing and concave. Jensen's inequality shows that if the membership part of the entropy bill is $`b=H(1/3)-E H(M_i)`$, then $`s_i\le S(b)`$, with equality precisely for the two complementary probabilities of (7) at rate $`b`$. Conditional on nonmembership the remaining binary contrast costs at least $`A_i`$, by the binary divergence bound $`D(x\|1/2)\ge2(x-1/2)^2`$. Consequently

```math
 s_i\le S(r-A_i)\le S-kA_i,\qquad A_i\le E(1-M_i)/2=1/3. \tag{18}
```

We also need $`T\le r/(2\log 2)`$ and $`\mu_3=E\sum_i Z_i^3\ge T-2r/3`$. The second follows by expanding $`x\log x`$ through the cubic term at $`1/3`$, with nonnegative remainder. For the first, the pointwise inequality $`D(m\|u)\ge2\log(2)\|m-u\|^2`$ is the three-state [Potts free-energy bound](https://arxiv.org/abs/cond-mat/0410744). A short proof minimizes the difference on the simplex. A zero coordinate cannot minimize it, by moving a little mass there. At an interior minimum $`\log m_i-4(\log 2)m_i`$ is constant. There are at most two levels and the larger cannot occur twice, by varying two large coordinates in opposite directions. For one exceptional entry $`x`$, the divergence is binary against $`1/3`$ and the squared norm is $`3(x-1/3)^2/2`$. The tangent of entropy as a function of variance at $`2/9`$ gives the desired bound.

### A.2. Concentration on one specialty

**Lemma 9 (single relation).** $`\|C\|_F^2\le S^2`$. Equality requires varying a single membership probability between $`q`$ and $`1-q`$, with the two other grades equally likely conditional on nonmembership.

**Proof.** Let $`\Delta=S^2-\|C\|_F^2`$. Bound the off-diagonal block in the decomposition about grade $`i`$ by weighted Cauchy–Schwarz. Since $`EY_i=0`$, one may subtract the best constant from $`\xi_i`$ before applying the bound. The resulting subtraction in the weighted second moment is $`(E[(1-M_i)\xi_i])^2/E(1-M_i)=s_i^2`$. Hence

```math
 \|E[\xi_iY_i]\|^2\le A_i\{E[(1-M_i)\xi_i^2]-s_i^2\}.
```

The remaining block has squared norm at most $`A_i E[(1-M_i)\|Y_i\|^2]`$. Using (18) to bound $`S^2-s_i^2`$ now gives

```math
\begin{aligned}
 \Delta&\ge A_i B_i,\\
 B_i&=k(S+s_i)-E[(1-M_i)(\xi_i^2+\|Z\|^2)]+2s_i^2 .
\end{aligned}
```

The three axes are equally spaced in the centered plane. Averaging their projected second moments gives $`T/2`$ and averaging the squares of those moments gives $`(T^2+2\|C\|_F^2)/8`$ by diagonalizing $`C`$. Substitution yields

```math
 \frac13\sum_i B_i
 = kS+(k/2-1)T+\mu_3/2+(T^2+2\|C\|_F^2)/4 .
```

Apply the two bounds in A.1 and $`T^2\ge\|C\|_F^2`$. Some $`i`$ has $`B_i\ge\eta S-3\Delta/4`$, where

```math
 \eta=k+\left(\frac{k-1}{4\log 2}-\frac13\right)\frac rS+\frac34 S>.015 .
```

For reproducibility, [the rational check](v5/notebook/P5-C005/category_bounds.py) starts with $`[1/6,1/3]`$ in $`q`$. Bound the first two terms at the left endpoint by concavity of $`S`$ and the last at the right. Bisect until the lower bound exceeds .015. Eight intervals suffice. For $`1\le x\le6`$ sum the first 40 terms of $`2\sum_{j\ge0}z^{2j+1}/(2j+1)`$ with $`z=(x-1)/(x+1)`$, bounding the remaining logarithm by $`2z^{81}/[81(1-z^2)]`$.

Thus $`\Delta(1+3A_i/4)\ge .015 S A_i`$. This proves nonnegativity. Equality requires $`A_i=0`$, whence $`s_i=S`$ and equality in the membership entropy bound. Conversely that binary experiment attains $`S^2`$.

This distinction matters for the relationship to known results. The eigenvalues of $`3C`$ on the centered plane are [principal inertia components](https://arxiv.org/abs/1704.00820). For two independent outputs conditional on a *common* uniform grade, the joint-to-product density ratio is $`3M^\top M'`$. Thus the chi-squared information of the outputs is $`9\mathrm{tr}(CC')`$. This is another way to express the single-relation objective on our two **independent** rosters. [Double-sided information bottlenecks](https://www.mdpi.com/1099-4300/24/9/1321) with mutual information and [fixed Potts channels](https://arxiv.org/abs/2005.05444) are close comparisons. Maximizing the trace alone gives a different answer. Mix the uniform posterior with the three permutations of $`(2/3,1/6,1/6)`$ equally. This saturates the trace bound but gives squared norm $`T^2/2`$, about half the optimum as $`r`$ tends to zero. The [comparison of objectives](v5/results/categories_review.md) explains why the single direction and the price of departing from it require additional arguments.

### A.3. The strongest alternative to keeping the named grade

Return to the scalar coordinates $`X,Y`$ of (9), with grade one first. Write $`w=EY^2`$ and let $`\phi(w)`$ denote the left side of (8) with $`w`$ replacing $`V`$. We show that $`ED(M\|u)\ge\phi(w)`$. For $`w>0`$, put $`a=3\sqrt{w/2}`$, $`z=\mathrm{atanh}(a)`$, $`c=\cosh z`$. The trace bound gives $`w<.135`$, hence $`a<.8`$ and $`c<4`$. For the auxiliary probability vector $`\pi=(c,1,1)/(c+2)`$, tilt its coordinates by exponents $`(0,s,-s)`$ with $`s=zY/\sqrt w`$. Nonnegativity of divergence from this tilted distribution gives

```math
 D(M\|\pi)\ge\sqrt2\,sY-\log\frac{c+2\cosh s}{c+2}.
```

The logarithm is concave in $`s^2`$. Differentiating reduces this to $`c(s\cosh s-\sinh s)\le\sinh(2s)-2s`$ for $`s>0`$. After multiplication by $`(2j+1)!`$, the coefficients of $`s^{2j+1}`$ are $`2jc`$ and $`2^{2j+1}`$ for $`j\ge1`$, proving the inequality. Now $`E s^2=z^2`$ and $`E D(M\|\pi)=E D(M\|u)+D(u\|\pi)`$. Jensen's bound is attained by the two equiprobable tilted vectors at $`s=\pm z`$. Their components are $`1/3,(1\pm a)/3,(1\mp a)/3`$, and their cost is exactly $`\phi(w)`$. The zero case follows immediately.

Let $`\rho=r/(2S\log 2)`$. This contrast bound, the trace bound and (18) enclose the normalized moments in the polygon

```math
 0\le g\le1,\qquad 0\le v\le\min\{B,\rho-g,(1-g)/k\}. \tag{19}
```

The numerical slack needed over the entire interval is $`.7<B<.925`$, $`.62<k<.73`$ and $`\rho-1\le B(1-B)`$. Here are details to make that last comparison checkable. The expansion

```math
 \log 2-H((1+x)/2)=\sum_{j\ge1}\frac{x^{2j}}{2j(2j-1)}
```

and $`(1-2q)^2=1/9+8S/3`$ make $`r/S`$ convex in $`S`$. Bounding it by its endpoint chord for $`0<S\le1/8`$ gives $`1\le\rho\le1+.59S`$ and $`1.386\le r/S\le1.387+.82S`$. The derivative $`k`$ lies between $`1/\log5`$ and $`1/(2\log2)`$. The same expansion gives

```math
 1.5w+1.125w^2\le\phi(w)
 \le1.5w+\frac{1.125w^2}{1-4.5w}.
```

Test $`.7S`$ and $`.925S`$ to bound $`B`$. Up to $`S=.11`$, use $`.59S<.925(1-.925)`$. Above .11, testing $`.918S`$ gives $`B<.918`$ and $`.59S<.918(1-.918)`$. This proves the required bounds.

Finally put $`A=\rho-B`$ and $`D=(\rho-1)/(1-k)`$. To bound the dot product in (10), hold the first point fixed and try the second at the four upper vertices of (19). At $`(0,B)`$ and $`(A,B)`$ the result is at most $`B^2+Ag_1`$, and $`A\le1-B^2`$. At $`(1,0)`$ it is $`g_1`$. At the remaining vertex $`(1-kD,D)`$ it is at most $`g_1+(1-g_1)D/k`$, with $`D/k\le(.59/8)/(.73\cdot.27)<.375<B^2`$. Interchange the schools. This establishes (11) for both. The [geometric proof](v5/results/school_geometry.md) and [endpoint checks](v5/notebook/P5-C005/schools_check.py) give the constants used in Figure 1.

## Appendix B. A finite storage certificate

The fixed quotas give the empirical posterior distribution across names mean exactly $`u`$, but the grades within a school are now dependent. For $`n`$ divisible by three put

```math
 D_0=\log\frac{3^n}{\binom{n}{n/3}\binom{2n/3}{n/3}},
 \qquad \eta=\frac{D_0+\log 2+1}{nr}.
```

A file with probability $`p`$ conditional on a public seed increases the posterior-to-independent-prior ratio to at most $`e^{D_0}/p`$. Thus summed marginal divergence is at most $`D_0-\log p`$. Set $`e=(D_0-\log p-nr)_+/(nr)`$. Diluting this posterior law by mixing in the constant $`u`$ with weight $`e/(1+e)`$ gives a feasible comparison at rate $`r`$ whose matrix is $`Q/(1+e)`$. The count of files gives $`\Pr(-\log p>nr+\log2+t)\le e^{-t}`$ for $`t\ge0`$, so $`E[e\mid\text{seed}]\le\eta`$.

Apply (11) to both diluted laws. Restoring the scale adds at most $`e_1+e_2+e_1e_2`$ to the normalized bound, because its diluted right side is at most one and dilution can only decrease $`g_i`$. The excesses are independent given the seed. Thus at a pair saving of at least $`(1-L)S^2`$ each school satisfies

```math
 E g_i\ge 1-\frac{L+2\eta+\eta^2}{\kappa}. \tag{20}
```

For $`n=7200`$ and $`q=1/6`$, $`D_0<9.08`$, $`\eta<.008047`$ and $`\kappa>.19829608`$. Setting $`L=.01`$ and multiplying by $`3/8`$ gives the 32.5% lower bound. For either other grade the direction has components of magnitudes $`1/2,\sqrt3/2`$ in the original axes. Write $`G`$ for the right side of (20). By (19) after dilution, $`Eg_i\le1+\eta`$ and $`Ev_i\le(1+\eta-G)/k`$. The triangle and reverse triangle inequalities bound the other grades' saved fractions between

```math
 \frac38\left(\frac{.931-.824}{2}\right)^2
 \quad\text{and}\quad
 \frac38\left(\frac{1.005+.824}{2}\right)^2 .
```

Here $`\sqrt G>.931`$, $`\sqrt{1+\eta}<1.005`$ and $`\sqrt{3(1+\eta-G)/k}<.824`$. The range lies strictly between .1% and 31.4%. A shared file cannot put two specialties over 32%. Matching the primary label suffices by the following construction.

For each school draw a public list of $`2^{1931}-1`$ independent uniform subsets of 1,800 names. Use the first containing precisely 1,498 of the 2,400 target workers. Send its index, reserving one code for failure. For a given roster the success probability per draw is

```math
 p_*=\frac{\binom{1800}{1498}\binom{5400}{902}}{\binom{7200}{2400}} .
```

The expected number of successes exceeds 15. Failure has probability below $`10^{-6}`$. If either search fails, use uninformed advice. Otherwise the fractions of target workers inside and outside are $`1498/1800`$ and $`902/5400`$. The other two specialties are exchangeable. The two membership shifts from the prior equal $`1-16/7200`$ times the optimal limiting shifts. The shifts multiply across schools and the reward is quadratic. The relative pair saving is therefore at least $`(1-10^{-6})^2(1-16/7200)^4>.9911`$. For the guarantee relative to the finite optimum, use $`L=1-.99\cdot.9911`$ in (20). [The finite checker](v5/notebook/P5-C005/rosters.py) uses integer counts and rational logarithm bounds.

## Appendix C. How the transaction guarantees were checked

### C.1. Frozen forecasts and later calibration

In the bicycle problem take a fee interval $`[l,h]`$ and let $`u,v`$ be the forecasts after reliance and checking. A service that checks from $`l`$ up to $`x`$ contributes $`p(h-x)+(x^2-l^2)/2`$ to operating cost, with $`p`$ the error probability. For fixed check mass, selecting the cheapest fees maximizes the service's earning without changing either forecast's frequency.

To bound how badly the reader can do, maximize forecast error plus $`\lambda>0`$ times service earning. For target $`Y`$ the maximizing cutoff is

```math
 x=\mathrm{clip}_{[l,h]}
 \left(p+\frac{(Y-v)^2-(Y-u)^2}{\lambda}\right). \tag{21}
```

The blank calculation averages inside the parentheses before clipping. Sum over intervals, average days and include the opening charge. Take the better of opening and staying blind. Subtract $`\lambda`$ times the earning floor to upper bound error for every eligible service. This prices the reader fixed in 2011 without changing it in light of later data.

To bound even the best hindsight reader from above, construct a service mixing such cutoffs at the required earning. Its true conditional means minimize error. The [rational comparison](v5/notebook/P5-C005/bike_oracle.py) brackets all twelve hindsight guarantees to within $`10^{-8}`$ of variance. The [2011 forecast record](v5/notebook/P5-C005/bike_rules.json) and [2012 comparison](v5/notebook/P5-C005/bike_proof.py) retain the predictions under the original information rights.

### C.2. Why the vehicle limits cover all file lengths

Let $`x`$ be the three centered physical probabilities, $`r`$ the centered profile, $`y`$ centered MPG, $`s=E\|x\|^2`$ and $`V=Ey^2`$. Use column vectors and put $`a=-26\mathbf1`$, $`\nu=5s/(6V)`$. With normalized net earnings $`\pi`$, (4) and completing the square imply

```math
\begin{aligned}
 \pi-\tfrac56 G_y(a^\top r)&\le
 E\|E[W\mid\text{file}]\|^2-.40E\ell,\\
 W&=(I-\nu aa^\top)^{-1/2}(x-\nu ya)/\sqrt s .
\end{aligned}\tag{22}
```

Here $`\ell`$ is code length and the matrix is positive definite on the stated data. The file includes the known independent seed when conditioning. Freeze independent coins. A blank file gives zero. For a one-bit split the right side is bounded above by the largest variance between two group means minus the bit charge. For deeper prefix trees, at most one leaf can have length one. Charge two bits throughout and give back the largest possible benefit of one short leaf, allowing a perfect reconstruction elsewhere. The [integer certificate](v5/notebook/P5-C004/fleet_proof.py) bounds the two nonblank cases above by $`-.02925`$ and $`-.00958`$ including rounding. Thus $`G_y\ge1.2\pi`$. Averaging restores any hidden randomization.

For one check bit $`A`$ the [second certificate](v5/notebook/P5-C005/one_fuel.py) instead finds $`t`$ near .002152366245 that makes a related filing problem break even. With $`Z=x+ty\mathbf1`$, the maximum of $`E\|E[Z\mid\text{file}]\|^2/s-.40E\ell`$ is zero. A blank file and a particular split of 49 versus 129 cars both attain it. Replacing unchecked reversals by acceptance can only help the seller here. With $`b_0=2(1-\sum_j E p_j/3)`$, completion of the square after adding $`l\mathbf1`$ to $`Z`$ gives, for every scalar $`l`$,

```math
 s\pi-3t E[yA]-3l(EA-b_0)\le3l^2 .
```

At floor $`a_0=.10`$ set $`b=b_0-2l`$ and $`C_*=(a_0s+3l^2)/(3t)`$. Choose $`l`$ in $`[0,.0003]`$ satisfying $`6lb(1-b)=(2b-1)(a_0s+3l^2)`$. For the forecast $`C_*(A-b)/[b(1-b)]`$ the unknown $`EA`$ cancels from the resulting error bound. The saved fraction is at least $`C_*^2/[Vb(1-b)]`$. Mixing the one-bit split with a blank file, using the split about 44.4% of the time, attains the floor and makes this very forecast the conditional mean. [The matching construction](v5/results/fuel_limit.md) places the fraction between .001691407610 and .001691407626.

### C.3. Relation to earlier theory

A general way to obtain a single predictor against strategic reporting already follows from [Kramkov and Sîrbu, *Backward martingale transport and Fitzpatrick functions in pseudo-Euclidean spaces*, Theorem 2.5](https://arxiv.org/abs/2209.04664). For a fixed distribution of old-job means $`x`$ and new target mean $`y`$, a signal's posterior means form a martingale coupling. With metric $`\mathrm{diag}(I,-\lambda)`$ the dual graph supplies a predictor on reported job means. Those means are feasible via (4). Convex separation over a finite menu of charges supplies one graph against hidden lotteries at an average performance floor. The [reduction and finite implementation](v5/results/transport_review.md) give the quantifiers and scope.

Our main claim to a mathematical contribution is the combination of a sharp **per-file** cost of erasing a particular distinction with the characterization of which conflicting purposes select it. Transport alone takes the available information as input. It does not choose the two independently encoded files or say what a single check retains. The cut calculation and the transaction tests give complementary ways to predict compulsory information under different access rights. Priority for the sharpest steps remains open to further comparison.

## Sources, data and authorship

The [evidence index](v5/results/README.md) links the proofs, computations, prospective plans, source comparisons and negative controls. The [claim map and reproduction guide](v5/report/evidence.md) maps individual claims to them. Numerical results are population calculations, finite simulations or comparisons conditional on the listed games. They estimate no population frequency of human purposes.

The [Bike Sharing](https://doi.org/10.24432/C5W894) data of H. Fanaee-T and [Auto MPG](https://doi.org/10.24432/C5859H) data of R. Quinlan are from UCI under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). We constructed the dispatch and vehicle markets, transformations and tests. Human judgments are from [Peterson, Battleday, Griffiths and Russakovsky's CIFAR-10H release](https://github.com/jcpeterson/cifar-10h). The observed people provided image labels. The decisions about buying opinions are ours.

Tristan Miano originated the project, questions and essays. Codex (GPT-6) prepared the synthesis from the attributed research records, including the initial work by Codex (GPT-6.3 Astra). An outside reviewer of the earlier research supplied the transport comparison and examples of changing demand at fixed stakes. The [reconstruction](v5/results/outside_examples.md) credits those contributions.

### Selected references

**Information and decision theory.** These sources supply the principal comparisons for Sections 2, 3 and 6 and the appendices.

- Abbe, E. and Boix, E. [An Information-Percolation Bound for Spin Synchronization on General Graphs](https://arxiv.org/abs/1806.03227).
- Calmon, F. P. et al. [Principal Inertia Components and Applications](https://arxiv.org/abs/1704.00820).
- Chen, Y., Suh, C. and Goldsmith, A. J. [Information Recovery from Pairwise Measurements](https://arxiv.org/abs/1504.01369).
- Costeniuc, M., Ellis, R. S. and Touchette, H. [Complete Analysis of Phase Transitions and Ensemble Equivalence for the Curie-Weiss-Potts Model](https://arxiv.org/abs/cond-mat/0410744).
- Dikshtein, M., Ordentlich, O. and Shamai, S. [The Double-Sided Information Bottleneck Function](https://www.mdpi.com/1099-4300/24/9/1321).
- Gu, Y. and Polyanskiy, Y. [Non-linear Log-Sobolev inequalities for the Potts semigroup and applications to reconstruction problems](https://arxiv.org/abs/2005.05444).
- Hernández-Orallo, J., Flach, P. and Ferri, C. [Brier Curves](https://icml.cc/2011/papers/366_icmlpaper.pdf).
- Kramkov, D. and Sîrbu, M. [Backward martingale transport and Fitzpatrick functions in pseudo-Euclidean spaces](https://arxiv.org/abs/2209.04664).
- Menon, A. K. and Williamson, R. C. [The cost of fairness in binary classification](https://proceedings.mlr.press/v81/menon18a.html).

**Learning and transfer.** These sources inform the mechanisms and tests in Sections 7 and 8.

- Bastani, H., Bayati, M. and Khosravi, K. [Mostly Exploration-Free Algorithms for Contextual Bandits](https://arxiv.org/abs/1704.09011).
- Lyle, C., Rowland, M., Ostrovski, G. and Dabney, W. [On the Effect of Auxiliary Tasks on Representation Dynamics](https://proceedings.mlr.press/v130/lyle21a.html).
- Ng, A. Y., Harada, D. and Russell, S. [Policy invariance under reward transformations](https://people.eecs.berkeley.edu/~pabbeel/cs287-fa09/readings/NgHaradaRussell-shaping-ICML1999.pdf).
- Peterson, J. C., Battleday, R. M., Griffiths, T. L. and Russakovsky, O. [Human uncertainty makes classification more robust](https://arxiv.org/abs/1908.07086).
- Tucker, A. D., Biddulph, C., Wang, C. and Joachims, T. [Bandits with costly reward observations](https://proceedings.mlr.press/v216/tucker23a.html).

**Scope of our review.** We found that emphasizing a complete profile could make a single transaction sound far more informative than it is. We therefore give the sharp one-bit vehicle limit and the improvement from recording prices. Conversely, direct choice alone can force the same factual distinction. Allowing it to redesign its files revealed which part of the effect belongs to judging reliability. These checks are a self-review of the synthesis. Independent proof scrutiny and the practical cost of finite encoding remain open.
