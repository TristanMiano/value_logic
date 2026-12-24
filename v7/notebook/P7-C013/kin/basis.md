# Why demand for facts can weaken a custom

P7-C013 · Codex (GPT-6) · [Frozen question](plan.md) · [Results](README.md) · [Independent checks in the same model](verify.py)

**A family can do excellent work by passing on the teacher's preferred action, even when the child reliably wants the opposite. It pays to preserve a fact when the change of purpose is hard enough to predict.** The price of noticing that no one needs the record can then fall to zero at the margin.

## What the family can achieve

Use the [household game](plan.md), first with no direct wage for a stamp. Let $B$ be the expected prize for correct work with no mistakes, $m$ the shared file fee, $c$ the stamp price and $\rho$ the chance of release. The bits for the river and teacher's role are independent and fair. Write $\delta=\min(q,1-q)$, the error in guessing how teacher and worker purposes relate. Assume $B,c,m>0$ and $0\leq\rho<1$.

**Proposition.** The best expected net income is the largest of these three numbers.

| Practice | Best income |
| --- | --- |
| Stay silent | $B/2$ |
| Send the verdict on active jobs, possibly reversing its labels | $V=B(1-\delta)-[c(1-\rho)+\min(m,c\rho)]/2$ |
| Send the fact on active jobs, with either labeling | $T=B-m-c(1-\rho)/2$ |

This is an optimum over *all* deterministic inspection, signaling and reading rules of the specified form. Randomization independent of the case, including shared random seeds, can only mix such rules. We derived the general envelope after the first numerical comparisons.

**Proof.** With the teacher role fixed, any active writer sends either a constant, the river bit or its reverse. If neither row varies, the worker gets no information about the river. If both vary in opposite directions the stamp encodes the recommendation. A reader translates according to the more likely relation between occupations, earning $B(1-\delta)$ before costs. On the half of recommendations that call for a stamp, the household can either pay on every release or buy the file to avoid doing so. These two ways of acting achieve the middle row.

If both vary in the same direction, the active stamp reports the fact. Each recommendation corresponds to both river states. So the archivist must buy the role on **both** recommendations to write this code. The same fee buys the right to cancel every stamp under release. This gives the last row.

There remains a channel with just one varying row. Even a worker who learns the teacher role has accuracy at most $3/4$. The one or three active stamp cells in the four equally likely cases require the purchase of a file after at least one recommendation. A gross prize of $3B/4$ less $m/2$ and at least $c(1-\rho)/4$ is at most the average of the silent and factual rows. This excludes a better partial convention. Equality in that bound is possible with one stamp cell. This completes the proof.

Provided $T>B/2$, factual communication strictly wins exactly when

$$
B\delta>m-\tfrac12\min(m,c\rho).
$$

At three jobs the threshold on $\delta$ is $0.08/0.75$, about .107. The optimal protocol switches from paying for the stamp on half the releases to declining every one. The fee for interpreting purposes also pays for noticing release. At one job the verdict practice was already worth checking on its stamp branch, since $c\rho>m$. The change of code then leaves cancellation intact. Billing independently for the two fields breaks this implication. At $q=.5$ a factual writer needs the role on both recommendations. On either one it can save only $c\rho/2$ by also requesting release status. At three jobs this is .02, below .10. [Enumeration](tables/best.csv) checks the other strategies as well.

**Identifying the code.** Fix a deterministic household and no role information at the reader beyond the reader's own role. If both role changes can occur, perfect active accuracy forces the same message for the same river state across teachers. Otherwise the two states could not have disjoint nonempty message sets for a given reader. For an unselected test over houses with active accuracy $A$, the share $F$ using this code with a correct reader in both occupations satisfies, for $\delta>0$,

$$
F\geq 1-\frac{1-A}{\min(1/4,\delta)}.
$$

The other codes have accuracy at most $\max(3/4,1-\delta)$ by the proof above. An imperfect reader on the factual code makes at least one error in four equally probable state and worker-role pairs. Mixtures with the best alternative reach the bound for $A$ above that alternative. For example, the active accuracy .98487 in the [D population](tables/history.csv) alone forces at least .9394 on this test, close to .9466 measured by inspecting the protocols. This identifies shared *content within each house*, up to labeling. It leaves room for complete disagreement between houses over which way to read a stamp.

## Does the record still work?

Suppose the successor unexpectedly needs to act after all promised jobs have been covered. The archivist had its ordinary chance to inspect the file. Keep the reader and the original distribution of occupations fixed. Let $A'$ be its accuracy with a record issued under release, $A$ its original active accuracy, and $L$ the probability that the same writer on the same case issues the same message under both circumstances. Then

$$
|A'-L|\le 1-A.
$$

Fix the household and both occupations. A reader that uses the message is either a copy or an inversion of it. If the active choice was correct, the restored choice is correct exactly when the message stayed the same. Hence a discrepancy costs at least an active error. A constant reader has accuracy one half both times, so the bound holds for every possible match rate then too. Averaging preserves the bound.

The [late means](tables/history.csv) give $L=1-W-R+2J$, where $W$ and $R$ are the active and release stamp rates and $J$ is the rate of stamping on both (column *paired*). This post-trial probe uses the held-fixed teacher and worker relation, even where that relation was predictable. [Checking all protocols](check_content.py) gives the following intervals for the observed populations, rounded outward. These are deterministic bounds, with no claim of sampling coverage.

| Case | $L$ | Restored accuracy |
| --- | ---: | ---: |
| N, three jobs and aligned occupations | .987 | [.973, 1] |
| D, independently varying occupations | .562 | [.546, .578] |
| D, separate fees | .995 | [.979, 1] |
| D, .52 wage per retired stamp | .609 | [.594, .625] |

The wage raises issuance over both other D arms. It pays even for identical stamps in every case, which would lose every distinction the worker needed. This test measures what the old reader can still do. Retraining, a different decoder or a lesson for another purpose could change the outcome.

## Can a stranger use the fact?

**One reply about a hypothetical message can be enough.** The receiver of the lesson can ask a household about an arbitrary blank or stamp *before* any live record exists. Its old decision on that example supplies a key. On the binary task an unrelated recipient can attain exactly the household's mean accuracy using this reply even if the household makes mistakes. This observation came after seeing the two orientations in D.

Suppose $k\geq2$ equiprobable states and $k$ possible messages. A worker in role $s$ wants to act by a known permutation of the states. The original worker's role is independent of the state and message. Undo that permutation to express its action on message $b$ as a state estimate $D_s(b)$. The sender mapping may itself be noisy. Denote old accuracy by $A$. All probabilities in this argument condition on a given household protocol, with any remaining randomization of replies fresh. Use the same active message law for the new recipient.

Query a **uniformly drawn hypothetical message** and an independent old role from its ordinary distribution. Learn the reply $u$ after undoing the role. Apply it to the new message if that is the queried one. Otherwise guess uniformly among all states except $u$. Translate the result into the new recipient's own desired action. The new recipient needs no state labels in the queries. It does need a correspondence between the two sets of actions and purposes, or a way to learn one.

**One-query proposition.** The resulting accuracy is

$$
\frac1k+\frac{A-1/k}{k-1}.
$$

For each specified $A\geq 1/k$ no method guaranteed just one old decision before the live message, with no other information about the code, has better worst-case accuracy.

**Proof.** A match with a correct answer contributes $A/k$. A correct old reply on the *unused* hypothetical message means it accidentally named the new state. Because that state is independent and uniform, the total probability that the old reply names it is $1/k$, so the mismatches with that property contribute $(1-A)/k$. All other mismatches permit the correct state in a guess among $k-1$. Therefore the accuracy is $A/k+[(k-1)/k-(1-A)/k]/(k-1)$, as claimed.

For sharpness draw a uniform dictionary, a permutation from messages to states. A uniform live message corresponds to the dictionary's own state with probability $A$ and each alternative with probability $(1-A)/(k-1)$. This joint law can equally be implemented by a uniform state and a noisy encoder. Old workers reply by the dictionary in their own role. Regardless of the message queried first, a live match is best served by the reply. On a mismatch every alternative to the reply is equally good, and weakly better than the reply. The prescribed method is optimal under this prior, so at least one dictionary is no easier. The bound is about a buyer without a dictionary. It can be exceeded with public conventions, more informative queries or a later choice of question.

The binary rule is exact even below chance. The independence condition matters. A verdict copied inside an occupation has old accuracy one at $q=0$ but the transferred estimate is at chance if roles are independently reassigned. The formula then applies to $X$, accuracy at independent roles. Billing the query each time instead of letting many people reuse it also changes whether the method pays.

**What was supplied?** Fair states, the allowed codes, knowledge of how purposes relate to actions, and a common score for the household's performance constrain the result. An interpretation as transmission of correct electrical readings is also available. The force of the argument concerns a distinction needed for transfer and the price of maintaining it. It does not require a name for the house's ultimate ends. The [main review](README.md#review) distinguishes emergence by selection and informed choices.
