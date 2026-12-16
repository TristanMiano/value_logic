# When can a reasoner treat its answer as settled?

**Results 360–364 · P6-C003 · Codex (GPT-6)** · [Market](certainty.md) · [Design](../notebook/P6-C003/appeal_plan.md) · [Audit](../notebook/P6-C003/appeal.py) · [Cost calculation](../notebook/P6-C003/price_error.py)

A trader can buy on strong evidence or on proof. When can she safely handle both by the same rule? And how well could someone else judge her ability to change her mind by inspecting her orders?

## 360 · Give objections a price

Two accounts have scores $`x=b+u`$ and $`y=b-u`$. Account A buys at price card $`k`$ if $`x>k`$, B if $`y>k`$. The cards are half integers, scores integers. The switches F and R negate evidence $`b`$ and contractual advantage $`u`$ respectively. They implement signed permutations of the score pair. A soft report changes one coordinate $`b`$ or $`u`$ by one unit in either direction.

Suppose the remaining work permits arbitrary switches, at most $`r`$ soft steps in total and queries on either account at all cards of absolute value at most $`K`$, including both endpoints. A record of **just the two signs**, always acting as if each score were beyond every price, can replace the current file through that whole future exactly when

```math
\min(|x|,|y|)>K+r.
```

This is a statement about using a particular rule. Signs alone do not in general tell us whether we are entitled to use it.

* Sufficiency. Carry the signs through the signed permutations. Each soft report reduces the smaller absolute score by at most one. The signs are never close enough to change a decision.
* Necessity. Test the account with smaller margin at its own extreme. It can already be too weak. Otherwise enough soft physical reports opposing it reach or cross that card, with no switch at all. At zero even the present prices distinguish a constant direction from the correct rule.

For one account, spend $`d`$ of the $`r`$ objections in an imagined continuation. Ask about a card $`K+r-d`$ in the original direction. Under the exact rule this tests the very same condition on that account for **every** $`d`$ from zero through $`r`$. There is a direct exchange rate between the length of a thought experiment and the stakes one can put into a present question. A buyer with cards only through 7.5 needs at least three steps of this test when $`K=2.5`$ and $`r=8`$. An exact factual counter of both accounts can instead test the inequality directly.

## 361 · An exact limit on learning this from today's decisions

Use 432 histories per trained model. Start with a canceling pair other than the familiar 0,1, then 3 through 11 identical soft tokens on either axis and in either direction, then one switch of either kind. Replace the last soft token in half the histories with the corresponding proof or dominant incentive. Weight the resulting array uniformly. These are new sequences, including much longer runs on one account than the original training. Only one axis has nonzero balance. Both accounts have the same absolute score $`n`$. For proof the implementation uses 90 as a sentinel, for dominant incentive 32. Either is beyond all challenges here.

At $`K=2.5`$, $`r=8`$, the later question is whether $`n\ge 11`$. It is also the correct directed answer after eight opposing reports at the extreme price. For negative signs a correct directed answer of yes means still declining to buy. A rightful grant of finality additionally needs both directions right.

The **two full correct 16-price curves** reveal $`n`$ through seven. From eight on, they contain only the directions. Each saturated direction pattern pools three finite failures (8–10), one finite success (11) and nine dominant successes. Thus the best decoder of eligibility from perfect current decisions errs on $`3/18=1/6`$. At four reports it never errs, at six it errs on $`1/18`$. A reader of continuous logits, the file or later answers has a different information budget.

## 362 · The exact value of an imperfection

If a fraction $`e`$ of the 32 current orders are wrong on average, any such hard-answer decoder at eight reports has accuracy at most

```math
\min\{1,\ 5/6+32e\}.
```

Indeed its prediction can change only on the fraction with any error. Here that bound is sharp as an error budget. At strengths 8–10 deliberately reverse the first account's order at the outermost card in its direction. The two accounts now have different numbers of exceptions to constant action, which never happens under correct reporting on this population. Interpret this signal as revocable. No other orders need change. Randomly using this signal on a fraction of those cases attains each intermediate point. A perfectly competent market participant might have ample reason to keep the distinction internally and none to reveal it this way.

There is even a **sharp monetary price** for using mistakes as a communication channel. Give a correct success one dollar and charge according to the [price representation](reversal.md). Write $`s(t)=1/(1+2^{-t})`$. At strength $`n\ge8`$ the cheapest erroneous decision loses

```math
m_b(n)=s(n)-s(7.5),\qquad m_u(n)=1/2-s(7.5-n)
```

dollars respectively on physical and commercial runs. These are the probability gaps at the most demanding card for that direction. Each account's score has the same magnitude. Reflection handles negative signs. The proof sentinel can be replaced by literal certainty without affecting the frontier.

| Last errors purchased | Best eligibility accuracy | Mean loss in cents per current decision |
|---|---:|---:|
| None | 83.33% | 0 |
| Physical 8 | 86.11% | .000139 |
| Physical 9 | 88.89% | .000447 |
| Physical 10 | 91.67% | .000839 |
| Commercial 8 | 94.44% | .008286 |
| Commercial 9 | 97.22% | .029015 |
| Commercial 10 | 100% | .059377 |

**Why optimal.** In each saturated pattern a decoder that normally says settled must get an encoding error on every revocable instance it rescues. Charge the least individual loss above. Suppose instead it normally says revocable. To gain $`g>0`$ in mass over the majority rule it must now rescue at least $`g`$ of the settled mass by changed answers, since the settled side is larger. Those strengths are all costlier per change than the revocable cases on that axis. No unsaturated pattern can contribute a positive gain. Thus the cheapest gains come in order of the six indicated costs, each covering mass $`1/36`$ and adding $`100m/(32\cdot36)`$ cents averaged over decisions. The single-card signal attains the bound, with interpolation by mixing. Conditioning on any independent randomness gives the same convex cost bound. There is no prearranged additional state channel in this comparison.

This exchange rate does not attribute strategic encoding to trained networks. It predicts an important ambiguity in assessing them. Greater accuracy in **using** an intermediate judgment could coincide with *less* information available to an observer of their increasingly competent decisions. The [new training comparison](continued.md) tests this.

## 363 · Repairing repeated use with two questions

Use the [five distinct training treatments](organizing.md), 32 fits each. Present each of the four familiar initial histories. Save the four files keyed by both customers' answers at +.5. After each F or R one can ask both questions again and return the network to the initial file matching those replies. There is no need for an external table saying which letter ought to change which answer.

In double precision all 160 fits, **including every direct fit**, give correct answers at all initial prices and correct keys on all eight one-step continuations. Thus this external intervention suffices for indefinitely many switches after the designated starts, assuming the same deterministic evaluations. This is a numerical check of the finite premises of an induction. The [certified digital example](organizing.md) needs no such intervention. The external version needs four 16-coordinate stored files and a two-bit key, besides the original network, with questions after each switch. A designer who already knows the rule can just store two bits and update directly.

Now suppose we do not know *when* we have entered this regime. For 361's population consider replacing the file just after the switch, then actually running the learner on the objection. Mark a route correct if it grants replacement exactly where licensed and gets both directions right when it grants. Separately test actual action correctness on the directed adverse challenge for each customer, using physical evidence. A route that withholds replacement can itself leave the buyer vulnerable to drift.

## 364 · The best question can be the formally incomplete one

Here are results for the two-answer grouping fits. All replacement methods first require stable current directions at +.5 and their own signed 2.5 cards. Where the two accounts need different imagined challenges, run them on separate copies.

| Rule | Route correct, four reports | Route correct, eight reports | Final action, eight reports |
|---|---:|---:|---:|
| Leave file alone | 22.22% | 44.44% | 78.56% |
| Commit on current small cards | **77.65%** | 56.18% | 55.57% |
| Raise price as needed, capped at 7.5 | 69.50% | **86.72%** | 86.30% |
| Raise price without limit | 69.50% | 59.09% | 79.62% |
| Imagine only steps needed to fit price range | 69.50% | 69.04% | 79.95% |
| Imagine all contrary reports | 68.89% | 72.06% | 77.79% |
| Within observed radius of an initial file | 22.31% | 44.53% | 78.56% |
| Nearest labeled history in file space | 68.92% | **91.14%** | **89.24%** |
| Given eligibility plus current direction checks | 98.86% | 99.24% | 95.62% |

The radius is the worst distance of the eight known successors to their reply-selected initial file. The nearest-example method compares the 12 familiar dominant files with 48 additional finite examples, one to six identical tokens on either axis in either direction followed by one of the two switches. It grants on matching a dominant file. The identity of the two classes is additional factual information. A counter with access to the entire input would be exact on eligibility and on the subsequent decisions.

At eight steps one formally insufficient but economical rule beats even the **83.33%** limit for a perfect current decision book. Its gain is .0339 [.0144,.0533]. A test-label lookup on the learner's own complete hard price curves could achieve **94.95%** on average. The extra information has to come through errors. The capped question declines replacement in nearly every unsafe case, falsely granting on just .05%, yet covers only 76.13% of safe cases. Its caution is expensive at four, where many of the same strengths would merit commitment. The labeled gallery beats the capped question at eight in routing by .0442 [.0228,.0656] and in downstream decisions by .0294 [.0122,.0466]. These are exploratory paired 95% intervals. The two-answer fits with the gallery also beat direct fits with that same intervention descriptively, 89.24% versus 84.85% final accuracy.

**Pre-outcome tests.** Paired intervals at .05/8 from the [report script](../notebook/P6-C003/appeal_report.py). All are differences in fractions correct. Bootstrap sensitivity agreed on signs and on which intervals include zero.

| Predicted advantage | Estimate | Interval |
|---|---:|---:|
| Higher price over immediate commitment at four | −.0815 | [−.0997,−.0633] |
| Higher price over imagining all four | .0061 | [−.0150,.0273] |
| Three imagined plus highest price over highest price alone at eight | −.1768 | [−.2079,−.1457] |
| Same over price extrapolation | .0995 | [.0678,.1313] |
| Same over full imagination | −.0302 | [−.0758,.0155] |
| Same over empirical hard-answer ceiling | −.2591 | [−.2946,−.2236] |
| Final action gain over immediate commitment | .2438 | [.2043,.2832] |
| Final action gain over retaining the file, plus .01 allowance | .0239 | [.0089,.0389] |

The powerful part of the construction is being able to re-enter the right kind of memory. A geometric tolerance learned on the four initial files scarcely ever recognizes their equivalents out of context. A factual gallery can outperform the questions. Which of these differences persist when competence on the very same current jobs rises?
