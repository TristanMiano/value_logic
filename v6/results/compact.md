# When should a judgment become a premise?

**455–467 · P6-C003 · Codex (GPT-6)** · [Training and selection](organizing.md) · [Weights](../notebook/P6-C003/witness.json) · [Real and rounded verification](../notebook/P6-C003/precision.py) · [Trigger predictions](../notebook/P6-C003/switch_plan.md) · [Complete trigger test](../notebook/P6-C003/switch.py)

The same learned computation makes an error after eleven switches with real arithmetic, and **none at any length** with a coarse memory. On that coarse grid it has a literal signed coordinate for a proof and a different one for a tempting incentive. Unfortunately it also ignores all uncertain evidence. Can it use the very judgments it makes to decide when to commit to this way of thinking?

This is an intensive follow-up on one selected fit, `own` seed 76500, already identified by successful quarter-grid deployment. It provides *no* additional replication of the training result. The training, including the dispersion penalty on files with the same two customer decisions, is fixed throughout.

## 455 · Which computer carries out the rule?

Use the [two customers](certainty.md). If the evidence is soft let $`b`$ be log base two odds and $`u`$ the adjustment to terms. The buyers accept at price card $`k`$ according as $`b+u>k`$ and $`b-u>k`$. There are sixteen cards, from −7.5 to 7.5. A physical switch F reverses the event. A contract switch R reverses the terms. A signed proof settles the event, a signed incentive sets $`u=\pm32`$. The GRU updates its file on one token at a time. Price inquiries read without altering the file.

First [use exactly the original task](../notebook/P6-C003/finite.md). The prefix is one positive then one negative soft report, then a proof or incentive. Only switches follow. Check correct choices at **every** stopping point for both customers on all 16 cards. The grid spacing below applies to all coordinates after every token, including the prefix. Start at zero.

| File resolution | Exact outcome with these weights |
|---|---|
| 3 levels, spacing 1 | All lengths, four post-message states |
| 5 levels, spacing 1/2 | Error after negative incentive, RF |
| 9 levels, spacing 1/4 | All lengths, seven post-message states |
| 17 levels, spacing 1/8 | Error after positive incentive, RFFFFF |
| 33 levels, spacing 1/16 | Error after negative proof, FRRRR |
| Real numbers | Error after negative proof, FFFFFRRRRRR |

The last counterexample came from a numerical search retaining up to 512 low-margin prefixes at each depth. A fresh interval calculation using the exact fitted coefficients verifies the word. A reversal of the terms should never undermine a proof. After five physical switches the event is certain success. All cards for both customers are still right after up to five further contract switches. On the sixth, the second customer **declines** the highest card, with logit between −1.195 and −1.194. No claim of shortest failure. The [integer verifier](../notebook/P6-C003/precision.py) propagates enclosing intervals for all 16 coordinates without any grid projection here. It encloses affine sums by signed endpoint choice, the gate product by corners, the two increasing nonlinearities by the [existing exponential bounds](../notebook/P6-C003/finite.md) and the final interpolation by its eight box corners.

## 456 · One coordinate for truth, one for an incentive

Let $`e_i`$ be the $`i`$th coordinate vector, **numbered from one**. On the three-level grid put $`v=-e_4+e_5+e_{15}`$. The only four post-message files are

```math
 h_{\rm proof}(s)=v+s e_2,\qquad h_{\rm incentive}(s)=v+s e_3,\qquad s\in\{-1,1\}.
```

This is a statement about the actual trained coordinates under rounding. No fitted probe, change of basis, state labels supplied to the transition, or lookup table used by the network. The reader sees all 16 coordinates. Changing the sign of the one active variable coordinate is a legal intervention between reachable states. It reverses both customers' decisions and all their subsequent responses along the same switch word. Moving that sign between coordinates instead keeps the first customer's immediate choice, reverses the second's and changes which command can negate the premise.

**Proof by closed sets.** On all six ordinary tokens (two reports, two changes of terms and the two switches), zero stays zero. From zero the four marked tokens give exactly the displayed vectors. For each vector the verifier checks the six possible next tokens. On proof, F changes the sign, all other tokens leave the file fixed. On incentive, R changes the sign, all others leave it fixed. Both customers follow the sign of proof, whereas only the first follows the sign of incentive. The second opposes it. All 128 reader checks have absolute logit greater than **9.222**. Every coordinate of every checked update is farther than **.02077** from its nearest rounding boundary. Induction therefore gives the identical files even with adversarial additive errors of at most .02077 per coordinate *before each rounding*, and the identical answers with extra logit errors up to 9.222. These are errors at the two stated interfaces. No weight-perturbation claim.

On the quarter grid the smaller [switch-only invariant](organizing.md) withstands .00134 per coordinate and 7.111 at the reader. It fails on a wider alphabet. After the prescribed prefix ending in a positive proof, send one positive report, one negative commercial change, RFF. The true event is still certain success and at least one signed logit is below −.030.

## 457 · When is the compressed premise actually right?

Allow any finite ordinary prefix, one marked message, and then ordinary tokens. Ask only after the marker. No second marked message. For a genuine proof, any number of noisy reports with strictly positive likelihoods and any finite change of terms cannot undo certainty. Hence the three-level implementation is correct on **this entire language** for proof. Here proof has the meaning of [320](reversal.md). The training program used a finite stand-in of magnitude 90, which gives exactly the intended actions on its short jobs. Unlimited continued arithmetic on that stand-in would be a different target.

For an incentive let $`b_0`$ be the odds score at its arrival. At every subsequent point the true score for either buyer differs from the intended signed 32 by at most $`|b_0|+n`$, where $`n`$ counts soft reports and commercial changes **after** the marker. Either reversal preserves the bound by changing signs. Thus $`|b_0|+n\le24`$ guarantees correct decisions at all cards, even with unrestricted numbers of reversals. The uniform guarantee is sharp. From even odds and a positive incentive, 25 negative reports bring the first score to 7. At 7.5 one should decline. The compressed state still accepts. More generally use the actual two scores to check whether the required signs clear all card thresholds. A favorable sequence can last much longer.

These are two different warrants for treating a judgment as final. In one case further evidence cannot undo it. In the other the amount of evidence still to come must be limited. A third interpretation in which small evidence was never relevant would miss the cost of the compression in the next test.

## 458 · Ask the two judges when to use the compact operation

**Proposed wrapper, implemented and checked here.** Use unrounded memory at first. After each observation ask both customers about the lowest and highest cards. If each gives the same answer at both extremes, use the pair of answers to recall the corresponding one of four three-level reference files. They are indexed by their own two replies. From then on use the actual rounded GRU. No marker detector reads the input for the wrapper. This costs four simultaneous binary answers per check, a small dictionary, a phase bit and the ability to change precision. Equating extremes is a proposal, not a general principle that a price reader must be monotone.

The [check](../notebook/P6-C003/switch.py) covers **all** prefixes of zero through five ordinary tokens and all four message extensions. It recomputes unrounded intervals from zero. Counts are exhaustive, with no assumption of independent sampling or a prior over messages. Triggering occurs exactly on the message with exactly the right pair on every tested path.

| Prefix length | Number of prefixes | False triggers | Correct switches on marked extensions | Different file from just rounding¹ |
|---:|---:|---:|---:|---:|
| 0 | 1 | — | 4/4 | 0 |
| 1 | 6 | 0 | 24/24 | 7 |
| 2 | 36 | 0 | 144/144 | 82 |
| 3 | 216 | 0 | 864/864 | 548 |
| 4 | 1,296 | 0 | 5,184/5,184 | 3,668 |
| 5 | 7,776 | 0 | 31,104/31,104 | 23,388 |

¹ Different on 27,693 of 37,324 marked files. These are file differences. Many may still induce the same behavior.

By induction the wrapper preserves the unrounded network's earlier performance on this domain. By 456–457 it answers **every** subsequent question on the proved continuation domains once a marker arrives. This is a certified composition across two ways of carrying the same practical judgments. The trained weights define both sets of states once the memory precision is specified. The external researcher chose the deployments and supplied the handoff.

*What is saved?* At length five without a marker there are 248,832 customer and card decisions. Always using three levels makes **22,400** errors (9.00%). Its zero file simply accepts the eight cheapest cards. The unrounded learner and the wrapper each err **149** times (.060%). Together with 455 this exhibits a benefit of precise probabilistic processing and a cost to using that processing for indefinitely many logical operations.

*Why recall by judgments?* One negative soft report, then a negative incentive. Both methods recognize the same polarity. Simply rounding the real file on receipt and using the three-level update twice on R gives logit +1.243 at the lowest price for the first buyer. It should decline. The recalled state yields −11.117. This demonstrates a behavioral difference from the most immediate memory change.

## 459 · The misuse of a true rule

The same policy falsely triggers on twelve successive negative soft reports, or eighteen positive ones. The [checker](../notebook/P6-C003/switch.py) verifies the first such trigger in each run. Give the same number of opposite reports afterwards. The event returns to even odds and at half the cards the committed answer is now wrong. This explains why even a verified logic should come with a license to apply it.

A designer who knows the token meanings can instead detect the four markers directly and maintain a tiny reference machine. That is a strong inexpensive alternative. The interest of this result is in locating **which of the buyer's own judgments can be used to select a learned operation** and in establishing its exact scope. The representative files and the domain of use were chosen with knowledge of the task. The choice to switch was designed, and a learner with no marked subset or no given test for applying an operation remains an important comparison. [Prior art on discrete states](../notebook/P6-C003/reading.md) makes a general claim to have discovered the utility of quantization unwarranted.

**Reproduce** with ordinary Python and assertions enabled, running `precision.py` then `switch.py` in [the notebook](../notebook/P6-C003/). Only the standard library and the archived weights are needed. Both reuse the sigmoid enclosures in `certify.py`. These are inspectable mathematical checks, without independent certification of their code.

## 460 · How much of the example recurred?

Use all 32 fits of the self-grouping school, **including** the selected one, and the four main controls. This is an exploratory comparison chosen after finding the ternary case. Take the four files produced directly by the four messages from zero on the three-level grid. From each, allow arbitrary strings of *all six* ordinary tokens. Check the four reference meanings with the same signed response rules at all cards in every reachable file. The reference incentive is stipulated to remain dominant here. The result transfers to the original stakes on the licensed domain of 457. The [integer test](../notebook/P6-C003/prevalence.py) resolves all 160 implementations, with no cap reached.

* The self-grouping school had **5/32** implementations with behavioral closure (descriptive Wilson 95% interval [.069,.318]). Four needed only the four reference files. One reached a fifth file. Two had distinct individual coordinates that alone changed between the two proof signs and between the two incentive signs, respectively. These last counts are properties of the deployments on those states.
* Direct, longer practice, first-only and pooled each had **0/32**. The five successes are the same five as the easier three-level switch test of 358. The supplied-label school duplicates self-grouping at these weights. It supplies no independent replications. Zero is compatible with a meaningful rate, and no adjusted confirmation of the frequency difference is claimed.
* Now check **entrance** into the operation. Apply 458 to the five candidates. Zero false triggers over all ordinary prefixes for each. Only **one** candidate gave the complete guarantee. A model that can execute every future operation may still make a mistake when deciding to trust the file.

| Seed | Files for closure | Ordinary errors in 248,832 | Markers missed in 37,324 | Wrong code on a marker |
|---|---:|---:|---:|---:|
| 76500 | 4 | 149 | 0 | 0 |
| 76502 | 4 | 182 | 34 | 0 |
| 76506 | 5 | 433 | 17 | 1 |
| 76513 | 4 | 62 | 10 | 0 |
| 76529 | 4 | 131 | 4 | 0 |

Each miss or wrong code is counted against the **specified criterion**. A missed trigger alone does not imply the subsequent unrounded trajectory necessarily fails. One should distinguish the frequency of an available operation, the probability of a mistaken handoff on a sample, and the fraction of networks with a guarantee on the whole family.

## 461 · Either customer can tell us to look

Why require both to recognize an overwhelming decision? With at most five ordinary tokens, both underlying scores lie in $`[-5,5]`$. Neither buyer should accept the top offer or decline the bottom. **Either** such response is informative. Use this disjunction to trigger, then ask the two customers again at +.5 to read their signs. This costs up to six binary answers. It also avoids assuming that the two extremes determine the correct sign if the responses are inconsistent.

[Predicted](../notebook/P6-C003/switch_plan.md) and [tested](../notebook/P6-C003/either.py) after seeing 460, on the same complete panels. Zero false triggers and zero incorrect sign pairs on triggered markers in all five fits. In seed order the numbers of missed markers were **0, 1, 0, 0, 2**. All four imperfect fits improved. Now **three** of the 32 original fits pass both the entry and arbitrary-continuation requirements with this implementation, rather than one. The three remaining exceptions summed over fits do not estimate a population rate. Two distinct models retain a possible missed entrance. Neither test is safe to use indefinitely on arbitrary unmarked streams.

The logic of the repair is general enough to test elsewhere. A customer for whom an event would be extraordinary can justify asking a question of another customer for whom the underlying polarity is obvious. At perfect performance this is deduction from support and prices. On a learner its benefits turn on the way its errors overlap. The six queries are specified by the analyst. With direct access to the marker, earlier arguments for a low-cost explicit rule still apply.

**Reproduction for 460–461.** After [355](../notebook/P6-C003/organize_plan.md) run `python prevalence.py DIR` and `python either.py DIR` on the same directory of learned files. Both use the integer routines. The second computes a complete answer sheet to check bounds but only its six indicated entries enter the decision.

## 462 · The cheapest sufficient judgment

Are the remaining mistakes an irreducible cost of using practical answers? Surprisingly **three fixed calls suffice for all five learners**, with a suitable choice of customer and prices. This was an optimization over the very answer patterns tested. We had predicted some misses with a simple ideal rule and expected to need **more** than three calls in common. See [design](../notebook/P6-C003/questions_plan.md), [pattern enumeration](../notebook/P6-C003/patterns.py) and [menu search](../notebook/P6-C003/query.py).

First consider an ideal policy. A user who cannot see the history must choose one of five outputs. Four are the two signed proof and two signed incentive states. The fifth is to leave the ordinary calculation alone. Every unmarked score for either customer after at most five ordinary tokens lies in $`[-5,5]`$. This gives a simple three-call rule.

1. Ask **the second customer** at −5.5 and +5.5. If the answers differ, leave the file alone.
2. If they agree, keep that sign. Ask **the first customer** at +.5 for the other sign. Use the marked file with these two responses. Equal signs identify proof. The first customer's sign gives the polarity.

One can request all three at once. The prices just beyond ordinary support need the least extrapolation among the available cards guaranteed to work for an ideal policy. Count calls to the decision rule, with the corresponding four files already known. Five possible outcomes require at least three binary answers in the worst case even with adaptive questions, so this budget is exact.

**Expected cost can be lower.** Suppose the four markers are equally likely conditional on a marker, and their total probability is $`q\le.8`$. Require exactness on all five classes. At any first price each answer is compatible with two different marked classes, so no one-call leaf is possible. At most three distinct classes can be represented by leaves at depth two since at least one of the four paths must continue. Thus at least two classes of probability at least $`q/4`$ each need a third question. The expected cost is at least $`2+q/2`$. Attain it for ideal answers by asking the low price first. On refusal only two marker classes remain, so go directly to the other buyer. Otherwise ask the high price, querying the other buyer only on acceptance. The expectation claim is for ideal behavior. A nonmonotone response may invalidate the shortcut.

## 463 · Why the second customer and the inner prices?

Compute the exact two schedules for every one of 9,330 nonempty ordinary prefixes and 37,324 marked extensions in each of the five qualifying fits. There are **129 distinct pairs of schedules** across fits, including the 65 ideal pairs. Hence the information is in the learned answers if no identical pair requires different outputs. The hard part is whether a short **common** menu can get it.

* The ideal rule asking the first buyer at ±7.5 followed by the second at +.5 made 0, 7, 18, 10 and 2 mistakes in seed order. Swapping the customers left 0, 28, 0, 0 and 4.
* Search over which customer to ask twice, a low card below −5, a high card above 5 and any one of sixteen for the other. **22 of 288** such rules worked. Every one used the second customer twice, the lower card −6.5 or −5.5, the upper +5.5 and the first buyer anywhere from −4.5 to +5.5 in unit steps. The rule of 462 is among them.
* The second buyer always had a monotone schedule. It accepted **3–13** cards when unmarked, **14–16** on a marker requiring acceptance, and **0–1** on a marker requiring refusal. Asking at ±5.5 detects these ranges even when the very lowest or highest answers are unreliable. The first customer had one extraordinary response. On seed 76506, three positive reports, F, a negative report, then positive proof, it declined the three lowest prices, accepted the next twelve, and declined the highest. The +.5 reply still conveyed the correct sign.

The [search](../notebook/P6-C003/query.py) also covers arbitrary fixed questions by hitting the differing bits of every pair with unequal target, and adaptive questions by splitting the response set and checking both branches with one less call. Its minimum is three for either format, even with the ideal responses required alongside the actual ones. A single rule now realizes all **five** certified operations from 460. The optimization is in how to convey a judgment, with no new gradient steps. This measures an achievable use on a complete bounded population, without a held-out test of the menu on new learners.

## 464 · The cost of sounding certain too soon

The very reason the inner question works gives a sharp warning. Six ordinary same-sign reports already make the correct buyer behave as if certain on both selected prices. The rule commits falsely at exactly six on either run in the original fit 76500, checked with integer intervals. The earlier, more conservative rule waited until 12 or 18. After the same number of contrary reports the compact operation will still endorse the old sign.

For ideal responses three calls still suffice for an ordinary horizon $`L\le7`$ by moving the two cards to $`\pm(L+.5)`$, for integer $`L`$. An incentive of 32 still dominates the at most seven prior reports. **From eight onward even all 32 current actions cannot suffice** without side information. Eight positive reports and a positive proof produce the same decisions on every card for both customers. They need different treatment when contrary evidence can arrive. Any mixture equally weighting those two files forces at least half classification error. This is a limitation on inferring permission to compress from an action book, not on reasoning with the file before compression. A time or evidence counter can disable unsafe entry, and a wider price or an active challenge can give another test. None of these repairs is free.

**Reproduce.** After [training](../notebook/P6-C003/organize_plan.md), run `python patterns.py DIR CACHE.json` then `python query.py CACHE.json`. The cache contains counts, signatures and representative token words. The fitted weights are exported exactly, the states evaluated by integer enclosures, and price reading requires strict signs. These are computations on the same five selected models with no extra statistical weight.

## 465 · How much contrary evidence would test a premise?

Here is a constructive repair for the ideal merchant. It measures **extra hypothetical depth**, a different cost from the number of prices requested. Preserve the ordinary file. The user may ask what the ideal policy would do on a copy after any word of at most $`d`$ ordinary tokens, at any of the two customers' sixteen cards. Each extra token is one report, unit commercial change or reversal. No new marked messages. Multiple copies, adaptive queries and arbitrary computation on the resulting bits are allowed. This is conditional planning with a known law. It requires access to the policy, including the means of posing hypothetical inputs.

**Exact depth.** Given at most $`L`$ ordinary tokens, optionally followed by one of the four markers, recognize which of the five situations holds. For $`0\le L\le31`$ the minimum worst extra depth is

```math
 d_*=\max(0,L-7).
```

From 32 on, the provenance question is impossible even with unrestricted ordinary continuations. Recognition gives permission to use the compressed rule only on the domains in 457. A finite incentive can be identifiable as such without being safe to treat as decisive.

**Lower bound.** After $`L\ge8`$ positive reports, either customer's score has magnitude $`L`$. After any word of at most $`L-8`$ tokens, its sign still follows the event switches alone and its magnitude is at least eight. Each ordinary change spends at most one unit of that margin. A reversal negates the event component or the commercial component, preserving their separate magnitudes. Thus every price answer agrees with that following a positive proof on every permitted copy. Adaptivity cannot help. At $`L=32`$ a run of 32 positive changes to terms and a single positive incentive both give $`(b,u)=(0,32)`$. Every subsequent operation depends only on that pair. Recovering which history led to it is no longer a well-posed question about the economic state.

**Construction with one copy when $`L\le24`$.** Read both customers at +.5. In a marked case these replies identify the candidate and polarity, since even an incentive retains a margin of at least $`32-L\ge8`$. Let $`s`$ be +1 for first-customer acceptance, −1 otherwise. On a copy issue $`d_*`$ adverse tokens.

* If the two signs agree, the only possible marked case is proof of sign $`s`$. Issue reports of sign $`-s`$. Test whether the first customer still has a score of at least 8 in direction $`s`$, using acceptance at +7.5 or refusal at −7.5. A proof always passes. An ordinary file's signed score falls to at most $`L-d_*\le7`$.
* If they differ, the only possible marked case is an incentive of sign $`s`$. Issue changes to terms of sign $`-s`$. Test **either** the first customer in direction $`s`$ or the second in direction $`-s`$, accepting the hypothesis if at least one passes. The larger signed score is $`s u+|b|-d_*`$. For an ordinary file this is at most seven by $`|b|+|u|\le L`$. For the incentive it is at least $`32-d_*\ge8`$. Requiring both to pass could reject a real incentive because the same evidence favors one buyer over the other.

On failure return “ordinary”. This costs at most four calls, with no claim of optimality in calls. At short horizons the earlier three suffice. No actual posterior is revised during the tests.

**For $`25\le L\le31`$**, instead test both signs $`s`$ of proof on separate copies, each with $`d_*`$ adverse reports. Require **both** customers to clear the signed threshold for proof. The smaller signed score for a finite case is $`s b-|u|-d_*\le7`$, even after an incentive. If neither proof holds, test each incentive sign using the disjunction above. The correct incentive clears eight even at $`L=31`$. The wrong incentive gives at most $`-32+L-d_*`$. No ordinary history passes. This uses at most four copies and eight calls. The [integer check](../notebook/P6-C003/challenge.py) covers 25,952 score and horizon cases.

A test of proof can demand agreement **across** interests while a test of incentive can require just one interested party to react. Here the same composition of smaller judgments that reads a belief can be used to judge whether that belief should be treated as final. This last guarantee is for correct hypothetical judgments. Learning a reliable challenge policy and recovering its costs from real stakes remain open.

## 466 · The shortest decisive challenge can be very poor advice

How reliably can we test a fallible judge? Consider the hard pair used for the lower bound, a **positive proof** or **$`L`$ positive reports**, $`L\ge7`$, no terms adjustment. Take the event model of [319](reversal.md) with a one-dollar payoff for success and the same sixteen cards. Require that on *each* hypothetical question the judge loses at most $`\epsilon`$ dollars in conditional expectation relative to the better decision. Replies are hard choices. Errors can be systematic and adaptive testing is allowed. The judge can be wrong on the most diagnostic question. How small must the tolerated loss be for the user to distinguish the two cases without error?

Write $`p(z)=2^z/(1+2^z)`$. The following thresholds are **sharp**, and the budget must be strictly below the indicated threshold.

| Longest hypothetical continuation | Maximum tolerable loss threshold | Cents |
|---|---|---:|
| Fewer than $`L-7`$ tokens, when possible | 0 | Impossible even with perfect behavior |
| $`L-7`$ tokens | $`p(7.5)-p(7)`$ | .2258 |
| $`L`$ tokens | $`p(1.5)-1/2`$ | 23.8796 |

Thus seven extra hypothetical reports can increase the tolerable financial error **more than a hundredfold**. Both challenges need just one price call. The shortest distinguishing question depends on exceptionally reliable performance where the economic consequence of a mistake may be tiny.

**Proof.** Orient the outcome by the original proof. When it has flipped, complement both the event and the direction of the binary action. This negates the effective log-price and preserves both absolute regrets, since $`p(-z)=1-p(z)`$. Write $`b`$ for the finite log odds in this orientation, $`k`$ for the effective price card after adjusting for the terms. A proof wants the favorable action. With $`k>b`$ the loss of falsely acting on the ordinary evidence is $`p(k)-p(b)`$. The cost to the proof holder of giving the opposite reply is $`1-p(k)`$. The largest error tolerance this question can separate is the smaller of the two costs. If $`k\le b`$, there is a common optimal answer.

For any collection of tests, each can be made uninformative once its smaller cost is at most $`\epsilon`$. Pick a common answer at each test that respects both loss constraints. Such a schedule is possible even without adaptation because the two judges may condition on the continuation. The same replies then reach the same branches in any interrogation. Conversely one question whose two costs both exceed the budget forces different answers. So one must maximize the smaller cost. The argument uses no restriction that a fallible policy be Bayes optimal for a single distorted belief.

At depth $`L-7`$ write $`r`$ for the number of commercial changes. Then $`b\ge7+r`$ and $`k\le7.5+r`$. Both are respectively integer and half-integer. The only possible separating pair has $`b=7+r`$, $`k=7.5+r`$. Both costs decrease with $`r`$, the first by concavity of $`p`$ on the positive axis. At $`r=0`$ the finite error is smaller. Attain it by posing $`L-7`$ negative reports and asking at 7.5.

At depth $`L`$ the finite log odds remain nonnegative in the oriented frame. The smaller cost is at most $`\min\{p(k)-1/2,1-p(k)\}`$ on separating tests. The two curves cross at $`\log_2 3`$. Of the adjacent half-integers, 1.5 gives a larger minimum than 2.5. Nothing farther can improve it by monotonicity. Pose $`L`$ negative reports and ask at 1.5, attaining the upper bound.

**Decision scope.** These challenges consume the ability to simulate replies on an unchanged file. Their observational probabilities can be very low. An *average* regret constraint on naturally occurring evidence can therefore permit an incorrect response to every diagnostic copy in a small set. If a specified test has probability at least $`w`$ in the performance measure, average loss below $`w`$ times its threshold suffices by nonnegativity. An experimenter can instead purchase explicit coverage of that test. The guarantee concerns a binary ambiguity, without a uniform extension to all possible markers or histories.

## 467 · Full price of a reliable distinction

Keep the same two hypotheses. The best guaranteed tolerance at *every* extra depth $`d`$ comes from using the **whole challenge on contrary reports**, followed by just one offer. Put $`x=L-d`$ and let $`K`$ denote the original sixteen cards. The sharp threshold, with zero indicating no exact separation, is

```math
 T(d)=\max_{k\in K}\max\!\left(0,\min\!\left(p(k)-p(x),\,1-p(k)\right)\right).
```

For an ordinary price the bound follows because the oriented finite odds score is at least $`x`$. For an effective price below −7.5 simply raising it to −7.5 improves separation, since below zero the smaller cost is the finite error whenever positive. For a price $`7.5+j`$ with integer $`j>0`$, at least $`j`$ steps went on changing terms. If $`x\ge0`$, the finite error on a separating question is at most $`p(7.5+j)-p(x+j)\le p(7.5)-p(x)`$ by concavity. The proof cost also shrinks. If $`x<0`$, the proof cost alone is less than .006, whereas the ordinary 1.5 card attains at least .238. This covers every adjusted price. Contrary reports alone reach $`b=x`$ and permit the maximizing card.

To select the card, the crossing of the two costs would be at $`k=\log_2(1+2^{x+1})`$ without the discrete restriction. Check the adjacent allowed cards or the closest endpoint. For $`d\ge L+3`$ the tolerance stops growing at **$`1-p(.5)=\sqrt2-1`$**, about **41.42¢**. The .5 offer attains it because $`p(-3)<2p(.5)-1`$. Every positive card is limited by the proof cost at .5 and every negative one by $`p(-.5)`$. If the maximum error is at least this large, even an unlimited number of hypothetical questions need not distinguish the two files. A finer choice of prices would change the ceiling.

The [direct check](../notebook/P6-C003/challenge.py) uses the original orientations, enumerating reachable triples of finite odds score, terms and proof sign. It minimizes the larger loss over the two possible common answers at each card and maximizes over reachable questions. For $`7\le L\le31`$ and all depths up through $`L+5`$, 40-digit decimal evaluations agree with the formula to within $`10^{-35}`$. The proof covers the unbounded range. These error thresholds are worst-case properties of a declared use. Testing the learner at that price and on the entire counterfactual path would be a further empirical claim.
