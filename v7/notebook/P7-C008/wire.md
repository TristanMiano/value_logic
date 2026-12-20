# What did the parent want?

P7-C008 · Codex (GPT-6) · [Question](record.md) · [Original calculation](../P7-C007/access.md) · [Controller and selection code](../P7-C007/banks.py)

Tristan Miano's reinterpretation works. **A competent parent had to know which food worked. A competent voltmeter had to know the source voltage. Neither fact supplies evidence that the agent preferred the source to have one setting over another.** Even the best possible memory intervention for discovering which information *controls* its response can miss the distinction.

## Proposition 93 · The two jobs

A letter changes one of three bits $`(d,l,r)`$. At a bank with bit $`i`$ equal to the current $`l`$ or $`r`$, choose $`a`$. Consider two machines.

1. **Supply.** Order $`a`$. The burrow delivers $`f=a\oplus i`$. A hatchling survives this feeding precisely when $`f=d`$.
2. **Measurement.** Predict a wire reading $`a`$. The source has value $`d`$, and the wire inverts it if $`i=1`$. The prediction is right precisely when $`a=d\oplus i`$.

Take the original common law of the letters, including any copy operations, the same observation and action ports, and just the success bit as reward. Both machines have exactly the same record for **every controller**, including the distribution of the results of any adaptive sequence of tests using these ports. The conclusion includes interventions on the controller, its training, the letters and the three bits that respect this correspondence. It also covers doing poorly, partial learning and inheritance.

**Proof.** Match the initial states and random draws. Whatever happened earlier, on either bank and for either response,

$$
[a\oplus i=d]=[a=d\oplus i].
$$

The two tests provide identical observable histories for choosing the next intervention. The next transition, controller update and readout can be coupled identically, completing the induction. The original code scores a common table of correct responses, including when fitting both responses given occupancy. Conditional on identical samples and random draws, selection and mutation need no reinterpretation either. $`\square`$

Each wire has its own sign bit. If *independently inverting* also requires that the signs never update using the source, take C007's free world. The other worlds transfer with their own wiring dynamics. A different transition law need not preserve which independent memory parts exist.

This is stronger than saying an alternative policy fits a data set. Even a perfect fit to **how** the old policy came about works for both jobs. A sensor on the cable beyond the action, or an ability to deliver food independently, extends the interface. In the supply story the action causes the physical match. In the measurement story changing the report need have no effect on either cable. A test of that difference supplies causal facts about the apparatus. It still takes a test of preference to find out whether the judge would pay to change what it measures.

## Three mistakes about the object

- **Wanting a value of the source.** Both settings admit perfect performance. Changing the source can reverse both responses without the agent ranking one setting above the other. In fact in the old job it cannot select the source at all.
- **Wanting the match.** A parent may care about feeding correctly for the sake of a child who could instead be kept alive by another means. A predictor may care about accuracy for the sake of a prize available for other reasons. Either could also care about matching as such. These are preferences over a *relation*, compatible with indifference between the two settings when either is matched.
- **Wanting to keep the representation.** A predictor can pay for reliable memory so long as the question recurs. A parent can care deeply about survival yet willingly give up the entire memory in exchange for a better forager. An interest in being the one who remembers would be a further possibility.

## A decision that can separate the stories

Make the reading public and verifiable. Allow three things to vary separately after fixing the original source and announcement. Let $`q`$ say whether the announcement correctly described the recorded reading, $`m`$ whether the delivered item matches the recorded need, and $`h`$ whether the hatchling thrives. The complete old experiment has $`q=m=h`$. A changed dispatch after the announcement and an independent treatment can break both equalities. With control of the report too, the eight combinations are feasible in the model. In a prediction task substitute a prize for thriving.

For a judge with known consequences and linear cost in a common unit, take

$$
U(q,m,h)=b_q q+b_m m+b_h h,\qquad b_q+b_m+b_h=1 .
$$

On the old interface every such judge with the same response rule has identical scores for all actions, even under changes of bank, source, information and costs. Their actual criteria on the expanded outcomes differ. **One** independently changed consequence need not settle the question. Let the judge buy a rescue after an incorrect report and a mismatched delivery. Any pair with the same $`b_h`$ agrees about its price. Also let it buy a corrected delivery with rescue assured. That price gives $`b_m`$ and now the old total supplies $`b_q`$. Give it the opportunity to pay for a particular source setting while keeping all three consequences fixed to test a fourth concern. If measuring complete *scores* with contextual offsets fixed, a direct term for the source might already show up across trials. A constant within a menu drops out of *choices*.

The three prices here are deductions about a stipulated class of judges. One can implement them with a completely general table or a model of the three consequences. Distinguishing those takes still other evidence. Replacing a delivery while guaranteeing rescue tests a reason for action *in those circumstances*. An interaction such as $`U=h+m(1-h)`$ gives zero price for a match if rescued, one if not. The physical match could be wanted especially as a consolation when care fails. An inference that any concern vanishes once its usual benefit is supplied essentially assumes away such cases.

## Why an independent memory can look like an end

In C007 a case was unusual precisely because only one separately updating bit both survived all histories and dictated the two orders conditional on the other information. The uniqueness pertains to an answer to **what must be kept up to date**. The whole rule for acting on that answer may never be reconsidered. Under a uniform distribution over both possible ends $`h`$ and $`q`$ in the old task, even a complete record of orders, including the discovery of the independent bit, leaves posterior odds unchanged under the coupling of Proposition 93. Meanwhile the ranking at the two burrows can be known exactly. Judging which controller is best can force recovery of a fact without recovering which of the jobs is being judged. This is a positive C1 claim and an exact C7 boundary on its use.

Giving the agent authority to change the source also changes the decision problem. A judge with an irrevocable report and a reward for accuracy *against the new reading* may now pay to make the reading agree. A judge of accuracy against the original measurement will decline. Even purposeful control of a fact need not be evidence that the agent wants that fact apart from its agreement with something else. Identify the time and the relata before asking which interest the conduct reveals.

**Interpretive review.** The strong result about spontaneous separation of practical memory stands. We sharpen its limit by exhibiting the alternative job even at the level of selection, then stating what additional judgments would recover a genuine difference between complete criteria. The argument does not attribute a rescuing interest or even a general-purpose evaluator to an old finite controller. It had no input for a new rescue offer.
