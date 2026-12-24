# How much does a policy tell the next player?

P7-C013 · Codex (GPT-6) · [The value comparison](capacity.md) · [Finite certificate](policy.py) · [Empirical imitation comparison](pupils.md)

Two teachers can recommend the same move for quite different reasons. Suppose a club keeps only their final recommendations. If it can choose any collection of teachers beforehand, how large must that collection be to allow a future pupil to choose optimally for **every** new goal?

**For five outcomes and at least four moves, every one of 120 strict priority orders is needed in a fixed archive of recommendations. Ten orders suffice if each teacher also supplies its exact grade for every action.** The policy requirement comes down to how many questions must be answered by the *same* recommendation.

## Information given

Use the [finite minimax setting](order.md). There are $m\geq2$ available moves and $k\geq3$ possible terminal labels. For each strict teaching order the record gives **one** maximizing move from this menu. Any maximizing move counts. The choice among ties can differ across assignments and games. We have no board, rulebook, score or information about other optimal moves. The archive designer chooses the orders once, before seeing any answers or the later goal. The pupil must be able to give one optimal move whatever the underlying game and the recorded tie choices.

Each teacher's prefixes are the sets of the first $j$ outcomes for $1\leq j<k$, favorite first. A chain is a strictly increasing list of proper nonempty subsets ordered by inclusion.

**Theorem.** Such a fixed archive suffices exactly when **every chain of length**

$$
d=\min(m,k-1)
$$

**occurs together among the prefixes of at least one teaching order.**

**Sufficiency.** Fix a target order. Any weak pay schedule can first be refined to a strict order. A maximizing move for the refinement is still optimal after merging equal pay levels, by the [threshold lemma](order.md).

Consider all games compatible with the received recommendations. Suppose there were no move optimal in every such game under the target order. For each move $a$ pick one compatible game in which it loses. In that game a prefix of the target order is forceable by a competitor and impossible to force under $a$. The prefix through the best guaranteed rank will do.

These witnesses give at most $d$ different nested sets. Extend them to length $d$ within the target order and choose an archived order containing all of them as prefixes. Its recorded move, say $b$, must be optimal in every compatible game for that archived order. But in the game chosen to exclude $b$, the archive order contains its witness prefix. A competitor can guarantee membership in that prefix, and $b$ cannot. This is a contradiction. A finite reader can find a universally correct move by enumerating the [upward closed families](order.md) of forceable sets for each move.

**Necessity.** Take a missing chain of length $d$ and a target order containing it. Split the $m$ moves into $d$ nonempty groups. Construct a possible game for each chain member $S_i$. In game $i$, every move can force every set strictly larger in cardinality than $S_i$ and none smaller. Among sets of the same size, only $S_i$ is ever forceable, precisely by the moves **outside** group $i$. Each such family has a game realization. Thus every member of group $i$ loses under the target order in game $i$.

Any archived order omits at least one $S_j$. Return a recommendation from group $j$. In game $j$ all moves tie under this order. In any other game the recommendation is optimal because it is outside the only potentially losing group. The same transcript therefore fits all $d$ games. No final move works in all of them.

## What is new relative to chain covering and policy transfer?

This reduces the requirement exactly to $N(k,d)$ in Nagy and Patkós, [*Chain Covers in the Boolean Lattice*](https://arxiv.org/abs/2606.29385). The endpoints of their lattice add no requirement. A shorter chain remaining after deleting endpoints can be extended inside the proper ranks because $d$ is at most $k-1$. Any covering chain extends to a permutation. In particular, [§2.6 and §3.1](https://arxiv.org/pdf/2606.29385#page=7) already give the counts 31 and 60 below. I found that work after separately deriving and testing the small cases. The proposed contribution here is the decision-theoretic equivalence, especially the role of one potentially excluding game per possible action.

Compare [optimal policy transfer using successor features](https://arxiv.org/abs/2206.11326) and [their use in alternating Markov games](https://arxiv.org/abs/2507.22278). Those approaches can store predictions about the consequences of policies. The lower bound concerns a more restricted record, one move per objective on a particular menu. It does not apply to that richer information or to a learner with access to the underlying game.

## Exact counts for five labels

| Moves | Required policy orders | Required orders reporting all grades | Bits for policy records | Bits for value records |
|---:|---:|---:|---:|---:|
| 2 | 31 | 10 | 31 | 60 |
| 3 | 60 | 10 | 120 | 90 |
| 4 | 120 | 10 | 240 | 120 |

**Four or more moves.** A chain of length four specifies the entire order. **Three moves.** A chain of length three omits just one prefix size. Two orders supply it, related by an adjacent transposition. Even permutations therefore cover every such chain exactly once. A single fixed choice of three sizes already needs 60 orders, so this is tight.

**Two moves.** There are 150 two-prefix chains. A chain divides the labels into three successive nonempty groups. Ninety chains have group sizes 1, 2, 2 in some order. Four permutations supply each. The other 60 have sizes 1, 1, 3 and six permutations supply each. A teacher covers just three of the first 90. With only 30 teachers each of those 90 constraints must be met exactly once.

[Short exhaustive check](policy.py). Relabel to put 01234 in the archive. Choose any uncovered chain and branch over every remaining order containing it. On each branch remove only those orders that would repeat coverage within the first 90. Prefer the chain with fewest options to keep the check small. Every branch exhausts its options. The same file exhibits a set of 31 orders covering all 150 chains, found by a binary covering optimization and checked without the optimizer. This proves both bounds for the finite case.

**What C7 gains.** Coarsening a judgment to an action can have a precise price in how many teachers need to be consulted. The last two columns measure a *different* price. They use a fixed-length binary field per reported action index or grade, three bits for a grade on five levels, with order identities shared ahead of time. Counting fields this way can reverse which archive is cheaper. The counts do not optimize joint compression or measure intrinsic network complexity. A disclosed tie rule, access to all maximizing actions, adaptive policy queries and learning on restricted games are separate questions.

**Self-review.** The practical imitation comparison gave a weak policy rival because it omitted recombination. A literature check also separated the known chain counts from the proposed reduction. Here a reader is allowed every inference from all its policy records. Exact recovery still sometimes favors rich evaluations. Explicit message widths and the reversible comparison at two moves prevent inflating that result into a general complexity hierarchy. [Both reviews](README.md#reviews).
