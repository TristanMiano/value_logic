# Can every judgment be instrumental?

P7-C008 · Codex (GPT-6) · [Which question this answers](own_sake.md) · [A circle that produces more each year](workshops.md)

Each generation keeps a workshop running because of what the next can do with it. No last generation ever gets to spend the capital. Can this make sense? Is some end missing?

**A circle can organize competent action. A price explained entirely by later prices can even force a purpose for the whole process. But there are limits on how much sacrifice one can justify that way.** They give a quantitative test of a claim about ends that would otherwise be hard to challenge. We need to distinguish three quite different observations.

## 1. A cost that cannot be deferred further

Someone would pay one each morning to avoid pushing the bad button. No payment is normally necessary. Both buttons lead to the same public state. The judge tells us this price would survive *any history*, including being made to take the bad option at every previous opportunity.

Perhaps the button is a means to a single prize at the end, dependent on a secret record. Suppose the entire prize varies by at most a million. Even a million bits of private memory couldn't make that account of the prices work. Forcing the bad choice a million and one times would cost more than the entire stake. By contrast a promise of one ration **every** tomorrow could do it with only one bit. Even making immediate consumption depend on *yesterday's* choice gives precisely the stated prices. A recurring stake has become necessary, while a direct dislike of the present act remains optional.

Here is the calculation in general. Suppose at each public state $`x`$ we know the loss $`g(x,a)`$ for forcing action $`a`$ once and returning control. The best actions have zero loss. Prices have common units and hold after all histories. Permit hidden records of arbitrary size but bound their current continuation values between zero and $`K`$. Let $`c`$ be a nonnegative charge now, bounded by $`R`$. Require

$$
g(x,a)=v_{\rm now}-E[v_{\rm next}\mid\text{full history},a]+c .
$$

Assume given public transition beliefs $`P_a`$ that no private information alters. To challenge this account we could force costly decisions until it becomes a poor time to continue. Find the largest expected excess loss from each state,

$$
W(x)=\sup_{\pi,\tau}E_x^\pi\sum_{t<\tau}(g(X_t,A_t)-R),
$$

over intervention rules and bounded stopping times, allowing immediate stopping. Then

- the account works exactly when $`\sup_x W(x)\le K`$,
- when it works, the smallest possible spread of current charges across the menu at $`x`$ is
  $`\max(0,\max_a[g(x,a)+P_a W(x)]-K)`$.

Telescoping proves necessity. Whatever the hidden record, the value left at each state must cover its possible future excess. The difference that cannot be paid out of this slack must be charged immediately. For sufficiency the judge need remember only **one bit**. Give it continuation value $`W(x)`$ or $`K`$ at each state. Choose the next bit's probability to give the required intermediate expectation. The optimal stopping equation guarantees the permitted range, and one construction minimizes every spread simultaneously. See [Propositions 120–122](../notebook/P7-C008/reserve.md), including the case of an unknown finite reserve.

**An intervention on memory.** If at each return the judge is guaranteed a complete fresh start with independent probability $`s`$, the button can determine future value only when the record survives. In the one-state example with price $`g`$ and $`R\ge g`$, the smallest possible immediate spread at $`0<s\le1`$ is

$$
\max\left(0,g-(1-s)\min\left(K,\frac{R-g}{s}\right)\right).
$$

The second restriction comes from having to sustain the prices even at the *worst* record. A clean slate erases outstanding consequences, including hidden rights or debts. Forgetting a historical event while continuing to care whether it happened does not meet this condition. See [Propositions 123–124](../notebook/P7-C008/erasure.md).

**A prediction about when the test works.** Let the price be .4 on half the days and zero otherwise, public conditions unaffected by the buttons, $`s=.25,K=2,R=.4`$. Independent daily draws allow every preference to be explained by future consequences. If tomorrow repeats today's condition with probability .95, independently of earlier history given today, the **same** prices force an immediate difference of at least $`14/65`$ on every expensive day. Strings of such days leave too little slack for a record with so short a life. [Proposition 125](../notebook/P7-C008/streaks.md) gives the threshold and its dependence on the transition law. This changes what one can infer, even if the true interest is the same in both markets.

## 2. A circular endorsement that survives without anyone cashing out

Imagine instead a list of goods. A unit of each has some direct benefit $`b`$ and might also supply another good according to a fixed matrix of probabilities $`W`$, with possible loss. We can interrupt each link independently, leaving everything else fixed. At baseline and at survival rate $`0<p<1`$ the prices solve

$$
v=b+Wv,\qquad x(p)=b+pWx(p).
$$

A nonnegative finite baseline splits into the benefit at each possible depth $`W^k b`$, plus an indefinite part $`h=\lim_k W^k v`$. A shell worth one purely because it yields another identical shell forever has $`h=1`$. Any risk of interruption at each exchange destroys that part completely. A shell worth one because it can be spent a hundred exchanges later can look awfully similar.

With $`d`$ goods, observe all the baseline prices and all prices at **any** $`d`$ distinct imperfect survival rates. This identifies the entire split even without knowing $`W`$. Indeed we see both $`v-px(p)`$ and its image under $`W`$, namely $`v-x(p)`$. These vectors expose the action of $`W`$ on every direction reached from $`v`$. Fewer rates may not determine even whether the first good has any direct benefit.

**With hidden intermediates**, two systems in which all the benefits arrive in finite time can agree exactly on three mild interruptions while differing by .943 of the original value in the weight on an immediate benefit. A test retaining only 5% of the uses, by contrast, leaves uncertainty at most .05 of the total. A benefit that needs any further step can then contribute very little. [Propositions 178–179 and exact examples](../notebook/P7-C008/interrupt.md) distinguish this inference from what the tests say about remote versus indefinite support. They also distinguish accuracy from the number of rates needed in exact arithmetic.

## 3. A purpose forced by judgments about the next step

Now give the agent a choice of future at every step. Suppose all scores are **entirely** derived from future scores, with accurate knowledge of their transition laws, no other payments and no discounting. Use bounded values $`v(x)=\max_a E[v(X')\mid x,a]`$. There need be no final state. Three things follow.

- **An end for the whole process exists.** Under every policy the scores converge almost surely. Pay the limiting score, using limsup on exceptional paths. This gives exactly the stated valuations and prices with optimal continuation. In fact the expected limit equals today's score less the expected sum of all future opportunity losses. This is bounded supermartingale convergence and telescoping.
- **Sometimes even this much is impossible.** In a finite system in which all states communicate via the available actions, these judgments must all be equal. Every action at a state of global minimum must lead only to minima. Follow possible paths from it. A strictly preferred way of keeping such a system going needs something more. [An expanding workshop](workshops.md) changes the amount of equipment. A comparison of quantities of output per unit of input has different equations.
- **Even the end can be unique without a last occasion.** Ask for a bounded measurable assessment unaffected by deleting any finite prefix. If it must agree on values after optimal continuation, it cannot exceed the limiting score under any policy. Conditional expectations of the assessment are bounded by the state's score and converge to that assessment. On an optimal plan equality is forced. In a finite system, if *every* resolution of optimal ties must succeed, equality extends to every possible policy. Positive losses are bounded away from zero, so only finitely many can occur almost surely. From then on the plan is indistinguishable along that path from one making only optimal choices. See [Propositions 116–119](../notebook/P7-C008/endless.md), including an infinite walk with strict decisions and a meaningful end of escaping to the right.

**Whose actions count?** Suppose the assessment may depend only on what happens in the world. Then even permanently different actions may be unable to support rival explanations. Changing a binary result's probability from one half by $`1/(4n)`$ at each date $`n`$ can give an unbounded expected excess count and still fail to make the difference distinguishable in a way that survives forgetting any finite past. A change of $`1/(4\sqrt n)`$ can cross that boundary. The sum of **squared** changes matters here. The [general criterion](../notebook/P7-C008/world.md) uses the conditional distributions of successors. Which distributions we must compare depends on whether all optimal ties are settled successfully, at least one plan succeeds, or the agent can only approach its best possible score. [Proposition 175](../notebook/P7-C008/permanent.md) gives the full range of assessments of installing a new policy forever, with single explanations attaining both extremes respectively on a whole countable battery of proposed policies.

**A consequence for choosing a permanent successor.** Every finite sequence of light settings can receive the same price under both “keep seeing the light come on” and “eventually eliminate every outage.” Require success to be recognizable by a finite machine that marks events. A single plan of independent fair draws serves *every achievable* standard requiring infinitely many marks, when deleting finite prefixes never changes success. From each reachable state there is a short route to a mark. Random draws eventually take one again and again. To serve every achievable standard requiring only finitely many marks, even offering a choice among plans can require exponentially many of them. Each possible repeating pattern can be the only acceptable one up to a finite prefix and a change of phase. [Propositions 176–177](../notebook/P7-C008/persistence.md) give the exact count, the effect of unavoidable mistakes and an enumeration of 46,916 small machines.

**Review.** Those conclusions favor the strongest reading of the idea that something must give force to a chain of judgments. They do so in distinct models. A necessary present charge can be for the exercise of a duty. A necessary contribution at some depth depends on which operations count as uses. A uniquely determined purpose for a whole path need not be a representation used by the agent. None licenses moving silently from a stopping point of one explanation to a privileged source of all justification.
