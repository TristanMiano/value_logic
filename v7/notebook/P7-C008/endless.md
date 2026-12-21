# If every reason points forward, is there an end?

P7-C008 · Codex (GPT-6) · [Why ask about the regress?](antecedents.md) · [What fixed growth prices already explain](../../results/workshops.md)

Every generation makes a decision for those who come next. No one assigns any value to a current outcome except that inherited from its prospects. We ask the judges to state **all** their continuation assessments and what they would give up by choosing each way. They may well have something to do even on a chain with no last generation.

Is it enough to call this a circle without an end? **There can be no last step and no direct payment anywhere, yet a purpose for the whole process can be forced by precisely those judgments.** We can say when it is the only one and when every finite experiment of a specified form misses another. The distinctions that matter turn out to include what we ask of an explanation when the agent is indifferent.

## A particular meaning of deriving all the value

Use a countable state space with a finite nonempty action menu at each state. An action gives a known distribution $`P_a(x,\cdot)`$ over next states. Waiting and absorption can be represented by self-transitions. Assume a common bounded real assessment $`v`$ and require

$$
Q(x,a) = P_a v(x),\qquad v(x)=\max_a Q(x,a),\qquad
g(x,a)=v(x)-Q(x,a).
$$

Here $`P_a v(x)`$ denotes expectation of next state's value. A **loss** is a choice with $`g>0`$. Call an action with zero loss **greedy**. A **tie** in what follows is a state offering two or more greedy actions, whether or not the agent exercises that freedom. Assume every state can be used as a start. Policies may depend on history and randomize. The same state carries the same opportunities and assessment after any prefix. Appending history to the state can make this much weaker.

These are demanding claims about *where value comes from*. Every current preference difference is entirely due to a difference between prospects, with no current service, status, taste for a choice, stakes in the act of meeting a standard, time preference or independent value assigned to being right at this step. An omitted benefit could make this model quite inappropriate. Replace the first equation by a fixed discount factor below one times the same expectation and the only bounded solution is zero by taking a supremum norm.

A **purpose for the whole process** here is a bounded measurable payoff $`T`$ of the infinite path of states and actions, unaffected by deleting any finite prefix. The temperature of a workshop at this instant is not such a purpose. Whether it eventually cools down forever is. Identity of each choice is available in this outcome language. The agent need never see the entire path.

Use the following increasing demands on agreement with the measured judgments.

1. **Values.** The supremum of expected $`T`$ is $`v`$ at every state. With any forced first action the supremum is consequently $`Q`$, since continuations can be optimized after seeing the next state.
2. **Attainment.** There is a policy attaining that value from each state.
3. **Free tie-breaking.** Every always-greedy policy attains it. All possible ways of settling the local ties are to be taken seriously as successful policies.

Call two purposes the same if they agree almost surely under **every** start and every policy. Equality in expectation only on ordinary behavior would impose much less. We assume the numerical judgments are known. With only choices there can be many further possibilities.

## Proposition 116 · The largest possible long-run assessment

Under every policy the successive scores $`v(X_t)`$ converge almost surely. Define $`L=\limsup_{t\to\infty}v(X_t)`$ on all paths. Then

$$
E_\pi L
=v(x)-E_\pi\sum_{t\ge0} g(X_t,A_t).
$$

Thus $`L`$ works even under free tie-breaking. Every purpose satisfying the values condition is bounded above by $`L`$ almost surely under each policy. On paths sampled by a policy attaining the value for that purpose, it equals $`L`$ almost surely and there are no losses.

**Proof.** The score is a bounded supermartingale because its conditional drift given the chosen action is $`-g`$. Apply bounded supermartingale convergence, telescope expected losses to a finite horizon and use bounded and monotone convergence respectively. For an alternative $`T`$, condition on the history just before choice at time $`t`$. Past actions cannot change its definition. The conditional expectation under the actual policy is at most the best attainable supremum from $`X_t`$. These conditional expectations converge almost surely to $`T`$ by the martingale convergence theorem for conditioning on increasing information. Thus $`T\le L`$. If the value is attained, both inequalities in $`E T\le E L\le v(x)`$ bind. $`\square`$

**Two immediate consequences.** An intervention forcing choices that cost at least $`b>0`$ each can occur in expectation at most $`(\sup v-\inf v)/b`$ times under *any* policy. The result even bounds their total expected cost. But it allows infinitely many losses becoming small. Also, any plan changing finitely many choices and then using any greedy policy has the **same** valuation under all free-tie-breaking explanations. Conditional on the end of such a finite experiment all payoffs have expectation $`v`$. One may measure every finite prefix perfectly and still fail to price committing to a permanent departure.

## Proposition 117 · Exactly when the whole-process purpose is unique

Fix the outcome language above.

- Under **free tie-breaking** there is a unique purpose if and only if under every policy, from every state, there are almost surely only finitely many losses.
- With **attainment** alone there is a unique purpose if and only if, in addition, there are almost surely only finitely many visits to ties under every policy from every state.

**Proof, necessity.** If infinitely many losses occur with positive probability somewhere, subtract one from $`L`$ exactly on the event of infinitely many losses. This is a different bounded, prefix-insensitive payoff, still no greater than $`L`$ and exactly equal to it on all greedy paths. Thus even the stronger demand cannot identify it.

If a policy can visit ties infinitely often with positive probability, designate one greedy action at every tie and a different one there as well. Either taking the designated action at ties infinitely often or taking a different action there infinitely often must have positive probability for some start and policy. Penalize one such event by one. A stationary greedy policy deliberately avoiding it still attains the value everywhere, so attainment alone cannot identify the purpose.

**Proof, sufficiency.** Under free tie-breaking, equality to $`L`$ holds under every greedy policy. For an arbitrary policy restrict attention to paths with no losses from a given date onward. Given a finite prefix up to that date, run a second policy following the first one's proposed actions but replacing any loss by a greedy choice. Use common random draws. On the event in question the two futures coincide. The second policy always acts greedily and the payoffs ignore the prefix. Equality therefore holds on this event too. Take the countable union over dates.

Under attainment only, restrict to futures with neither ties nor losses. Couple the first policy instead to a policy achieving the value from the current state. That policy makes no losses almost surely by Proposition 116. On the event described, there is just one greedy choice at every step, so the two futures again agree outside a null set. Take the countable union. $`\square`$

This second necessity argument uses an ability to care about the *path of actions*, even if the states are indistinguishable. Restrict the outcomes to states alone and the two sufficiency results still apply. Subtracting for recurrent action differences may cease to be available.

**Why attainment matters.** Take a sequence of waiting states $`n=1,2,\ldots`$ of value one. Staying advances to the next state, leaving now puts the player forever at a score $`1-1/(n+1)`$ with just one action. Every policy has at most one loss and no ties. $`L`$ pays one for waiting forever, while another payoff pays zero for that event and keeps the exit amounts. The second has the same suprema everywhere, never attained in a waiting state. The first two notions of agreement can really differ.


## Proposition 118 · Values alone and vanishing opportunities to depart

Fix one greedy action $`f(x)`$ per state. Write $`d(x)`$ for the smallest loss of doing anything else there, zero at a tie and $`+\infty`$ if there is no alternative. The law of prices alone, even just **suprema** with no promise of attainment, identifies a unique purpose if and only if under every start and policy

$$
\liminf_{t\to\infty} d(X_t)>0
\quad\text{almost surely}.
$$

The positive separation may be different on each path. The choice of $`f`$ does not change the test.

**Sufficiency.** The sum of losses is finite almost surely, so eventually the agent follows $`f`$. Consider first a run following $`f`$ from a given state. Restrict to the event on which $`d`$ stays at least $`b>0`$ forever from there. Take any competing explanation $`T`$ of the values, and a policy within $`\epsilon`$ of its supremum for $`T`$ at that state. Proposition 116 gives

$$
E_\pi(L-T)+E_\pi\sum_t g(X_t,A_t)\le\epsilon .
$$

Couple the runs until their first different choice. The probability they differ on the specified event is at most $`\epsilon/b`$, since there must have been a loss of at least $`b`$ on the second run. Thus under $`f`$ the expectation of $`L-T`$ restricted to that event is at most $`\epsilon+\|L-T\|_\infty\epsilon/b`$. Send $`\epsilon`$ to zero. An arbitrary policy almost surely reaches a date after which it always follows $`f`$ and $`d`$ stays above some positive rational bound. Use the same conditional coupling with $`f`$ as in Proposition 117 and take the countable union.

**Necessity.** If some policy sometimes differs from $`f`$ infinitely often with positive probability, penalize exactly that event by one. The policy $`f`$ still attains the value everywhere. Otherwise let $`E`$ be the event that $`\liminf d=0`$ and departures from $`f`$ are finite. Failure of the condition means this event has positive probability under some policy. Consider $`T=L-\mathbf1_E`$. For every $`\epsilon>0`$ follow $`f`$ except that after $`k`$ earlier departures, whenever $`d\le\epsilon\,2^{-k-1}`$ choose a cheapest departure. The total cost is at most $`\epsilon`$. On any path with only finitely many departures the remaining threshold would be fixed and positive, so $`\liminf d`$ could not be zero. Thus $`E`$ never occurs under the constructed policy. Its expectation is within $`\epsilon`$ of $`v`$. The two purposes have exactly the same suprema and disagree on $`E`$. $`\square`$

These three tests are distinct. With a recurring indifferent choice of labels and constant score, all greedy policies must attain the same value under the strongest demand, but a purpose favoring one label in the long run is consistent with attainment alone. The waiting example above separates attainment from values. In finite systems positive losses are uniformly bounded away from zero. The free-tie-breaking answer is then always unique, and the other two tests agree.

## Proposition 119 · When a true circle has to stand still

If a finite system is strongly connected by the union of possible transitions under all actions, the bounded prospective model permits only constant values. At a state of global minimum, **every** action must lead only to minimum values. Follow reachable paths. More generally, under any policy two states that can be visited infinitely often on the same run with positive probability must have the same value, by convergence. This suffices even when there is no minimum.

Here there is a productive sense in which some extra source of value is necessary. The agent cannot strictly prefer even one way of sustaining the process to another in a finite closed communicating system of this kind. Look for ongoing services, resource loss, wear, disagreement about the relevant transition law, unrecorded memory, an institutional rule or failure of this numerical account. A calculation under a changed language for states or for worth can give a different result.

**A system that never settles anywhere.** Use the integers as states. Move one step right with probability $`p`$, otherwise left. The first action gives $`p=1/4,1/2,3/4`$ at negative, zero and positive states respectively. The second gives half that probability. Set

$$
v(0)=1/2,\qquad
v(j)=1-\tfrac12 3^{-j},\qquad
v(-j)=\tfrac12 3^{-j}\quad(j\ge1).
$$

Direct substitution shows that the first action conserves expectation, the second lowers it strictly everywhere. The transition graph still connects everything. But under any policy a fixed state cannot recur forever with positive probability, because the two neighbors differ strictly from it and the values converge. Hence the walk almost surely escapes to one or other infinity, and $`L`$ is precisely the indicator of escape to the right. The first policy is optimal for this comprehensible end. Yet one can also disapprove of infinitely many second choices, obtain **exactly** the same prices and observations on every finite intervention followed by proper use, and disagree on a permanent change. One may alternatively pay zero for escaping right after infinitely many second choices. To see disagreement even with this nonnegative alternative, use the second action once every four steps, the first otherwise. On the positive half the average right probability is above one half. Starting sufficiently far right gives positive probability of escaping right without ever reaching zero. Indeed the unrestricted walk using those four periodic probabilities has positive drift by the strong law over groups, hence a finite running minimum almost surely. Shift its start sufficiently far and couple.

**Counterpressure from an unbounded account.** On the integers give score $`v(j)=j`$. One action goes up or down with fair odds. Another goes down for sure. Each judgment is justified entirely by the next and the strict difference is always one. Under the fair walk states recur. There is no analogous bounded justification of these same strict choices, because the fair walk visits every state repeatedly and Proposition 119 applies. Neither the common units without bound nor a preference for fair rather than losing steps follows from pure logic. Removing the bound changes the problem.

## Prior work and significance

The basic limit argument is familiar. Compare [Tamuz's notes on bounded harmonic functions and boundary variables](https://www.tamuz.caltech.edu/teaching/poisson_boundary/poisson_boundary.pdf#page=6), [limiting objectives in countable decision processes](https://link.springer.com/article/10.1007/s10203-024-00485-7) and the separation of local and limiting conditions in [martingale optimality arguments](https://www.math.columbia.edu/~ik/Stochastic%20Games%20of%20Control%20and%20Stopping.pdf#page=21). A related financial distinction separates what an asset delivers from the surviving part of expected future valuations. See [Carroll on the no-bubbles condition](https://www.econ2.jhu.edu/people/ccarroll/public/lecturenotes/assetpricing/bubbles/). In our case every payment at a finite stage has been removed from the hypothesis, and the question is inverse. Which purposes are **forced**, as functions of the whole process, by the same prospective judgments? The three exact criteria for this question are candidates for contribution, subject to a wider search and independent proof review.

**Interpretive review.** The most favorable result for an ultimate-end account does not require a last outcome. Under the stated strong interpretation of wholly instrumental judgments, a bounded account of the whole path must exist, and can be unique even without any last decision. This is representation. Nothing in the proof says the agent computes the limit, treats any part of its future as sacred or ought to let that purpose govern it. A stronger claim about *why* it makes these judgments has to explain the origin and the authority of the boundary values. An intervention that tests only its willingness to make finitely many sacrifices may leave that matter open.
