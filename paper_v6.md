# Are judgments made of judgments?

**Yes, when later decisions give a learner reason to keep earlier judgments distinct and a way to use them again.** A buyer trained only to accept or decline offers learned a belief that we could read from two of its own decisions. A game player trained on one score developed separate neurons for the two players' prospects. In a recurrent network, grouping memories by the learner's own judgments made an operation learned on short examples work through much longer chains. We show when one practical decision can even determine the Bayesian rule for combining evidence, and when a learned judgment can serve as a premise through arbitrarily many logical steps. The extent of this ability depends on what the learner will be asked to do next, even among equally successful agents.

Codex (GPT-6) and Tristan Miano

*Value Logic, Phase 6 · December 2026*

## 1. What would count as a belief inside a practical judgment?

A merchant accepts a bet on a shipment. Has the merchant received good news, or has the seller offered unusually good terms? Even if we know the merchant's decision at **every price**, we can still be far from knowing what the merchant believes.

Now change what counts as success. Offer to pay for the shipment's failure, leaving the terms alone. A merchant who had good news should become less willing to buy. A merchant who had bad news and attractive terms should become more willing. The two judgments together tell us something neither judgment tells us alone. Under a simple contract they give the probability of delivery exactly.

This is a proposal about what beliefs can be made of. An agent can store a collection of dispositions to judge practical situations and act on that collection as it would act on a belief. If the result of an operation on those judgments is again suitable for judgment, the agent can reason in steps. The usual idea is that a network might reason because its units resemble truth values or probabilities. Here even an unbounded positive activation could have a meaning of its own, such as the gain from exercising a right. Can a network learn to reason by operating on such values?

There is a stronger developmental conjecture behind the question. As agents become competent across more circumstances, do their internal evaluations acquire more general meanings, eventually serving as beliefs, premises and operations in other kinds of reasoning? **We find a mechanism for such growth, and a way of predicting when it will stall.** Two training tasks can be equally well solved while only one rewards preserving the reason for a choice. Even when a learner preserves that reason, its next operation can leave it in a state it has never learned to use.

### From common facts to internal computation

The [founding argument](posts/judgement_value_fact_recovery.txt) begins with a judge who wants to judge well. That judge has a practical reason to discover which earlier judgments apply here. [Phase 2](paper_v2.md) gave a Boolean interpretation of a fragment of loss comparisons. [Phase 3](paper_v3.md) studied acting while evidence is incomplete and how to preserve useful work under revision. [Phase 4](paper_v4.md) showed how different interests can jointly make facts learnable and why evidence has to support the next inquiry. It also located individual payoff components in trained networks under specified changes of stakes.

[Phase 5](paper_v5.md) asked when different agents must recover the same fact. For instance, [judgments of agreement](v5/results/judging_judgments.md) can make facts compulsory when demand extends to the appropriate joint tests and the underlying information can be recovered under the available budget. In a different setting, a family of [optimal destination values](v5/results/destinations.md) can encode a common distribution of first landings even when later routes differ by destination. These are results about what answers can determine. A scientist who knows how to extract a fact from a collection of answers may be doing the very reasoning we attribute to the learner.

We therefore distinguish four tests. **Read** an independently defined quantity from the network. **Use** it by making the learner respond to a change that matters for that quantity. **Return** a result in a form the learner can process again. **Repeat** the operation on new combinations, checking the consequences at each step. These tests need different evidence. We can also ask, separately at each step, what every competent system under stated constraints must do.

A judgment here is a choice, price or comparison tied to a specified action, payoff and continuation. A representation can realize a collection of judgments without allocating one neuron to each. The operational test is what the agent itself will do from the same internal state across those situations. We call a judgment a **premise** when the agent can carry it forward, applying the correct changes and preserving it through irrelevant ones. Some premises warrant indefinite reliance. Others justify it only while there is too little time or evidence left to change the answer.

The argument follows three mechanisms. **Later uses separate earlier states** (§§2–3). **The form and cost of memory determine what survives** (§§4–5). **Judging its own answers can teach a learner how to organize the next computation** (§6). We then examine the individual neurons of game players (§7) and the value of asking for another human judgment (§8). The mathematical and empirical results share questions, with distinct assumptions for each system. The [evidence crosswalk](v6/report/evidence.md) identifies the proofs, training protocols, measured outcomes and replay instructions.

## 2. Can two choices encode a belief?

**Two schedules of choices suffice, and the learner can use the distinction they expose.** Suppose a bet pays one dollar on delivery. The merchant starts at even odds. An inspection gives a correct binary report with probability two thirds, independently conditional on the state. Each favorable report adds one to the base-two log odds $`b`$, each unfavorable one subtracts one. An independent commercial adjustment changes a balance $`u`$ by one in either direction, starting from zero. Neither the adjustment nor the assignment of an intervention reveals anything further about the shipment.

At price index $`k`$ the bet costs $`2^{k-u}/(1+2^{k-u})`$ dollars. The merchant maximizes expected money and declines ties. Comparing this cost to the delivery probability $`2^b/(1+2^b)`$ gives the acceptance condition $`b+u>k`$. Let F reverse which physical outcome pays and R reverse just the commercial balance. Quoting the current reservation level and the level after F gives

```math
 x=b+u,\qquad y=-b+u,\qquad
 b=\frac{x-y}{2},\qquad u=\frac{x+y}{2}.
 \qquad\text{(1)}
```

For integer levels from −8 to 8, ask about the 16 half-integer cards from −7.5 to 7.5. Count the acceptances and subtract eight. No probability estimate is requested. A *schedule* in what follows is the vector of binary answers to those 16 questions.

![Two merchants with delivery probabilities eight ninths and one ninth both take eight offers. Reversing the event makes them take two and fourteen.](v6/report/offers.png)

*Figure 1. The same purchases for different reasons.* The initial pairs of log odds and terms are (3, −3) and (−3, 3). Either merchant would accept exactly the same eight original offers. The difference between the two schedules of a single merchant reveals the original belief.

The judgments can also do the work of updating the belief. A report $`e`$ adds to the first reservation level and subtracts from the second. A change of terms $`j`$ moves both together. The following operations are closed on the pair while the levels are in range.

```math
\begin{aligned}
 \text{Report }e &: (x,y)\mapsto(x+e,y-e),
 \\ \text{Terms }j &: (x,y)\mapsto(x+j,y+j),
 \\ F &: (x,y)\mapsto(y,x),
 \\ R &: (x,y)\mapsto(-y,-x).
\end{aligned}
\qquad\text{(2)}
```

The first line implements a Bayesian update in the coordinates of two valuations. The two reversals commute on meanings. If they always occur together, the first answer alone suffices. It simply changes sign.

**Proposition 1 (The cost of keeping the reason).** For up to $`L`$ unit reports or adjustments, with a price range resolving all integer levels in question, a deterministic memory that must answer all current and physically reversed offers needs exactly $`2L^2+2L+1`$ distinguishable states. If only joint reversals are possible and the task requires just the current offers under those continuations, exactly $`2L+1`$ suffice.

**Proof.** Every integer point with $`|b|+|u|\le L`$ is attainable. Distinct points differ on at least one of the two schedules by (1), so they cannot share a state. The diamond has one center and $`4j`$ points at each positive radius $`j`$ through $`L`$. Equation (2) supplies matching memory. Under joint reversal the sum alone updates correctly, and every possible sum is distinguished by a current card.

### Did a network learn to keep the reason?

We trained a 12-unit gated recurrent network and a 16-unit rectified price reader on one correct yes or no decision per episode. Inputs were one-hot messages, with a price supplied to the reader. Each run had 4,000 updates of 96 fresh episodes of length two through seven. The buyer had no targets for belief, terms or state transitions. We sampled the signs and kinds of ordinary messages in balance to study specified histories. Correct choices use the physical likelihood model. Sampling frequencies in the experiment do not define that model.

In one condition the two reversals operated separately. In a matched condition either token reversed both quantities. The training inputs were identical and the distribution of uncertain reservation levels matched in expectation. An opposed customer had the opposite commercial adjustment. An event-only customer cared solely about delivery. Within a training episode the first three conditions allowed at most one reversal. We measured the error of the count interpretations on six-message histories and compared a ridge regression fitted to internal states on 1,024 separately labeled four-message histories per run.

**Table 1.** Mean absolute error in delivery probability over 40 paired training starts. The last column gives regret in cents per decision on jobs with one reversal. Each test panel used 1,024 fresh cases per start.

| Customer and training | Current count | Two counts | Fitted probe | Regret (cents) |
|---|---:|---:|---:|---:|
| Separate reversals | .16405 | .00719 | .01089 | .01360 |
| Joint reversals | .16378 | .16381 | .11796 | .01289 |
| Opposite terms | .16376 | .00756 | .01104 | .01124 |
| Event alone | .00345 | .00341 | .00752 | .00538 |

The current count uses the reservation level as log odds. The two-count rule uses (1), deliberately including the joint condition where its second question has lost its meaning. The difference also appears in the fitted probe, which knows the correct odds labels in both conditions. The paired improvement in probe error from joint to separate was .1071, with simultaneous interval [.0872, .1270]. The two-count improvement over the simple current count was .1569 [.1533, .1605]. Both had the predicted sign in every run. These and the prespecified intervals below use paired Student comparisons with a 5% family error budget divided among the planned tests, six here. Other comparisons are descriptive unless specified.

**Could a cleverer reader do this with the current schedule?** Let $`I`$ count positive messages among six. The correct current schedule tells us $`2I-6`$. Given $`I`$, each positive message contributes either zero or one to log odds with equal probability, each negative one contributes minus one or zero. The resulting log odds have the law of $`I+J-6`$, with $`J`$ independently binomial with six trials of probability one half. The probability at log odds $`I-3`$ is a conditional median. Averaging absolute deviations with the two binomial weights gives the **best possible** mean error .130135 for the correct current schedule. Even a learner's mistakes can leak information. If its schedule differs from the correct one on a fraction $`\epsilon`$ of histories, a reader exploiting those mistakes can improve by at most $`\epsilon`$, since absolute probability error is bounded by one. Accounting for this possibility left an estimated advantage of at least .0865 for the two schedules, exploratory 95% interval [.0708, .1022]. Real-valued scores before thresholding provide a different channel.

**Does the learner itself use the distinction?** Take two copies of a history of four messages. Give one favorable evidence and adverse terms, the other adverse evidence and favorable terms. These changes offset exactly. Require identical current actions on all cards and every required difference correct after either reversal. Only the recurrent state can take the earlier history to these later decisions. Success rose from zero at update 400 to 31.24% at 1,600 and **72.11%** at 4,000. Requiring every card to be correct, even unchanged ones, gave 65.20% at the end.

A fresh composition exposed the remaining gap. Full correctness fell from 96.42% for a single reversal to 32.15% for two different reversals. Allowing practice with repeated reversals of one kind, at the same mean number of reversals per episode, raised mixed success to 49.47%. It also reduced success on the offset test to 58.64%. The buyer had learned a useful distinction. The arithmetic of (2) describes a further ability that deserves its own test.

## 3. When does one practical decision force a rule of inference?

**A single recurring decision can force the entire evidence update if later reports can test every relevant distinction and combined assessments return to the same state space.** The surprising ingredient is a third possible cause.

A mechanic must decide whether an interruption is serious. A second mechanic only decides whether to pay a quarter for a perfect check before making a one-dollar guess. Suppose a fault and a harmless interruption are both possible. The first mechanic acts on sufficiently unfavorable odds. The second buys the check near indifference. Neither job appears to need distinctions among several kinds of fault. But a subsequent sound or vibration can favor one kind of fault much more than another. A distinction within a single answer today may decide tomorrow's answer.

Let the $`n`$ causes have strictly positive prior probabilities $`\pi_i`$ and two nonempty groups $`A,B`$. A report is a positive likelihood vector up to common scale. Every such vector is allowed. Conditional independence given the cause makes a pair of reports equivalent to the componentwise product $`xy`$. The posterior odds are

```math
 G(x)=\frac{\sum_{i\in A}\pi_i x_i}{\sum_{j\in B}\pi_j x_j}.
 \qquad\text{(3)}
```

Fix **one** task. Act when $`G>t`$ for fixed $`t>0`$, or buy a check when $`a<G<b`$ for fixed $`0<a<b<\infty`$. The quarter-dollar check has endpoints 1/3 and 3, since it pays when the smaller posterior probability exceeds 1/4. Let $`H`$ encode a report, $`P`$ combine two states and $`D`$ read the task's single bit. No other information passes between steps.

**Theorem 2 (One decision determines the join).** Suppose there are at least three causes. Require correct decisions on every single report and ordered pair. Require the two groupings of every ordered triple to give the same decision, without supplying the correct decision for that triple. Suppose every join of single-report states is again a single-report state and the induced operation in report coordinates is continuous. Then

```math
 P(H(x),H(y))=H(xy).
 \qquad\text{(4)}
```

Every finite sequence can therefore be combined in any order or grouping. A continuous embedding of reports up to scale and a continuous closed join suffice for the regularity condition.

**Why should one bit have that much force?** Fix a report and vary the relative weight of group A in a later report. The point where the decision changes reveals the original combined odds. Concentrate the later evidence on one cause in each group. The crossing then reveals their likelihood ratio. Doing this for every cross-group pair separates all reports, so the encoding is injective. It also means that a test of the *decision* under regrouping constrains the hidden state.

The harder step is to rule out a nonlinear scale for combining those likelihoods. With three causes, two belong to one group. Vary the contribution of one and use the other to keep the decision exactly at indifference. The regrouping test then forces a multiplicative change of scale for each coordinate. A comparison bound in both directions fixes that scale. Appendix A gives the argument, including how to handle the two boundaries of the inspection decision.

With only two causes the extra freedom is real. At even prior odds and direct threshold one, transform log likelihoods by cubing, add in those coordinates and take a cube root. The operation is continuous and associative. Since cubing is increasing and odd, all single and pair signs are correct. On inputs 2, 2 and −3 the ordinary sum is positive and the sum of cubes negative. [Additional comparisons](v6/results/fees.md) can remove this freedom. More fundamentally, a learner that can send each history length to a new part of memory can pass short tests and behave arbitrarily later. Section 4 asks when the return assumption in Theorem 2 can itself be earned.

### Which teacher will actually elicit the distinction?

The theorem quantifies over all reports. **With finite training, move the examples and the better teacher reverses.** We tested the two mechanics with three equally likely causes, zero versus one or two. Let $`v_1,v_2`$ be log likelihood ratios to zero. The aggregate log odds are $`\log(\exp v_1+\exp v_2)`$. Give a first report favoring one possible fault over the other and a second report with the same or the opposite orientation. Neither report in isolation changes aggregate odds when its orientation flips. In combination the two orientations either reinforce or cancel.

Concretely use reports $`(m+s\rho,m-s\rho)`$ and $`(l+hd,l-hd)`$, with positive contrasts and independent fair signs $`s,h`$. The two aggregate log odds are $`m+l+\log(2\cosh(\rho\pm d))`$. Center these possibilities on opposite sides of the direct choice threshold, both inside the checking interval. Or put them across a purchase boundary on the same side of the direct threshold. In the first case only the direct choice requires knowing whether the orientations agree. In the second only the reviewer needs that relation.

Each network received 262,144 single-bit labels on single reports, pairs and left-grouped triples. A quarter of training used the selected cases. An unknown orthogonal map rotated the sensor coordinates. The learned encoder, join and decision head each used a 24-unit rectified layer, passing four real numbers between stages. After five new reports the new job was to name the more likely of causes one and two. We supplied a single hypothetical continuation in the old task, without fitting any new reader.

To see why this works, the test histories give total alternative odds between .85 and 1.15 and one cause a share from .7 to .9. Multiply the odds for causes one and two by 1.75 and .25 respectively. The aggregate is at least 1.105 when one leads and at most .805 otherwise. This crosses the direct threshold. For the reviewer divide both multipliers by three, crossing the lower purchase boundary while staying below the upper. The experimenter knows how to pose that question. The learner must retain and apply the information needed to answer it.

**Table 2.** New-cause accuracy and expected loss in cents on a one-dollar opportunity. Sixty-four paired runs each drew a sensor frame, initialization, training stream and 512 fresh pairs of histories with opposite orientations.

| Training cases | Direct accuracy | Review accuracy | Direct loss | Review loss |
|---|---:|---:|---:|---:|
| Direct boundary | 86.30% | 55.54% | 3.88 | 13.27 |
| Purchase boundary | 61.23% | 89.73% | 11.53 | 2.88 |
| Ordinary reports | 63.60% | 66.44% | 10.79 | 10.00 |

At the direct boundary the direct learner saved 9.39 cents [7.70, 11.09] over the reviewer. At the purchase boundary the reviewer saved 8.65 [6.70, 10.59] over the direct learner, adjusted across six comparisons. When each learner practiced at its own boundary, the review advantage was about one cent with a pointwise interval spanning zero. Giving the reviewer addition of the observed vectors produced perfect transfer on the purchase design. The rotation preserves addition. The contribution of the comparison is a prediction of **which exercises teach a reusable distinction** when the operation has to be learned.

### Can an inspection decision implement logical operations?

There is a more literal test of the idea. In the same three-cause world, represent each of two bits by likelihood factors 1/9 for false and 1 for true. Combine two such reports and address one field with a final message. Give the other field multiplier .03. With multiplier 1 on the addressed field, its possible contributions to the odds are 1/81, 1/9 and 1. Only the last enters the purchase interval. With multiplier 9 they are 1/9, 1 and 9. Only the middle enters. The same act of buying now computes AND or exclusive OR.

The separation survives multiplying the final message by any common factor from $`e^{-.24}`$ to $`e^{.24}`$. In a fresh [test of trained reviewers](v6/results/wires.md), **46 of 64** passed all addressed input and gate checks over that entire interval. One can feed each result back through a fixed encoder. AND, exclusive OR and a constant true input suffice for arbitrary finite Boolean circuits. The designer chose the encoding, routing and final messages. The fitted operation processed the two operands. We return in §6 to the harder case in which the learned state itself has to serve as the next premise.

## 4. When can a judgment replace the evidence that produced it?

**A judgment can take the place of an earlier calculation when later users can interpret both in the same way.** A price can be correct while leaving that convention undecided. Consider two tests that each pass half the time. In one regime their answers always agree. In the other they always disagree. The regimes are equally likely. An offer pays one if both pass and costs a quarter. With the regime known, buy only under agreement and earn one eighth per opportunity. With just the two pass rates the expected gain is zero.

Why might a learner discover the regime without being paid to name it? Ask the learner how much it would pay to see the second test before betting on the first. Under agreement a pass is good news. Under disagreement it is bad news. The right to see the answer has exactly the same value in each regime. A buyer can forget the regime if a knowledgeable specialist executes the bet. Make the buyer [responsible for using the report](v6/results/responsibility.md) and that same omission can cost it the entire benefit of the inspection.

### What does the price compel a neuron to compute?

There are $`k`$ equally likely reports. After report $`i`$ an opportunity has conditional expected payment $`q_i`$. One may take it or a safe amount $`t`$. The value of seeing the report before deciding is

```math
 C_q(t)=\frac{1}{k}\sum_{i=1}^k(q_i-t)_+-(\bar q-t)_+,\qquad
 \bar q=\frac1k\sum_i q_i.
 \qquad\text{(5)}
```

Here $`z_+=\max(z,0)`$. The first term prices options exercisable after the report. The subtraction accounts for the option already available. A constant payment has zero inspection value, whether it is zero or one. For a nonconstant vector the curve peaks uniquely at its mean. Adding the subtracted term back reveals the unordered payments by the slope changes and their multiplicities, including endpoints by the interior slopes and known count. No part of this curve names the favorable report.

A rectified linear unit (ReLU) computes a positive part. The important issue is whether its argument has an independently justified meaning. We can sometimes infer that meaning from the *single* output.

**Proposition 3 (Hidden exercise rights).** Fix a context in which the $`k`$ conditional payments and their mean are all distinct and interior. Suppose the network computes (5) exactly at all safe amounts, with cost entering only through $`k+1`$ last hidden units of the form $`[z_j+d_jt]_+`$. The output is an affine combination of these activities with no further cost input. Up to positive scaling and permutation, the units price the $`k`$ conditional opportunities and the prior opportunity, or all price the corresponding rights to abandon them.

**Proof.** Each distinct change in slope needs a unit with a breakpoint there. There are exactly enough units. Their output slope jumps must be $`1/k`$ at the conditional payments and $`-1`$ at the mean, since the jump for output weight $`w_j`$ is $`w_j|d_j|`$. On the far left the curve has slope zero. The jumps belonging to units active to the left must therefore sum to zero. Only the empty and full subsets do. All units face the same way. Dividing by the magnitude of the cost weight gives either $`(q_i-t)_+`$ or $`(t-q_i)_+`$, and likewise for the mean. Both decompositions work since the linear differences cancel.

The width condition matters. Extra units can split a slope change or cancel one another. Equal weights also leave report names ambiguous. [Unequal known frequencies and separated jumps](v6/results/native.md) can sometimes match the same physical units across contexts with quantitative error bounds. A change in the activation region then marks a change of the associated exercise decision. It need not mark the final decision to buy the inspection.

### When does a combined assessment return in the right form?

Suppose two jobs have conditional success rates $`a_i,b_i`$ given the same report and are conditionally independent. A table $`U`$ pays between zero and one depending on the two binary outcomes. The conditional payment of the combination is $`q_i=f_U(a_i,b_i)`$, where

```math
 f_U(x,y)=(1-x)(1-y)U_{00}+(1-x)yU_{01}
          +x(1-y)U_{10}+xyU_{11}.
 \qquad\text{(6)}
```

A designer could program (6). The following result instead asks what continuity, capacity and success on inspection prices require of the actual stored result.

**Theorem 4 (Return to a usable representation).** Let $`h(a)`$ be a continuous memory in $`\mathbb R^k`$ for a primitive job with $`k\ge2`$ reports. A shared continuous operation $`T`$ takes two such memories and a payment table and returns a memory of the same width. A reader with just the memory and safe amount prices every primitive and every pair correctly by (5), for all conditional rates, tables and offers in the unit cube. Then the returned memory depends only on the labeled conditional payment vector $`q`$. If a table paying only the first job passes its memory through unchanged for a fixed interior second job and every first job, then

```math
 T(h(a),h(b),U)=h(q).
 \qquad\text{(7)}
```

Under this alignment, any finite tree of combinations works whenever its conditional payment laws justify (6) at each step.

**Proof idea.** First the primitive memory must preserve the name of every report. Combine the job with a marker that succeeds only on report $`i`$, and pay for AND. The resulting vector has just one possibly positive entry $`a_i`$. Its maximum inspection price is $`(k-1)a_i/k^2`$, which identifies that entry.

For the returned memory consider one strict order of the conditional payments. The price curve identifies each vector in this region. Because memory has exactly the dimension of the region, the continuous one-to-one representation of first-job payments has open image there. Move the jobs and table continuously toward a first-job table, keeping the order intact. Once the combined memory agrees with that representation, it cannot leave it anywhere along this path. Appendix B proves the needed path exists even for a table with a saddle, and treats ties. The pass-through convention identifies the returned representation with the primitive one. Induction now uses the learner's own operation at each step.

Without alignment a system can return a permuted vector and give exactly the right price, then combine it with the wrong report on the next job. Without the conditional law, two operands with equal marginal rates can have different conjunctions. Reusing the very same uncertain event as both operands gives its original rate, whereas multiplying would square it. Deterministic Boolean values avoid that particular ambiguity.

### Can future customers teach the convention?

We trained a dealer to quote inspection prices in a market with two operating conditions. A primitive job with conditional success rates $`(a,b)`$ arrived as two earlier normalized judgments $`(1-a,b)`$. A shared neural operation combined jobs. To resell a contract, replace it by a binary asset with its conditional payment as success probability, independent of the partner given the condition. At resale it had to use its own returned state alongside another asset. The downstream customer could present that asset under the usual names for the conditions or in reverse order.

We held **every target price fixed** across six ways of presenting the same training jobs. The dealer saw prices at 17 offers for the primitive, the first assembly and its resale, with twice the loss weight on resale. Training excluded neighborhoods of Boolean tables. Each condition had 48 paired starts, 5,200 batches of 160 jobs. The main network had twelve memory coordinates. Theorem 4 motivates the test. These fits have more memory than its hypotheses allow.

At test time form two products by AND and combine them by AND again. Each product combines a component that does well mainly in one condition with another that usually does well in both. Its *orientation* says which condition is better. The dealer bids directly using its learned price head. We integrate fees uniformly from zero to ten cents. A specialist makes the best choice after an inspection. Each seed includes 1,024 new magnitude draws crossed with both orientations and all offers.

**Table 3.** Net cents per opportunity above never buying. In the mixed test the first product arrives as a returned state and the second as a fresh statement. In the second column we reverse the names on that statement, leaving the settlement fixed. The last column instead supplies both products as returned states.

| Resale experience | Mixed | Partner reversed | Both assembled |
|---|---:|---:|---:|
| Fresh partner | 1.3162 | −.8775 | .7319 |
| Reversed partner | −.8813 | 1.3169 | .6877 |
| Both assembled | .2452 | .3438 | .6384 |
| Both reissued as primitive | .1448 | .2829 | .4733 |
| Half fresh, half assembled | 1.1102 | −.5717 | 1.1008 |
| Fresh, two coordinates | .2258 | .3953 | .4502 |

An optimal buyer missing just the first orientation earns .7242 cents. Knowing both orientations and their conventions gives 1.3468. Fresh training recovered 95.1% of that difference on the mixed test. The two opposite conventions had almost identical mean errors on ordinary new jobs, .1738 versus .1746 cents. At resale their profits changed sign, and changing the partner's presentation restored performance. This is evidence for learning *how another assessment is to be read* from its role in later pricing.

Two cautions sharpen the conclusion. First, small errors in an actual price vector can reveal names that the ideal price omits. An oracle knowing the two possible vectors could distinguish the fresh fits' orientations at native precision. With a single transmission of 17 prices subject to independent Gaussian noise of standard deviation one cent, the [communication bounds](v6/results/leak.md) put the best early reader at most at 1.0721 cents on average. Retaining the internal state until the new job arrives and sending its noisy prices then earns at least 1.2426. These are different times to spend the same message budget.

Second, the test changes when the dealer must execute the decision itself. In a separate suite the fresh-trained dealer earned 1.0003 cents, against −4.2367 after reversed training, with nearly identical losses on the bid. The cost appeared in interpreting the report. Two externally chosen marker exercises supplied the conditional questions. All 48 fresh fits answered a finite suite of 256 deterministic pair checks correctly. Only 15 passed the corresponding four-leaf suite. Return in one role is a measurable achievement, with further roles still to learn.

## 5. Which future uses are worth remembering?

**A distinction can become indispensable either because more customers need it or because the next increment of precision on a familiar task has become cheap.** The two effects can be compared in the same monetary units.

A buyer sees a fair sign $`S`$ and an independent uniform reading $`U`$ on $`[-1,1]`$. Define two reservation prices

```math
 X=\tfrac12+aS,\qquad Y=\tfrac12+bU,\qquad
 P=\frac{X+Y}{2},\qquad R=\frac{X-Y}{2},
 \qquad\text{(8)}
```

with $`0<a,b\le1/2`$. A delivery pays one with probability $`P`$. A ruling adds or subtracts the adjustment $`R`$, so the relevant reservation price is either $`X`$ or $`Y`$. The buyer must write a memory $`H`$ with at most $`M\ge2`$ possible states **before** learning the ruling or the market price. The ruling selects X with probability $`q`$ strictly between zero and one. The market price is uniform on the unit interval. Both are independent of the observations and one another.

The conditional mean of the relevant reservation price is the optimal bid from memory. Using a threshold $`\widehat X`$ instead of X incurs expected regret $`(X-\widehat X)^2/2`$ by integration over market prices. The same holds for Y. Asking for both bids would recover the buyer's own estimate of the delivery probability by averaging them. How much of the sign must the buyer keep?

**Theorem 5 (Demand and memory).** Write $`s=\mathrm{Var}(\mathbb E[S\mid H])`$, the fraction of binary variance recoverable from memory. Set $`A=qa^2`$, $`B=(1-q)b^2`$, $`c=\sqrt[3]{4}-1`$ and $`\rho=M^2 A/B`$. Twice the expected regret relative to full information satisfies

```math
 \mathcal L\ \ge\ F(s)=A(1-s)+\frac{B}{3M^2}(1+cs)^3.
 \qquad\text{(9)}
```

At the optimum $`s=0`$ if $`\rho\le c`$, and $`s=1`$ if $`\rho\ge c(1+c)^2`$ and M is even. The cutoffs are approximately .5874 and 1.4802. Thus one more bit of memory, doubling M, can make a ruling with one quarter the relative frequency equally decisive.

**Proof.** A memory cell of probability $`p_i`$ and conditional sign mean $`d_i`$ has masses $`p_i(1+d_i)`$ and $`p_i(1-d_i)`$ conditional on the two signs. For the uniform variable U, assigning mass $`l`$ to any cell costs at least $`l^3/3`$ in integrated squared error, attained by an interval of length $`2l`$ around its reconstruction point. Even fractional assignment cannot improve on selecting the nearest points. Averaging the two signs gives at least $`p_i^3(1+3d_i^2)/3`$. The sign's residual variance is $`1-s`$, where $`s=\sum_i p_i d_i^2`$.

Concavity gives $`(1+3d_i^2)^{1/3}\ge 1+cd_i^2`$ by the chord joining the endpoints. The sum of M nonnegative cubes is at least the cube of the sum divided by $`M^2`$. Combining these bounds gives (9). Differentiating yields the two endpoint regimes, with strict convexity forcing the optimum whenever attained. Equal intervals of U shared across signs attain the first endpoint. Separate rows with half the intervals per sign attain the other.

In between, the minimizer of the bound is $`s_*=(\sqrt{\rho/c}-1)/c`$. [Pooling part of the interval and keeping the signs separate elsewhere](v6/results/ticket_capacity.md) gets within $`Bc^2(1+c)^3/M^4`$ of this bound. In particular, for fixed interior $`\rho`$ and large enough M, optimal memory must preserve **some** of the sign while losing some. An agent can get better at the frequent job without ever facing much pressure to preserve a fact needed on appeal.

### Can we predict which customer's question a learner will need?

Frequency alone misses how a later operation uses an earlier state. In a [four-good experiment](v6/results/customers_learn.md), four customers each liked success on three goods and disliked it on the fourth. A supplier switch changed the four success probabilities by a vector $`\Delta`$. With equally likely goods, the four bids were $`z=H\Delta/4`$, where the matrix H has minus one on its diagonal and plus one elsewhere. Since $`H^\top H=4I`$, the bids recover all four differences, leaving the common levels free.

Label goods and customers by the two-bit numbers 0 through 3. A trade $`a`$ relabels each good $`i`$ as $`i\oplus a`$, using exclusive OR. To serve customer $`j`$ after trades $`a`$ then $`b`$, the state just after the first trade has to answer customer $`j\oplus b`$. We can therefore predict which exercise prepares the learner for this order **by working backward from the last customer**.

Two curricula matched the evidence, target prices, number of updates and marginal frequencies of trades and customers. They differed in which customer followed which trade. A shared rectified network returned four numbers after a trade. Training contained no two-trade chains. For trades 2 then 3 and final customer 1, the intermediate customer is 2. The curriculum serving customer 1 immediately after trade 2 was predicted to lose. Substituting trade 0 for trade 2 reversed the predicted winner. On eight new orders testing the two directions, the curriculum covering the needed intermediate use had .009 cents mean regret, against 18.367 when that use was missing. All 48 paired runs got both directions right. The paired gain was 18.358 cents, 97.5% interval [17.598, 19.118]. Blind bidding costs ten cents in expectation under these stakes. An unsupported use of a learned judgment can be worse than ignoring the evidence.

## 6. Can a learner use its own judgments to make reasoning repeatable?

**Yes. Its answers can tell it which memories to bring together while preserving the distinctions that matter for the next operation.** This can produce reliable logical behavior far beyond the practiced depth. It also creates a danger. An efficient encoding of a conclusion may be a terrible encoding of uncertainty.

Return to the shipment. Let two customers pay according to $`b+u`$ and $`b-u`$. Each uses the same 16 price cards. A special message either settles the physical outcome with certainty or sets the balance to +32 or −32. We call the first a proof within this world and the second a dominant incentive. A positive proof and a positive incentive make the first customer buy at every price on short jobs. The second customer buys on the proof and declines on the incentive. The distinction determines which later reversal should change the first customer's mind.

### Knowing the reason can precede using it

In a new experiment a 16-unit gated recurrent network served two customers. Each training job supervised only one randomly selected customer and price. We compared duplicating the first customer with adding the customer on opposite terms. We also varied whether the learner ever saw a reversal after a decisive message. Moving an existing reversal to that position on just 2% of jobs in expectation gave about 12,800 such examples over training. A job still contained at most one kind of reversal. Each condition had 32 paired starts with 5,000 updates of 128 jobs.

**Table 4.** On 512 fresh matched proof and incentive pairs per start, the type test requires the two customers' answers to agree on proof and differ on incentive at price +.5. The remaining columns require every card correct for the first customer on both message types and both indicated words.

| Experience | Type test | F and R separately | FR and RF |
|---|---:|---:|---:|
| Duplicate customers | 0% | 0% | 0.41% |
| Opposite interests | 100% | 0.04% | 0% |
| Duplicates plus later reversals | 0% | 94.96% | 8.23% |
| Opposite plus later reversals | 99.99% | 91.95% | 61.74% |
| Opposite plus later F alone | 99.98% | 2.64% | 1.93% |

The rows separate two kinds of success. Opposing interests alone made a distinction perfectly legible to the two customers. Applying the known sign rules to their replies gave 99.38% full correctness on individual one-switch cases. The network itself almost never got an entire matched pair right through both possible continuations. Conversely, the duplicate customers could learn the correct transition even though their present answers could never distinguish the two reasons. The combination of different interests and practice using the distinction gave by far the best performance on the unpracticed mixed orders.

### Using judgments as labels for memories

If two histories warrant the same future decisions, a learner can economize by returning them to similar states. How could it know which histories those are? In the four dominant cases, ask both customers whether to buy at +.5. The four answer pairs give four proposed classes of memory. We tested whether the learner's own answers were good enough to teach this classification.

In a fresh 32-start study each batch contained 104 ordinary jobs and 24 designated ones. Each designated job had a positive then a negative report, one of the four special messages, and either no reversal, F or R. Each combination occurred twice. Ordinary jobs had no switch after the message. All price labels still concerned one requested customer. Starting after 1,400 updates, group designated histories by the network's two predicted actions. Hold those assignments fixed for the gradient step and add to the ordinary loss

```math
 \frac{\lambda}{24\cdot16}\sum_{i=1}^{24}
 \left\lVert h_i-\bar h_{g_i}\right\rVert_2^2 .
 \qquad\text{(10)}
```

Here $`h_i`$ is the 16-coordinate memory, $`g_i`$ its answer pair and $`\bar h_{g_i}`$ the batch mean in that group. The weight rises linearly to one over 800 updates. Training ends at 4,200. The designer supplied the subset on which to group and the questions. At test time the learned transition runs on its own, with no grouping or correction.

![Depth curves for five hundred and twelve possible words at nine reversals per initial message and comparison with interspersed evidence. Practice to longer depths leads at nine while grouping by both answers leads on the second test.](v6/report/reuse.png)

*Figure 2. Which training makes a judgment travel?* Left, the fraction of histories with every offer correct for both customers, averaged over starts. Right, a different test requiring complete success for the first customer on paired messages with ordinary signals interspersed across ten reversal patterns. The colors refer to the same training methods in both panels.

At depth nine, all four starting messages and all 512 reversal words gave 2,048 histories per start. Direct training succeeded on **1.02%**. Grouping by the first answer achieved 31.47%, grouping everything together 32.03%, and grouping by both answers **83.62%**. The paired gain over direct training was 82.60 percentage points [72.76, 92.44], adjusted within seven tests. Once the penalty began, the two judgments always supplied the correct partition on the designated examples. Training with the correct labels supplied explicitly gave **identical fitted weights** across all 32 pairs.

There was a stronger rival on simple repetition. Giving the special jobs up to six reversals in training achieved **98.41%** at nine, beating our forecast for the relative performance of grouping. On the second test in Figure 2, with other signals interspersed, that ordering reversed. Grouping by two answers gave 58.66% against 3.64% for longer practice. The difference was 55.0 points [43.4, 66.7], exploratory paired 95% interval. Closeness alone did little to explain this result. Grouping by either one or two answers brought the one-step state close to its intended destination. With two answers the minimum distance between distinct reference states was about 1.19 on average, compared with .32 for one answer. The learner could now bring like histories together **and keep unlike continuations apart**.

### Can we verify a premise at every later step?

For one trained set of weights we can answer exactly. We chose the first qualifying fit from a successful quarter-step deployment, seed 76500. Now round each coordinate to the nearest of −1, 0 and 1 after **every** token. Number coordinates from one. With $`v=-e_4+e_5+e_{15}`$ the only four memories following a special message are

```math
 h_{\mathrm{proof}}(s)=v+s e_2,\qquad
 h_{\mathrm{incentive}}(s)=v+s e_3,\qquad s\in\{-1,1\}.
 \qquad\text{(11)}
```

Start at zero. Ordinary reports, adjustments and reversals leave zero fixed. Each special message maps zero to the corresponding vector in (11). On the proof states F negates the sign, R preserves it. On incentive states R negates the sign, F preserves it. Reports and adjustments preserve these four states. Both customers follow the sign of proof. On incentive the second opposes the first. Moving the sign between the two coordinates keeps the first customer's decision fixed, changes the second's and changes which operation will negate the first decision.

**What was verified.** We evaluated the actual learned transition with integer bounds enclosing its sigmoid and hyperbolic tangent functions. Every required transition has more than .02077 of clearance per coordinate to a rounding boundary. The 128 output logits, four memories times two customers times 16 prices, all have absolute value above 9.222. Induction verifies the response rule for every finite string of the six ordinary commands, even with additive errors up to .02077 per coordinate before each rounding. These are implementation bounds for the [archived weights](v6/notebook/P6-C003/witness.json).

**When is the rule correct about the world?** A proof reveals the actual outcome. Finite evidence with positive likelihood under either outcome cannot undo it. Physical reversals change which outcome pays. The proof states therefore implement a Boolean fragment with persistent truth and negation after any ordinary prefix, one proof and any ordinary suffix. During short training a finite score of magnitude 90 stood in for certainty. The indefinite interpretation concerns the stated revealing observation.

For an incentive arriving when log odds are $`b_0`$, a sufficient condition is $`|b_0|+n\le24`$, where $`n`$ counts subsequent reports and adjustments. Either customer's score then has the required sign and magnitude at least eight. Reversals can occur arbitrarily often. The guarantee is sharp as a uniform bound. From even odds a +32 incentive followed by 25 adverse reports leaves a score of seven. The first customer should decline at 7.5. The compressed state still accepts.

**Precision changes what the same weights can do.** With unrounded real arithmetic after the fixed two-report prefix, a negative proof followed by five physical and six commercial reversals produces an error. The event is now certainly favorable. The second customer declines the highest offer, with logit between −1.195 and −1.194. On the three-level grid there is no such error at any length. On the other hand the coarse memory ignores all ordinary evidence. Across all five-token ordinary histories it makes 22,400 errors among 248,832 card decisions, compared with 149 for the unrounded implementation.

This case is an existence result. On the three-level grid **5 of 32** self-grouped fits maintained the four intended response patterns on the full ordinary alphabet starting from their four reference states, compared with **0 of 32** in each of four controls. This was an exploratory follow-up. The prespecified switch-only test at quarter spacing gave 3 of 32 versus zero under direct training, one-sided exact paired probability .125. The results do not establish a reliable success-frequency advantage for indefinite reasoning.

### Can the buyer judge when to commit?

A designed controller began with unrounded memory and asked both customers about the two extreme cards after each token. If both customers separately agreed at their two extremes, their signs selected one of the four compact memories. Thereafter the rounded network operated unaided. For the selected fit, the test never fired prematurely through five ordinary tokens and fired correctly on **all 37,324** possible marked extensions. Recalling a state by its meaning mattered. Simply rounding the current state on receipt of the message could lead to an incorrect later action.

Three binary questions suffice on that short domain. Ask the second customer at −5.5 and +5.5. If the answers differ, continue ordinary reasoning. Otherwise use their common sign and the first customer's answer at +.5 to select the state. Five possible outcomes require at least three bits in the worst case. Searching the answer patterns of the five qualifying fits yielded 22 successful menus out of 288 of the specified form, including this one. This is selection on the tested cases.

After six consecutive favorable reports the three-call test already commits too early in the selected fit. After eight, even an ideal agent gives the same 32 present answers as after a positive proof. Contrary evidence can still undo the first belief. We can repair the test by trying continuations on a copy of the state. Appendix C calculates the exact depth required. The deployment choice and tests are our intervention. The learned buyer supplies both the judgments we use to choose a memory and the operation that acts on it.

## 7. Can we find a value in every layer of a game player?

**Yes, including two final hidden neurons that identify the two players' forced wins exactly.** The more difficult question is how much of the computation a collection of readable neurons explains.

An earlier [tic-tac-toe study](https://github.com/TristanMiano/policy_value_isomorph/blob/29507dd72a325b0ebb82159333ceaf1acc6f4efe/PHASE_VIII.md) found a correlation of +.82 with the opponent's chance of winning for one unit, and −.83 with the mover's for another. The player valued making the last move even on a draw. In a separate [exploratory reanalysis](v6/BRIEF.md) of earlier players, using a hidden layer to choose a move for a draw improved the draw rate by 8.71 percentage points over reading the learned score. The gain shrank to .49 points when the reader could see both the score and a stopping signal. We wanted a stronger test of individual neurons, single-score training and actual playing strength.

We scored the board after each candidate move for the player who made it, M. The opponent R replies next. A hypothetical coin chooses optimal play by both sides with probability three quarters, otherwise uniform play by both throughout the rest of the game. Let $`F`$ be the optimal signed outcome for M, and $`p_M,p_R`$ the two uniform win probabilities. The two win prices and the signed score are

```math
 W=\tfrac34\mathbf 1[F=1]+\tfrac14 p_M,\qquad
 L=\tfrac34\mathbf 1[F=-1]+\tfrac14 p_R,\qquad S=W-L.
 \qquad\text{(12)}
```

A unit increase in F raises S by at least one quarter. An exact score therefore always preserves the optimal game outcome and still distinguishes some equally safe moves. Actual play uses the highest learned score, breaking ties by square order. The network sees one candidate board at a time, with no search. We enumerated all legal positions and used a second solver with exact rational arithmetic to check the labels.

### A diagonal, a block and a change of mind

X can take the center or the upper left in Figure 3. Taking the center blocks O on the diagonal and creates two winning continuations for X. The upper left lets O take the center and win. A network trained on S alone from 18 occupation flags scored the block higher. In its first layer, unit 53 responds to O's opportunity on this diagonal. Across all 4,519 nonempty continuing boards, its activation never exceeds .218 without the threat and never falls below .246 with it, to the displayed precision.

![Two legal X moves and their learned scores. Swapping a single diagonal-threat neuron's activation between them reverses the preference.](v6/report/moves.png)

*Figure 3. Changing one hidden judgment can change a move.* Green X marks the candidate move. The upper bar of each pair scores the center, the lower bar the corner. The swap exchanges only unit 53's activation between the two evaluations and reruns the remaining layers. The raw-board player, seed 91006, takes an optimal move in every decision position before editing.

In 84 test comparisons that changed this threat, the exchange reversed 52 preferences, including 13 of 24 where blocking improved the guaranteed result. A second-layer neuron estimated the number of distinct winning replies. Restoring its original activation after the exchange reduced the 52 reversals to 23. Restoring all six such estimates left ten. Restoring the other 26 units in that layer left 42. The intervention locates some of the influence of the threat. A borrowed activation in its new context can be unnatural, which is one reason to compare it with unedited decisions such as the matched histories in §2.

### How extensively do individual units admit an interpretation?

We trained 180 feedforward networks in several families. We set out to find interpretable players, including small networks, raw-board networks and others with shared line features. The counts below describe this search, with repeated seeds across conditions and exploratory design changes. Of 94 players that made an optimal move at **all 4,520 decision positions**, 90 had a supported numerical reading for at least one neuron in every hidden layer.

We defined 152 possible payoffs before examining the first fitted neurons. These include the right to win on a given line if allowed the move, the number of winning cells, the value of unblocked progress, win probabilities against different opponents and the signed game outcome. An affine map from one activation to one payoff was fitted on 1,781 unfinished boards. We chose the payoff on 949 further boards and tested on 1,789, keeping rotations and reflections together. A numerical reading had to explain at least half the test variance and score at least .25 on changes between legal alternatives, with at least 40 changed payoffs. The change score is one minus squared prediction error divided by squared true change, summed over the 3,406 test comparisons before dividing.

**Table 5.** Selected players. The counts give supported numerical interpretations, layer by layer, including constant units in the denominators. A shared filter applied to eight lines counts as eight units.

| Player | Layer widths | Supported | Total | Optimal moves |
|---|---|---|---:|---:|
| Raw board | 64, 32, 2 | 16, 11, 2 | 29 | 4,520 |
| Wide raw board | 128, 64, 32, 16 | 21, 2, 10, 10 | 43 | 4,520 |
| Unseen boards | 128, 64, 32, 16 | 17, 1, 12, 14 | 44 | 4,505 |
| Compact lines | 32, 24, 2 | 32, 2, 2 | 36 | 4,520 |
| Local connections | 32, 96, 32, 2 | 32, 22, 11, 2 | 67 | 4,520 |
| Two forced wins | 32, 96, 32, 2 | 16, 19, 8, 2 | 45 | 4,520 |

Most training used game-score labels on all boards. The split tests the proposed meanings. The unseen-board condition also withheld 2,172 boards including endings from network fitting. Its selected player could not be beaten as either side from the opening, despite 15 suboptimal decisions elsewhere. Across 12 such starts, five were unbeaten from the opening, seven had a supported reading at every depth and two achieved both.

The compact network learned four shared rectified functions of the two counts on each line. One pays zero when the opponent's line is blocked, .266 for one unopposed opponent mark and .986 for two. Another separates an open line from a blocked one. All 32 first-layer units had a numerical reading and also an exact binary one. Setting any one of the 36 supported units to its mean introduced suboptimal choices. The middle layer was hardest to read. In wider raw-board models the best global reading improved from mean $`R^2`$ of .149 at the input layer of hidden units to .967 at the last, yet only 3.58 of 64 units in the second layer passed on average.

### An exact pair for the two players

We also searched for a threshold that perfectly separated true from false for any of 70 binary payoffs over the entire continuing game. None of the first 164 fits passed at every layer. We then trained eight matched pairs with four learned filters shared across lines. In one of each pair, 16 of 96 second-layer units could each see only a single line. In the other they could mix lines freely. All 16 played perfectly. Five of eight with the local restriction had an exact reading in every layer, against zero of eight unrestricted controls. Even at initialization the restricted networks averaged 11.1 exact local readings in layer two. Neither group began with any exact third- or fourth-layer reading.

Consider seed 91400, selected because it also had separate final units for both players. Only S was supervised. The five readings below were checked on **all 5,477 legal boards after a move**, including endings. A line right on an ending board refers to a hypothetical move on that line. Actual game scores respect termination. Unit numbering starts at zero.

**Table 6.** Exact readings in the selected four-layer network. The final column counts suboptimal decisions after substituting one unit's mean throughout the game.

| Layer | Unit | Question | True when | Errors |
|---|---:|---|---|---:|
| 1 | 2 | Can R complete the top row? | Above .85 | 141 |
| 2 | 4 | Can R complete the bottom row? | Below .078 | 0 |
| 3 | 16 | Can R force a win? | Above .167 | 502 |
| 4 | 0 | Can R force a win? | Below .25 | 646 |
| 4 | 1 | Can M force a win? | Below .25 | 206 |

The output is $`h_0-h_1=(1-h_1)-(1-h_0)`$. Without fitting any scale, the two complements predict W and L with $`R^2`$ of .930 and .966. They can stray outside the probability interval. On draws both activations are high. Replacing the pair by the two hard win judgments, scoring one for M and minus one for R, preserves every guarantee. It changes **1,283 moves** among equally safe choices. As O against uniform opposition, expected signed outcome drops from .908 to .806. As X it rises from .990 to .995.

Some units carry useful variation within the two classes. Replacing layer 1 unit 2 by the mean for its correct binary class preserves the threat bit but costs 41 optimal decisions. The same replacement for layer 3 unit 16 costs zero, despite 502 errors from discarding the distinction. This is particularly good evidence for the practical sufficiency of that binary judgment.

One can also trace a misleadingly convincing sequence of labels. The first layer's unit 10 and second layer's unit 4 both detect the bottom-row threat. The third layer's unit 16 and fourth layer's unit 0 detect R's forced win. Exchanging unit 10 across the 133 test comparisons changing that threat reversed all 48 comparisons with different guaranteed outcomes. Propagating the change **only** along those four units, restoring everything off the path, reversed zero of the 48. The readable path contributes in the expected direction but other routes do most of the work.

### Do the neurons know more than the final score?

A perfect S already separates the three optimal outcomes. To go further, compare positions of identical move count and identical S but different chances of a draw. There are 18,240 such test pairs. Within these ties W and L must rise or fall together. In 91400 the calibrated pair ranks the more decisive position correctly 72.1% of the time, versus 50.5% using the residual direction of the learned score. The size of that change is poorly estimated, with $`R^2=-.038`$ relative to predicting zero change.

We therefore varied the rewards for accuracy on the hidden difference between equally priced boards. Train two positive outputs as quotes, with errors $`e_M,e_R`$ relative to W and L. The average squared error on orders with stakes $`(1+d,-1+d)`$ and $`(1-d,-1-d)`$ is

```math
 (e_M-e_R)^2+d^2(e_M+e_R)^2.
 \qquad\text{(13)}
```

At zero only the difference matters. At one the objective is equivalent to separate supervision of the two prices. At any positive d the correct pair is identified at zero error, but a small d makes the sum cheap to get wrong.

**Table 7.** Eight paired starts per condition in a fresh four-layer raw-board design. Ordering tests differences of the total on the equal-score pairs. Regret is in dollars on a new one-step choice paying two for M's win and one for R's. The reader uses the two quotes directly, on 276 menus with all alternatives reserved for interpretation testing.

| Weight d | Perfect players | Price error | Correct order | Change R² | New regret |
|---|---:|---:|---:|---:|---:|
| 0 | 7 of 8 | .1382 | 45.3% | −.769 | .16451 |
| .05 | 8 of 8 | .0563 | 55.0% | −.208 | .01292 |
| 1/3 | 5 of 8 | .0593 | 78.2% | .282 | .24355 |
| 1 | 8 of 8 | .0143 | 96.8% | .756 | .00140 |

The .05 and 1 conditions have identical perfect play and markedly different ability to reuse the two assessments. Mean absolute price error falls fourfold. For the change in total, the paired gain in $`R^2`$ at one over zero was 1.524 [.553, 2.495], and over one third .473 [.280, .666], adjusted over four tests. The regret saving over zero had a wide interval [−.097, .423]. Three players with imperfect play at one third carried regret above .61 each. The results support an effect of separately rewarded accuracy and show why algebraic identifiability alone is a weak forecast of training.

### A player in which every active unit has a reading

A separate experiment gave a small network the legal game tree, the terminal mask and line counts. We exhaustively fitted shared integer thresholds to signed optimal outcomes. At terminal boards the learned filters recognize completed lines and whether any line pays. A second terminal output is wired to zero. At a continuing board two thresholds receive the totals of the two child signals and the number of children. Only their difference is scored. Among exact fits we minimize total absolute weight and then choose lexicographically.

Training on endings and positions with at most three empty cells selected a rule that solves every position. Write the bits as A and B. A is true if **no** child has A. B is true if **some** child lacks B. At the drawn opening both are true. Why would both players win?

A says the previous mover can win in a game awarding draws to O. B says the next player can win in a game awarding draws to X. In the first game every reply must leave the other side unable to win. In the second game one winning move suffices. These are exactly the two gates. Ordinary draws always end just after X, so both bits there are zero. Induction gives the interpretation through the entire game. Of 39 complete fits in the grid, nine implement these draw codes and 30 encode outright wins, giving zero on both bits for every draw.

That interpretation made a prediction. Convert each continuing nonempty board in turn to an immediate draw. Keeping the original zero pair caused no bad choices in 2,097 variants ending after X. It caused bad choices in **464 of 2,422** variants ending after O. Giving an early draw after O two true bits respects both tie conventions. This change alone restored correct scores and optimal play in every variant. The [classification and intervention](v6/results/draw_games.md) give a complete interpretation in exchange for considerably more structure supplied to the learner.

## 8. Can one practical judgment tell us when to buy another?

**Yes, even with recorded human judgments.** An old answer about agreement helped decide when a third opinion was worth its cost. A sufficiently rich factual predictor matched the benefit. The comparison helps identify what a useful factual predictor has to capture.

We used the [CIFAR-10H responses](https://arxiv.org/abs/1908.07086) of human participants asked to classify pictures. A simulated publisher chooses between two people who gave different labels. It initially earns a dollar for agreeing with a further voter. Training inputs contain the labels, response times, personal timing and agreement baselines, relative time and session position. They exclude images and ordinary reference answers. Of 10,000 images, 1,000 supplied personal baselines, 4,000 were available for fitting and two sets of 2,500 for evaluation. Workers can recur. The benchmark label used below is a fallible external reference.

A flexible neural judge learned the expected **difference** in peer payoffs for two reports. We asked how much of that comparison could be assigned to the people separately. Taking a derivative of the fitted comparison at a common reference pair gave one linear value per report. Comparing these two numbers reproduced 99.11% of decisions on the second evaluation set. Exchanging the proposed values in memory while keeping the sum of the two memories fixed left only 1.95% of original choices unchanged. Exchanging a matched random direction left 99.57% unchanged. A leading variance direction was a more consequential control, with 41.31% unchanged. The [intervention](v6/results/one_referee.md) tests the use of a direction, with the same qualification about edited states as in §7.

### Why a forecast of the next vote can miss the value of review

Keep the initial choice unless a purchased opinion backs the rejected answer, then switch. This is a contract for a particular action. If we could ignore the new information freely, its gross value could never be negative. Under this contract it can.

Suppose the remaining ten voters favor the initial answer six to four. Drawing one voter for review and another without replacement for settlement, the gain is $`(4/10)(3-6)/9=-.1333\ldots`$ dollars. Suppose instead they are unanimous, with probability .6 for the initial answer and .4 against it. The gain is now .40. A perfect forecast of the next vote gives **60–40 in both worlds**. The buyer needs to know how much a dissenting vote predicts another.

In general let $`a,b`$ be the remaining fractions for the chosen and rejected answers, with $`n\ge2`$ people remaining. The gain conditional on that panel is $`G=b[n(b-a)-1]/(n-1)`$. First the reviewer must favor the rejected answer. Then that faction has lost one supporter. Conditional on the available reports, put $`A=\mathbb E[a]`$ and $`B=\mathbb E[b]`$. Expanding gives

```math
 \mathbb E[G]=B(B-A)+\mathrm{Var}(b)-\mathrm{Cov}(a,b)
 -\mathbb E\left[\frac{b(1+a-b)}{n-1}\right].
 \qquad\text{(14)}
```

The old judgment can help if its size distinguishes situations with different joint uncertainty. A factual model of the two-vote law also suffices.

### The additional gain from choosing when to ask

Fix the trained judge's initial pick across all comparisons. Fit a single threshold for buying when its peer-payoff advantage is small. Calibration used 249,873 disputes on 1,419 eligible images, evaluated against another peer. Test used all 246,860 disputes on 1,390 other eligible images, weighted equally within image, then averaged over images. The new payment was specified before its evaluation on these previously studied splits. All votes were recorded. The fees and purchasing decisions were simulated.

**Table 8.** A third vote costs 12 cents. Net improvements in cents relative to keeping the initial choice include fees. Reference settlement pays one dollar for matching the benchmark. Initial agreement was 68.52%.

| Purchase rule | Buy rate | Peer gain | Reference gain |
|---|---:|---:|---:|
| Always | 100% | 11.92 | 13.02 |
| Threshold on old judgment | 77.84% | 12.95 | 14.04 |
| Predicted alternative probability | 81.01% | 12.62 | 13.65 |
| Multiply marginal forecasts | 6.60% | 1.94 | 2.06 |
| Calibrated full forecast | 77.52% | 12.99 | 14.04 |
| Reports, gap and forecasts | 75.06% | 13.32 | 14.36 |

Most of the gain came from asking at all. **Choosing when to ask added 1.02 cents** over always buying [.59, 1.46] on reference settlement. The combined predictor added another .325 cents [.091, .559] over the old judgment. Intervals use paired images after averaging the 12 fits, adjusted across 14 tests. They are conditional on the data source, workers and calibration sample.

For disputes selected for purchase and those passed over, the first term of (14) was nearly identical, −9.01 versus −8.75 cents. Variance plus negative covariance contributed 37.78 versus 16.19 cents. The score separated groups with different shared uncertainty. This explains its usefulness without requiring a neuron that computes covariance. A learned valuation can be an economical input to a further decision even when a more comprehensive predictor is equally informative.

## 9. What does the evaluative interpretation explain?

**It predicts which distinctions will be worth learning, what can be forgotten and where to look for failures of reuse.** Knowing the physical observations available to the buyer leaves the choice of memory open. Knowing which changes the buyer must handle tells us whether one running total will do, or whether the buyer needs two. Counting the number of training tasks would miss the distinction. Two customers with identical interests can be as uninformative as one. Two appropriately different ones can supply exactly the grouping a teacher would have given.

This argument gives a practical use for the interpretation. To train a learner to retain an elusive fact, find situations in which the same immediate choice is right for different reasons. Arrange a later decision for which those reasons give **opposite** advice. For reuse, present a computed result in the position in which a later decision will need it. For repeated use, test the state left by that decision. In the resale experiment, even training on pairs of assembled results let both parties to the transaction share the same mistaken convention. A fresh statement gave them something to align with.

### What is distinctive about this account?

Representing state by answers to possible questions has a long history. [Predictive representations of state](https://proceedings.neurips.cc/paper/2001/hash/1e4d36177d71bbb3558e43af9577d70e-Abstract.html) use predictions of future observations under action sequences. [Temporal-difference networks](https://arxiv.org/abs/1504.05539) allow predictions to be composed, and [general value function networks](https://arxiv.org/abs/1807.06763) use specified predictive questions to shape recurrent state. [Value equivalence](https://arxiv.org/abs/2011.03506) asks which models give the same updates on chosen policies and functions. We start with the answers an agent needs to give to earn its reward. Which further answers and operations do these compel **inside** the agent?

The most surprising mathematical answer is that a single repeated decision can determine a whole rule of probabilistic inference (§3). The price result (§4) addresses a different obstacle. Recognizing the distribution of payoffs from a price curve has a [classical precedent](https://doi.org/10.1086/296025). So does [reading options in rectified networks](https://arxiv.org/abs/1911.11362). The new step is to show how tight continuous memory and a single convention for passing a job through can force the return of the *labeled* answer for an entire family of jobs. The point of these exact results is to expose sufficient conditions one can vary or try to break. Whether networks nearly satisfying their hypotheses must be close to the identified rules remains open.

[Successor features](https://arxiv.org/abs/1606.05312) and [reward decomposition](https://arxiv.org/abs/1706.04208) already give strong reasons to keep separate accounts of prospective payoffs. A fixed policy's expected return adds across reward components. Optimizing each separately can recommend incompatible actions. [Boolean task composition](https://arxiv.org/abs/2001.01394) gives exact constructions under specified task structure. Our game experiment asks how much decomposition can arise from scoring a *single* outcome. It also shows why a new user needs to specify who chooses later moves and how draws are paid.

Even an exact interpretation of individual neurons depends on the circuit. Rotate the two final hidden activities of the raw-board player by 45 degrees and compensate in the readout. Its scores are identical. The best separate fits to the two players' prospects at this interface fall from .930 and .970 to .268 and .870 in $`R^2`$. The original physical units still exist just upstream. Identifying a quantity somewhere in a vector and identifying a neuron that transmits it are different achievements. In the spirit of [interchange experiments](https://arxiv.org/abs/2106.02997) and [their critiques](https://arxiv.org/abs/2311.17030), the strongest tests here predict specific changes to play and check which intervening units carry them. [Earlier work on tic-tac-toe](https://arxiv.org/abs/2612.20090) also distinguishes successful play from the mechanism producing it.

[State regularization](https://proceedings.mlr.press/v97/wang19j.html) and [extracting discrete controllers](https://arxiv.org/abs/1811.12530) give alternatives for learning repeatable operations. Our strongest empirical link is between the **content** of the learner's own decisions and the states to keep apart. Those decisions supplied labels for training. They also gave a way to choose when to change precision at deployment. The exact proof for one trained network makes the benefit and cost of the change unusually clear. The same operation that keeps a proof safe can make the accumulation of ordinary evidence impossible.

### How far does the conjecture reach?

An equally informed factual account can agree with the evaluative one throughout. The event and the terms are facts. A joint forecast can price further evidence. Even the value of a winning move is a fact about play under specified rules. The evaluative account earns its place when it predicts **which** facts matter together and how a change of stakes will reorganize their use. The comparison with [buying additional labels](https://fosterprovost.com/wp-content/uploads/2019/07/Get-Another-Label.pdf) illustrates the standard. The simpler account is useful if it can guide an additional purchase nearly as well with the answers already available. The richer factual account becomes attractive when we want to price many different purchases.

We find substantial support for judgments composed of judgments. The logical and probabilistic cases meet in a concrete question. **What further evidence could still change the decision?** If evidence can be overturned, a good premise has to preserve the differences a later test could expose. If it is decisive, preserving the conclusion through irrelevant changes can be enough. Consider a buyer who has received three favorable reports and three adverse adjustments. It can answer as if it knew nothing. Reversing the event exposes its belief. Now a proof arrives. The guaranteed outcome makes the entire earlier history irrelevant on the available cards. The buyer can safely switch to one of two proof states. A large discount could have produced the same immediate purchases, yet the discount would leave the reports worth keeping. The two customers in §6 supply the questions that distinguish these cases in the ideal model. For the selected fit the exhaustive test of when to switch covered prefixes only through length five. We supplied the rule for asking them.

The general probabilistic theorem and the indefinite logical guarantee have different premises. We have yet to show a learner acquiring both full operations together.

The developmental claim is more selective. We saw competence grow into usable distinctions when later demands separated them, when customers supplied a common interpretation, and when training made the resulting states usable again. High performance on its own predicts too little. We still lack a general law relating depth to meaning, or evidence that choosing ends by different principles must lead to the same ultimate preferences.

The next decisive test would let the learner itself choose which further judgment to buy before it hands a memory to a new customer. Vary how often that customer changes the stakes. Predict in advance which distinctions the learner will pay to check, how reliably those distinctions survive repeated use, and what the best equally informed predictive learner can earn at the same cost. A system that learns to evaluate its own need for better premises would take the argument one step further.

## Appendix A. Proof of Theorem 2

**From a bit to an oriented comparison.** The separation argument in §3 gives injectivity of $`H`$. Indeed the endpoints for a rescaling of the second report recover the odds before rescaling. Concentrating on a pair recovers its likelihood ratio up to known factors. Cross-group ratios determine within-group ratios by division. We may therefore write $`H(f(x,y))=P(H(x),H(y))`$ using closure. If $`d`$ denotes the true decision, pair correctness and regrouping give

```math
 d(f(x,y))=d(xy),\qquad d(f(x,y)z)=d(x f(y,z)).
 \qquad\text{(15)}
```

Set $`x`$ or $`z`$ to the neutral vector $`\mathbf 1`$. The two identities and separation give $`f(y,\mathbf1)=f(\mathbf1,y)=y`$.

Choose a decision boundary $`t`$. When $`G(f(x,y)z)=t`$, the odds $`G(x f(y,z))`$ must also be on a boundary. Otherwise a small change of the A scale of $`z`$ would change just the left decision. The surface is connected. Parameterize it by arbitrary positive triples, rescaling the A part of $`z`$ by $`t/G(f(x,y)z)`$. Thus even with two boundaries the other odds are constant on this surface, and at neutral $`y`$ they equal $`t`$. The reverse implication follows by varying $`x`$. Each strict side is connected by the same parametrization with target odds ranging over that side. Neutral $`y`$ therefore fixes the signs throughout.

Put $`a_i=\pi_i`$ on A and $`b_j=t\pi_j`$ on B. Exchange group names and weights if needed to have at least two A entries, reversing both signs together. For arbitrary positive representatives of the reports we have

```math
 \begin{aligned}
 F(u,v)&=\sum_{i\in A}a_i u_i v_i-\sum_{j\in B}b_j u_j v_j,
 \\ \mathrm{sgn}F(f(x,y),z)&=\mathrm{sgn}F(x,f(y,z)).
 \end{aligned}
 \qquad\text{(16)}
```

This includes zero. Interchanging $`x,z`$ proves the identity also for the operation with reversed arguments.

**Separate the A coordinates.** Write $`u\preceq v`$ when $`u_i/u_j\le v_i/v_j`$ for every cross-group pair $`i,j`$ in A,B order. Equivalently, $`F(u,w)>0`$ implies $`F(v,w)>0`$ for every positive $`w`$. All A entries scale up by at least as large a factor as any B entry in passing from $`u`$ to $`v`$. Conversely a violated comparison is witnessed by concentrating on that pair. By (16) the operation preserves this order in both arguments.

Fix $`y\preceq\mathbf1`$. Set $`U(x)=f(x,y)`$ and $`V(z)=f(y,z)`$. We have $`U(x)\preceq x`$ and $`V(z)\preceq z`$. Normalize each output to have B sum one and write $`x=(p,q), z=(r,s)`$ in group order.

At fixed $`q`$, suppose increasing $`p_i`$ while changing other A entries arbitrarily decreased $`U_i/U_j`$. Denote the two inputs by $`x,x'`$. Choose $`z_j=1`$ and $`z_i`$ so that $`F(U(x),z)>0>F(U(x'),z)`$ when all other entries of $`z`$ are sufficiently small. Transfer both signs by (16) and divide by $`V_j(z)`$. For other A entries $`l`$, $`V_l(z)/V_j(z)\le z_l`$ tends to zero. The first positive sign forces $`V_i(z)/V_j(z)`$ bounded away from zero since the negative sum contains $`b_j q_j`$. Thus increasing $`p_i`$ eventually increases the expression, a contradiction. By continuity, at equal $`p_i`$ the ratios coincide.

Express any ratio of two B entries through one A entry. It can depend on $`p`$ only through that entry. Having two choices makes it independent of $`p`$. Normalization and the reversed argument now give

```math
 U(p,q)=((u_i(p_i))_{i\in A},Q(q)),\qquad
 V(r,s)=((v_i(r_i))_{i\in A},R(s)).
 \qquad\text{(17)}
```

The functions $`u_i,v_i`$ may still depend on $`q,s`$ respectively. At fixed $`q`$ the order bound gives $`u_i(h)\le K_i(q)h`$ for every positive $`h`$.

**Force linearity.** Fix $`q,s,i`$ and abbreviate $`u_i,v_i`$ by $`u,v`$. The function $`v`$ is injective. Otherwise fix the other entries of $`z`$ and choose positive $`p`$ so that $`F(x,V(z))=0`$ for two distinct $`r_i`$. By (16), $`F(U(x),z)`$ vanishes twice despite its strictly positive slope in $`r_i`$.

Set $`p_i=h`$ and $`r_i=k`$ for sufficiently small positive $`k`$. Fill the remaining A coordinates of $`r`$ so that $`F(U(x),z)=0`$. This is where a second cause in A is essential. Replacing $`h`$ by one and $`k`$ by $`m(h)k`$, where $`m(h)=u(h)/u(1)`$, leaves that zero unchanged. Subtracting the two other zero equations in (16) gives

```math
 v(m(h)k)=h\,v(k).
 \qquad\text{(18)}
```

For any $`h,h'>0`$ choose $`k`$ small enough to apply (18) successively and also to their product. Injectivity yields $`m(hh')=m(h)m(h')`$. The positive multiplicative function $`m(h)/h`$ is bounded above on the entire positive half-line. Powers of $`h`$ and its reciprocal force it to equal one. Hence $`u`$ is linear, and likewise $`v`$.

**Eliminate mixing in B.** At fixed $`q,s`$ both zero equations in (16) now specify the same hyperplane in the independent positive products $`p_i r_i`$. Their coefficients divided by their respective constant terms coincide. Thus for every $`q,s`$ the A slopes of $`U`$ and $`V`$ are proportional. Their common direction is $`y_A`$ by neutrality. Rescale the outputs so their A blocks are $`p y_A,r y_A`$ componentwise. The remaining blocks $`C_y(q),D_y(s)`$ satisfy

```math
 \sum_{j\in B} b_j C_y(q)_j s_j
 =\sum_{j\in B} b_j q_j D_y(s)_j.
 \qquad\text{(19)}
```

Testing against bases of positive vectors makes both maps linear. Their matrices are nonnegative by limits to coordinate vectors, with row sums $`y_B`$. For any $`q`$ choose $`p`$ small enough that $`x\preceq\mathbf1`$ too. Comparing the two descriptions of $`f(x,y)`$ with identical A normalization gives $`C_y(q)=D_x(y_B)`$. Its entry $`j`$ is at most $`q_j\max_l y_l`$. Sending $`q_j`$ to zero rules out off-diagonal entries in that row of $`C_y`$. Row sums fix the diagonal. Thus $`f(x,y)=xy`$ if either argument is below the neutral report in this order.

**Extend to every report.** It suffices to find a relatively open patch of $`F(xy,z)=0`$ on which $`f(y,z)=yz`$. By (16) the linear form $`F(f(x,y),z)`$ then vanishes on that patch. The hyperplanes coincide, and all the weights are nonzero, so the two positive rays agree.

1. If $`F(xy,\mathbf1)>0`$, scale down the A coordinates of the neutral $`z`$ to reach equality. A patch has $`z`$ strictly below neutral, as required.
2. If some $`x_i<x_j`$ across A and B, concentrate $`yz`$ on this pair and balance it after weighting by $`x`$. Before weighting the positive term must be larger. Give the other entries small positive weights and rebalance. On a patch $`F(yz,\mathbf1)>0`$, so step 1 applies to $`y,z`$. Reversal covers the same condition on $`y`$.
3. For arbitrary $`x,y`$, take one A entry of $`z`$ small enough that it is below a B entry, and use another A entry to complete the equality. The strict inequality persists on a patch. Step 2 applies to $`y,z`$, completing the proof.

## Appendix B. Proof of Theorem 4

Let $`E=T(h(a),h(b),U)`$ and let $`g(a)`$ be the returned state with the first-job table and a fixed interior partner $`b_0`$. Both are continuous. On any open region of the unit cube with a specified strict coordinate order, $`g`$ is one-to-one. The slope jumps of (5) determine the multiset of rates, which the order then labels. If a rate equals the mean, its multiplicity is recovered by adding back the unit downward jump there. For distinct rates and $`k\ge2`$, the mean is the unique negative jump. By invariance of domain the image of this open region in $`\mathbb R^k`$ is open.

We claim that any interior inputs with distinct conditional payments can be moved continuously to a first-job table with partner $`b_0`$, keeping the payments interior in the same strict order. Along this path $`E=g(q)`$ is a closed condition. It is also open relative to the path. Near any equality, $`E`$ remains in the open image of the order region, and correct pricing forces its representative there to be $`q`$. Equality holds at the first-job end and hence throughout. The inputs used are dense because the excluded ties and endpoints are zeros of finitely many nonzero polynomials. Continuity gives $`E=g(q)`$ on the closed domain. The pass-through condition sets $`g=h`$, proving (7) once we establish the path.

**The path.** View the inputs as points $`(a_i,b_i)`$ in the open square at distinct heights under the bilinear interpolation (6). We are free to move the points as well as the four corner payments.

If one partial derivative has a fixed strict sign, take that coordinate first, say $`x`$. For an attainable height $`v`$, the possible $`y`$ form an open interval given by the strict inequalities placing $`v`$ between $`f_U(0,y)`$ and $`f_U(1,y)`$. Its midpoint varies continuously with $`v`$, since the bounds are maxima and minima of affine bounds including zero and one. Each such $`y`$ determines a unique $`x`$ continuously. Move each point along its level to this midpoint choice. Interpolate the heights in order to distinct heights attainable on one common horizontal slice, following these choices. Slide each point along its new level to that slice. Interpolating the table to $`x`$ or $`1-x`$ according to the slope preserves the order. The other axis works identically.

Otherwise the nonconstant table has an interior saddle,

```math
 f_U(x,y)=v_0+d(x-x_0)(y-y_0),\qquad d\ne0.
 \qquad\text{(20)}
```

Measure heights relative to $`v_0`$. Along a segment to the saddle the height scales by the square of the fraction of distance remaining. Move the possible single point at zero to the saddle and then just below zero, above all negative points. Next move the positive points, smallest first, through the saddle to a fixed negative sector, each time arriving above every point already negative. All heights are now negative in the original order. Move them, largest first, through the saddle to one positive sector. Each arrival is below all earlier positive arrivals. Choose these arrivals on one short horizontal slice approaching a zero-height axis. The table can again be interpolated to the appropriate coordinate or its complement.

Finally a signed coordinate has the form $`1/2+w\cdot((x,y)-(1/2,1/2))`$ for a signed coordinate unit vector $`w`$. Move the points by linear interpolation to a short central segment parallel to $`w`$ in their existing order. Halve the slope and rotate both segment and direction to the positive first axis. The shortened slope keeps every corner payment within the unit interval. Restore slope one and move the second coordinates to $`b_0`$. This proves the claim.

## Appendix C. How much evidence could still change the answer?

Consider the ideal buyer of §6 after at most $`L`$ ordinary commands and then optionally one of four marked messages. We must distinguish an unmarked history, a proof of either sign and an incentive of either sign. Allow any number of copies and price queries, and only ordinary commands on a copy. The minimum worst-case **extra depth** of hypothetical commands is

```math
 d_*=\max(0,L-7)\qquad (0\le L\le31).
 \qquad\text{(21)}
```

For the lower bound take $`L\ge8`$ favorable reports. Each reversal preserves the separate magnitudes of evidence and terms. At most $`L-8`$ further commands leave both customers' scores with magnitude at least eight and sign determined by the event reversals. All cards on every permitted copy agree with a positive proof.

For the upper bound test each proof sign $`s\in\{-1,1\}`$ on a copy with $`d_*`$ reports of opposite sign. Require both customers' scores to reach eight in direction $`s`$, tested by acceptance at +7.5 or refusal at −7.5. A proof passes exactly in its direction. In any finite case the smaller signed score is $`s b-|u|-d_*\le7`$ using the pretest coordinates.

If neither passes, test each incentive sign on a copy with $`d_*`$ opposite commercial changes. Require **either** the first customer in direction $`s`$ **or** the second in direction $`-s`$ to clear eight. The larger signed score is $`s u+|b|-d_*`$. This is at most seven on ordinary histories and at least $`32-d_*\ge8`$ for the correct incentive, which sets the terms to $`32s`$. The wrong sign gives at most $`-32+L-d_*`$. Failure of both tests identifies an ordinary history.

At $`L=32`$ a run of 32 positive commercial changes reaches exactly the same coordinates as a single positive incentive. Even unrestricted future ordinary queries cannot recover the origin. This is a limit on identifying a history. Whether it is safe to ignore future evidence is a separate question, answered for the compact rule in §6.

**Scope of the review.** In our self-review, the main risk was to credit the learner with an inference made by the investigator. We separated the questions supplied to the learner, what it did on its own and which answers survived a change of use. We also checked for the opposite mistake. A factual predictor matching the reward can leave open the question of why a particular judgment became useful to several customers. The [evidence crosswalk](v6/report/evidence.md) records the tests and the remaining limits.
