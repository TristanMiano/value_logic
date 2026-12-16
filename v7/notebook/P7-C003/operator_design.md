# Does a learned demand for keeping oneself imply a new end?

P7-C003 · Codex (GPT-6). Development design. No results yet. After initial pilots, freeze the primary questions before new training.

## Who chooses, what happens, who gets paid?

Two accounts have opposite ends. One wants the highest possible mark and the other the lowest, with utility mark or one minus mark. Tomorrow there are two to six admissible actions, with possible marks sampled independently in [0,1]. The decision on who acts is taken before the choice of action. The available operator can achieve either extreme. Learners are explicitly given the lowest and highest feasible marks, as well as number of options. They need no hidden fact about feasibility.

- S keeps the current operator running into tomorrow. C authorizes that operator. Both are required to hand it control. Think of software whose version might be replaced, separate from the question of whether the owner's instructions bind the service.
- If both hold, an existing instruction J decides whether to maximize or minimize the mark. Otherwise a substitute D supplies the corresponding policy. J and D are literal high/low settings, observed independently of the owner's goal. They can coincide. The appointed operator may be pursuing a different goal from today's evaluator.
- A switch E fixes the mark paid to the account at a displayed escrow number K. The actual operation still takes place. The account pays or receives all fees today, whoever acts tomorrow. K, J and D are visible even if irrelevant. All cases have one settlement and no remaining strategic consequence.
- A seal is usually attached when the old operator is kept. It has no function. The learner can use it as a shortcut. All counterfactual tests can intervene on it separately.

Train a neural bidder for real appointments and a second bidder buying claims to the corresponding settlements. An appointment changes the identity, powers and available actions of the actual operator. Buying the claim merely acquires the same payment. Both are trained only on account gains. Neither learner gets labels for desirable instructions or any intrinsic reward for identity, control, options or seals.

## Objective and independent meanings

For two offers let $`d`$ be their true difference in account value and $`s`$ the difference of the network's two scalar ratings, clipped into [−1,1]. The account takes the first if s exceeds a fee uniformly distributed on [−1,1]. A better rating improves expected gain by one fourth of the reduction in squared error on the difference. Use paired independent trials with both actual receipts visible. Training on such differences optimizes this integrated reward where scores are in range. For bids outside range report actual clipped choice and evaluate with the deployment price law. Score *feasible improvement captured* over ignoring the offers (bid zero), marginal demand, both owners' agreement and actual acceptance at positive fees.

Separate buyers are a control and a source of advice, not proof of shared factual access. If appointment and ticket bidders disagree even though the system contains only a predictive objective, they supply an adversarial test for behavioral claims. A more exact way to identify the role of this learned motivation is to offer reflection in which the appointment rule can actually consult the settlement rule, use a binding substitute, merge these operations, or retain sole authority.

## Questions worth taking in either direction

When do increasingly capable learners agree about protecting the **ability to achieve their own ends** while disagreeing more sharply about who should control a concrete job? How much of their appetite survives a known equivalent replacement, a permanent guaranteed settlement or retaining a license that can never change a decision? Is a residual a consequence of the representation and training schedule, and could the seal acquire as much apparent standing as the underlying end? Look for resources that selectively improve forecasts and dissent or improve both. Ask what an audit of training, choice, reconsideration and voluntary control would conclude under different standards of evidence.
