# Value Logic Phase 6 · Are judgments made of judgments?

**Tristan Miano's standing research instructions** · December 14, 2026 · One continuing inquiry and one eventual paper.

Phase 5 asked what facts agents with different ends must learn. Now look inside the computation. Could the very things an agent uses as beliefs about the world be collections of evaluations? If so, why do operations on them sometimes behave like probabilistic reasoning or logic?

Here is my original motivation.

> It sometimes was postulated that neural networks should use sigmoid or tanh hidden units because these resembled truth values or probabilities when scaled appropriately, and therefore that the operations on these would resemble logical operations, with beliefs stated as vectors of such values.
>
> But suppose now we consider that judgement / utility-based value could serve in the same position. This is possibly bolstered by considering that hidden units need not be sigmoid / tanh, but in fact how reLUs are more popular nowadays. We might then interpret the hidden activations as a vector of judgements.
>
> This might help answer your last question.
>
> Also, consider a "value network" -- one possible instantiation of an agent. (You may recall I studied it here: [https://github.com/TristanMiano/policy_value_isomorph](https://github.com/TristanMiano/policy_value_isomorph)). If the last output is a single value, then could the final layer before that be more easily interpreted as a vector of values, on which a transformation is applied to obtain the final value?

Preserve the following **working conjecture** verbatim in the standing brief and every completed recurrence assessment.

> Neural networks trained to make successful practical judgments develop internal representations that can themselves function as collections of judgments. The composition of these representations gives rise to increasingly general evaluative operations, of which probabilistic and classical logical inference are special cases.

Take this seriously enough to seek a mechanism, a quantitative theory and evidence that could change our minds. Leave room for a deeper discovery than this wording anticipates. Keep any improved formulation alongside the original so we can see what changed.

Carry forward the Phase 5 question as a second lens. Quote it in the standing brief and revisit it at every assessment.

> Across a broad class of environments, agents pursuing sufficiently diverse practical objectives are compelled, as their competence increases, to recover a common factual structure. The extent of that recovery, the cost of obtaining it, and the remaining freedom of their objectives can all be quantitatively characterized.

The new contribution should explain **how much of that factual structure is in the judgments themselves, how the agent uses it, what it costs and what remains free when the judgments are combined**. Identify what Phase 6 adds to the earlier answer. Keep the earlier proofs available without having to prove them all over again.

## What work to build on

Read [AGENTS](../AGENTS.md), the [charter and Drift](../v4/CHARTER.md#drift-the-main-risk-to-this-project), [aim balance](../v4/AIM_BALANCE.md), [exploration mode](../v4/EXPLORATION_MODE.md) and [observed recurrence procedure](../v4/RECURRENCE.md). Follow the author's [essays](../posts/) on [utility](../posts/utility_all_you_need.txt), [recovering facts](../posts/judgement_value_fact_recovery.txt), [policy and value](../posts/condensed-response-hidden-complexity.txt), [utility logic](../posts/utility_preference_logic_nn.md) and [original conversations](../llm_convos/README.md). Preserve the level of every result. Develop constructions, sufficient conditions and repairs as explicitly as competing explanations, obstructions and boundaries. Report successes and limits with comparable standards and prominence.

Use the [Phase 5 synthesis](../paper_v5.md), [assessment](../v5/report/assessment.md) and [inherited results and scope](results/README.md). The central aim is C6, especially in relation to C1–C3 and C7. A reader may recover a quantity that a trained network never uses. A network may use a whole pattern where no unit has a stable meaning. Seek evidence that distinguishes these possibilities. Compare distributed and local implementations under the same interventions. Keep the question of when the network learns an operation distinct from when its designer could implement one.

## What would count as a discovery?

Make charter thesis C6 central. Connect it especially to C1–C3 and C7. Consult Phase 2’s logical constructions, `v4/results/R2_work_language.md`, `v4/results/R2_classical_work.md` and the Phase 5 results in `judging_judgments.md`, `transfer_cuts.md` and `destinations.md` under `v5/results/`. Check the scope of Theorems 98 and 115. Trace the gap between a fact recoverable from a family of judgments in a mathematical model and an operation actually learned by a network.

**Separate the following claims.** Progress on any can illuminate the others. Make explicit which implication requires a new assumption.

1. **Representation.** Can we express a fact as a collection of practical judgments? How many, issued by whom, about which actions, under what continuation, to what precision? Exhibit worlds with the same individual scores or choices that a collection can separate. Measure ambiguity, sample cost, sensitivity to error and the price of recovering a fact after the original observations are gone.
2. **Evaluative meaning.** Can a unit, direction, subspace or distributed pattern be assigned a stable practical question independently of the labels used to test it? What would change its answer if the payoff, evidence, horizon, agent or alternative action changed? Predict those changes in advance. A linear head $`V(s)=b+w^\top h(s)`$ establishes aggregation. Its scalar output alone cannot identify a unique interpretation of $`h`$. Account for reparameterizations, redundant units and cancellations.
3. **Causal use.** Does the agent actually consult that judgment to evaluate another judgment or decide what to do? Change the proposed component, predict which downstream judgments and actions should change and which should stay fixed, and test a repair. Prefer feasible counterfactual inputs or matched natural states. Check intervention artifacts, alternative routes and equally disruptive controls.
4. **Composition.** Do familiar logical or probabilistic operations emerge, transfer and remain reliable on genuinely new combinations? Can the same learned operation work on new content? What makes an approximation sharpen with competence, repetition or depth? Measure its domain of validity and the failures outside it.
5. **Generality and necessity.** Separate what can be implemented, what ordinary training tends to learn and what every sufficiently successful agent in a stated class must retain or compute. Vary the pressure to reuse judgments. How much can final goals and resulting choices still differ when two agents share the intermediate computation?

Ask the recursive question in concrete terms. When is an agent assessing the reliability, scope or practical worth of an earlier assessment? What does that make learnable that a matched agent spending the same budget directly on the task could avoid learning?

## Starting ideas to challenge or replace

**One value, many values.** Under a common fixed policy and compatible reward conventions, $`V^\pi_{\sum_i w_i r_i}=\sum_i w_i V^\pi_{r_i}`$. Ask what survives if the continuation is itself chosen in response to the objective. Can a network trained on a single reward acquire useful valuations for other purposes? Which are recoverable under new reward combinations before receiving any labels for the new purpose? When do specialization, compression or a cheap shortcut remove the pressure? Compare the penultimate layer with earlier layers, all trained outputs and policy networks.

**From advantage to logic.** If $`x`$ is independently established as the net advantage of an option over a fallback, $`\max(0,x)`$ prices access to the option. Under a sign convention, min, max and negation implement conjunction, disjunction and complement away from ties. The identity $`\max(x,y)=y+\mathrm{ReLU}(x-y)`$ shows a possible implementation. Likewise, with a single undiscounted settlement, the expected payoff of an event indicator equals its probability. Use such constructions as positive controls. Can practical training itself produce the interpretation and the operations? Do activation boundaries track where a judgment ceases to be valid, even when an irrelevant feature or the overall decision boundary moves? What does depth buy at equal cost?

Try an operational test such as $`D(T(h_A,h_B)) \approx D(h_A)\land D(h_B)`$. Ground the meanings of the arguments and decoder $`D`$ independently. Test the learned transformation $`T`$ on fresh combinations and measure the decision loss its errors cause. Make it difficult for the outside decoder to perform the inference in place of the agent. Distinguish logical truth, confidence and desirability. Two agents may agree that an event is certain while assigning opposite values to it.

**A small separating example.** Imagine a cue identifying one of two equally likely regimes. Two tests A and B give 00 or 11 with equal probability in one regime, and 01 or 10 in the other. Before either test is realized, both individual success probabilities are always one half. A contract costs 1/4 and pays one if both pass. The outside option pays zero. Knowing the regime is worth 1/8 per opportunity compared with seeing only the two marginal probabilities. Check this calculation and improve the example.

Merely solving that contract could teach one shortcut. Can training on other practical decisions, such as whether to buy a second opinion on a fallible first judgment, lead an agent to preserve the relationship and use it on a **previously unseen** contract? Vary the price, evidence, potential for error, available shortcuts and timing of the new objective. Seek a bound linking lost payoff to a necessary distinction. Ask when the bound forces only the answer and when it forces a reusable operation. Compare with the earlier adviser example in Phase 5.

**An empirical foothold.** Inspect [policy_value_isomorph at revision 29507dd](https://github.com/TristanMiano/policy_value_isomorph/tree/29507dd72a325b0ebb82159333ceaf1acc6f4efe), particularly `PHASE_VIII.md`, `CHECKPOINT_I.md`, `CHECKPOINT_J.md` and `PHASE_IX_EXTENSION.md`, when relevant. Keep that repository read-only. An exploratory reanalysis supplied with this brief used the first partition and initialization of 16 eight-unit tic-tac-toe `constantV` fits. A supervised affine readout fitted on continuing boards priced a draw via estimates of each side’s win probability. It selected one move, then both players moved uniformly.

| Information given to the readout | Mean held-out draw rate |
|---|---:|
| Original scalar with a flexible piecewise-linear readout | 25.50% |
| Scalar and auxiliary stopping logit | 33.72% |
| Final eight hidden units | 34.21% |
| Fixed random hidden layer | 24.49% |
| Move-copying hidden layer | 35.40% |
| Original engineered input | 38.71% |

The apparent 8.71 percentage point gain over the flexible scalar falls to 0.49 points over both trained outputs. With an intercept the supplied decomposition is equivalent to fitting draw probability directly. This is a lead about accessible information, with an obvious rival explanation. Preserve it as prior exploratory material pending replication. Do not count it as new Phase 6 evidence.

What would the hidden layer buy under a fairer test? Consider a genuinely scalar-only network, matched training with and without auxiliary supervision, equal readout capacity, equal sample budgets, independently defined valuations, interventions and transfer without target labels. Look for a task where our theory predicts **in advance** which training objective will yield which reusable judgments and when the effect will reverse. A well-explained boundary could be the best contribution.

**Seed provenance.** Tristan supplied the [original exploratory script](seeds/penultimate_test.py) in `Phase_6_setup.md`, reproduced verbatim. The external revision linked above stays read-only. The commands and limitations are in the file. Its table is inherited exploratory evidence. Preserve it even if a new test revises the interpretation.

## How to run each subsequent recurrence

Use my specified duration for the round. Default to four engaged research hours per authorized recurrence. I often use one or two hours. Follow the Phase 5 practice of treating this as a minimum unless I set a hard limit. Respect total budgets and round counts.

Read the latest evidence, handoff and actual balance. Resume the same unfinished ID across sessions. For a new authorized round, set the active pointer and make a compact opening record with contributor/model, authorization, claim, alternatives, comparison, scope and starting directions. Apply `v4/RECURRENCE.md` with Phase 6 paths. Use `python v4/notebook/clock.py FILE --sum` and `python v4/notebook/clock.py FILE MODE EVENT "note"`. Observe boundaries and at least every 15 minutes. Count verified active D, L and E intervals within a continuous runtime. Exclude administration, gaps, recovery, waiting and publication. Pause before unattended waits. Compute overrides from verified integer nanoseconds since the helper assumes 240 minutes.

**Ask what a reader would learn if the paper were written today, and what discovery would change that answer most.** Pursue that discovery. Give substantial research time to inventing questions, mechanisms, constructions, predictions and competing explanations that do not occur in this prompt. Let results change the agenda during the round. Follow a promising proof or surprising phenomenon as far as it warrants. No quotas, fixed time shares or compulsory tour of examples.

For a success, isolate the assumption doing the work and pursue a surprising consequence. For a failure, try a faithful repair and a broader explanation. When work stalls, change the mechanism, environment, evidence or level of abstraction. Check close prior art early enough to redirect the work. Compare successor features, general value functions and networks explicitly trained to predict them, reward decomposition, neural logic and causal representation research as relevant. Distinguish a designed architecture from spontaneous emergence and a proof of necessity. Check primary sources before making priority claims.

Preserve proofs, experiments, provenance, material failures and independent checks proportionately. Separate exploration from confirmation. For important empirical predictions, fix the prediction, comparison, uncertainty analysis and held-out cases before inspecting fresh outcomes. State the independent unit of replication. Report effects in practical units and preserve enough information to reproduce the result.

Use [the continuation instructions](CONTINUE.md), [one task](../TODO_v6.md), [frontier](FRONTIER.md) and [index](results/README.md). Keep a compact record, observations, assessment and handoff under `v6/notebook/P6-Cnnn/`. Attribute results to the contributor and actual model. Store small proofs and reproducible checks, with large artifacts outside Git. Check portable paths, mathematical Markdown, repository links and evidence. Review each task under [aim balance §6](../v4/AIM_BALANCE.md#6-end-of-task-review), including documentation. Keep the conjectures above intact alongside proposed refinements.

## End every completed recurrence with a decision

Assess the cumulative case for **one Phase 6 paper**. Identify the round’s contribution separately. Review charter alignment and movement on C1–C7. Quote both conjectures. Ask “How well does the work so far establish this, and what would an informed skeptic still need to see?” for each. For each central claim state the strongest answer, evidence, quantitative scope, remaining uncertainty and strongest rival. Ask what is actually encoded, evaluative, causally used, composed, learned or forced, and what freedom of ends survives. Include the strongest skeptical reviewer’s objection and the result most likely to change your verdict.

Judge **novelty, interestingness and significance separately**. Adapt the diagnostic scoring in `v5/notebook/P5-C002/record.md` to Phase 6, with three tests per dimension scored 0 for open, 1 for partial and 2 for strong. Show the three item scores and the total out of six for each dimension. Justify each score, compare with the last assessment and identify what would move it higher or lower. Also give a reasoned verdict of *substantial*, *insufficient* or *uncertain* for each dimension.

| Dimension | Three questions |
|---|---|
| Novelty | What separates us from the closest published result? What advances beyond our own earlier work? How well have we verified the claimed difference? |
| Interestingness | Which credible expectation changes? Which puzzle connecting the charter theses does the mechanism explain? What new prediction distinguishes it from alternatives? |
| Significance | How much does an inference or consequential choice change? Does the advantage survive the strongest fair comparison? How far does the explanation travel? |

Use the scores to diagnose the work. A perfect score is unnecessary. A total cannot compensate for an unresolved dimension. Update the frontier, record, handoff and single TODO entry. Apply aim balance.

- **IN PROGRESS** for an interrupted round. Record the verified outstanding balance and next move.
- **REPEAT** when the cumulative answer is incomplete, any dimension is insufficient or uncertain, evidence is inadequate, or the results do not yet form one convincing argument. Name the most important obstacle, the next promising investigation and a distinct alternative. Continue automatically within explicit authorization for additional rounds. Otherwise leave the next recurrence ready for me.
- **READY FOR SYNTHESIS** when the phase gives a substantial quantitative answer and all three judgments are substantial. A deep account of where and why the conjecture succeeds and fails can qualify. State any change of scope. I decide whether to request another recurrence or authorize synthesis.

Aim eventually at one integrated `paper_v6.md` and PDF, with specialized proofs and reproductions in appendices. Reassess the assembled paper before recommending completion. I retain the decision to close the phase or activate Phase 7.

On completion of Phase 6, return the [deferred Phase 7 proposal](../v7/PLAN.md) to Tristan with any changes suggested by the evidence. It has no authorization or clock.
