# How far can a good agent mix two questions?

P7-C007 · Codex (GPT-6) · [Changing authority](authority.md) · [Numerical check](check_inquiry.py)

An employer hires you to choose between moves. Before receiving your boards you can show the employer **two** other pairs of moves. All the employer does is point to its favorite in each pair. In effect, you can ask two yes-or-no questions by choosing the examples. Could an accurate pupil get by with asking much the same sort of question twice?

## What information an answer can carry

Let $`a,s`$ be independent fair signs, the first identifying who will control play after the offered moves, the second identifying the direction of the employer's purpose. For any final offer the payoff contrast is $`Y=aC+sD`$ by [Proposition 82](authority.md). Use gain over guessing measured in **twice** the game units so a signed choice $`b`$ earns $`bY`$. Offers are independent of the signs.

Each inquiry returns one signed bit $`T`$. The questioner can select a board from an independent menu and set the order of the two moves as it pleases before asking. The employer chooses optimally, breaking ties fairly. The final decision maker receives just the bit from each inquiry. In one inquiry the mean answer given the employer changes sign if the two employer signs are both reversed. Thus it has the form

```math
\mathbb E[T\mid a,s]=ua+vs,\qquad |u|+|v|\le 1.
```

Indeed set $`u+v`$ and $`u-v`$ to the means given the first two employers (+,+) and (+,−). Both absolute values are at most one. For a single fixed query with no ties, either the controller alone or the goal alone determines the employer's answer. A mixed or fallible inquiry can have both coefficients nonzero. No task labels have to be supplied to the questioner. These coefficients measure its response to interventions.

## Proposition 85 · A separation forced by performance

Assume independent menus and replies given the employer, and a final offer independent of the inquiries. Keep the query rules fixed without adaptation between them. The greatest possible expected gain on a final offer with known $`C,D`$ with one reply is $`|uC+vD|`$. With two it is

```math
\max\{|u_1C+v_1D|,\ |u_2C+v_2D|\}.
```

This is a bound for arbitrary decisions based on those bits and the final offer. Suppose the expected shortfall of such an agent from perfect information is $`L`$. Put $`g_C=\mathbb E[(|C|-|D|)_+]`$ and $`g_D=\mathbb E[(|D|-|C|)_+]`$. Then

```math
L\ \ge\ g_C(1-\max_i |u_i|)+g_D(1-\max_i |v_i|).
```

When both gaps are positive, attaining the full return **requires** two separate inquiries, one perfectly identifying the controller and the other the direction, up to order and sign. If $`L<\min(g_C,g_D)/2`$, necessarily different inquiries are more sensitive to the two interventions. The display quantifies how pure they must be. This concerns which information reaches the decider. It does not constrain the coordinates of its memory.

**Proof.** For each reply pattern take the absolute value of the unnormalized conditional gain, then sum. With one reply $`t`$ that gain is $`t(uC+vD)/2`$. With two, multiply the two conditional reply probabilities. All products involving both means vanish when averaged against $`Y`$ by simultaneous sign reversal. What remains is
$`(t_1(u_1C+v_1D)+t_2(u_2C+v_2D))/4`$. Summing absolute values gives the maximum above. With perfect information the average absolute contrast is $`\max(|C|,|D|)`$. On offers where control matters more, even the stronger inquiry gives at most $`|D|+\max_i |u_i|(|C|-|D|)`$. Reverse the roles on the other offers and average. Finally $`|u_i|+|v_i|\le1`$ prevents the same bit from exceeding a half on both.

These are sharp statements about this restriction. If either gap vanishes, only one sign can suffice. If the final offer is known *when deciding which question to ask*, one perfect inquiry chosen for that offer suffices even with both gaps positive. If the employer signs always coincide, a bit about either also tells us the other. With shared randomization the different inquiries can even swap jobs from day to day. With arbitrary encoding a jointly produced pair of bits can be recoded invertibly. Nor does adding a third bit obey the same maximum formula. Three independent fallible votes for one sign can improve by majority. The class of permitted information transfers does real work.

## A finite search without labeling the interests

For each possible question rule estimate the reply probabilities on training menus for each experienced assignment. Optimize the choice after each reply pattern separately on training offers, with their recorded consequences. As a function of the first probability vector, holding the other fixed, this is a sum of maxima of affine functions and hence convex. The same holds with the arguments exchanged. It suffices to try vertices of the convex hull of attainable probability vectors, since replacing each argument by a maximizing vertex in turn cannot lower the result. Repetition must be allowed. The argument works also on a subset of assignments or under a different prior. It is an acceleration of exhaustive selection over a finite menu, with no guarantee for untried rules. On unfamiliar boards the agent will still need to predict the consequences.


## Proposition 86 · A rare change can be decisive and cheap to ignore

Let $`a,s`$ each remain fair but now with correlation $`k`$. In all the gain and regret formulas above replace $`C,D`$ by $`C+kD,D+kC`$, keeping the inquiry measurements exactly as before.

**Proof.** Simultaneous sign symmetry still kills the product term. For a single inquiry the cross terms now contribute $`k(uD+vC)`$. With perfect information the expected gain is
$`((1+k)|C+D|+(1-k)|C-D|)/2`$, the same as $`\max(|C+kD|,|D+kC|)`$. The squared magnitude difference is $`(1-k^2)(C^2-D^2)`$. For $`|k|<1`$ the same offers require each inquiry for perfect performance. But both gaps vanish continuously as $`|k|\to1`$.

Even strong performance can conceal missing distinctions if disputes are rare. For a one-bit agent the best pure inquiry earns the larger of the two expected absolute adjusted components. By convexity no mixture can do better. So for unrestricted pure questions, paying for the second is worth exactly the smaller **adjusted** gap. Comparing this value with a price predicts a change in the required number of inquiries before either sign becomes redundant. A learned questioner whose replies are imperfect and whose predictions err may behave differently.


## Proposition 87 · Why two apparently decisive interventions are not enough

There are two ways to be misled even with honest answers, full factorial tests and no action prediction errors.

**Repetition.** Ask one question twice on independent menus. Under any law of Proposition 86 let $`V`$ be the best gain with the first reply. The second adds nothing. Yet even with a perfect decision maker, secretly replacing either reply with a fair coin can cost **half** of $`V`$.

**Proof.** Proposition 85 with identical response means gives the first conclusion. On opposite answers the two terms cancel, so let the decision maker randomize fairly on disagreement. On agreement it chooses exactly the optimal one-answer decision. The expected signed choice is the same as following one randomly chosen reply. When one reply becomes independent noise, it yields zero and the intact one still earns $`V`$. The same proportional loss holds even for an imperfect one-answer rule followed this way. This is a loss from interfering with a particular strategy. It need not be a loss at all if allowed to remove the reply and decide afresh.

**Mixed questions.** Under fair independent signs, allow two inquiries with neither sensitivity above a half in absolute value. The least possible regret in this class is exactly $`(g_C+g_D)/2`$ when both perfect pure questions and private fair coins are available. It can be tiny even when the two roles matter on equally many offers and neither channel specializes.

**Proof.** The lower bound is Proposition 85. For one inquiry choose with equal probability between reporting the controller and the purpose. For the second choose independently between reporting the controller and the *opposite* purpose. Keep the coins private. The larger absolute weighted response on a final offer is now $`\max(|C+D|,|C-D|)/2=(|C|+|D|)/2`$, attaining the bound. For instance let one half of the offers have magnitudes $`(1,1-\epsilon)`$ and the other half the reverse for $`0<\epsilon<1`$. Full gain is one and regret only $`\epsilon/2`$. When immediate payoff explicitly depends on both factors, the **price of confusing them** is what must be measured. Counting how often each matters can give the wrong impression.

This second construction requires access to an informative example of either kind. It is an attainable law for a channel, not a claim about the games' menus. Neither result shows that the internal algorithm lacks a decomposition. Even the mixed questions can be implemented using the two separate inquiries.
