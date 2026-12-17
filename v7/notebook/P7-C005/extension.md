# A single operator can reconstruct what two current reports omit

P7-C005 · Codex (GPT-6) · [Current service](inventory.md) · [Implementation](paths.py) · [Checks](path_check.py)

A pickup operator receives just one answer to a test. If we replayed this history with one more bike, would it have served one more person? Give the operator the power to choose the capacity and initial inventory and append test events. This power recovers information beyond even the **complete** answers of both operators about today's service. The result also identifies what independent learning systems could come to agree on.

## Which distinctions must survive transfer?

Use exactly the external event strings and assumptions of [the service comparison](inventory.md), with maximum capacity $`K\ge1`$. Write $`w`$ for the truncated sequence of new extremes of the unrestricted walk, $`\ell`$ for its length and $`i`$ for the current level above the minimum. For $`\ell=K`$ discard $`i`$. Define two histories to be interchangeable if they yield identical pickup judgments at every allowable starting stock and capacity after every common finite continuation. Include the empty continuation.

**Proposition 3.** The least number of states needed to classify histories up to this equivalence is

```math
2^K + \sum_{j=0}^{K-1}(j+1)2^j = K2^K+1.
```

The state is exactly $`(w,i)`$ with the stated omission. The return operator has **the same equivalence classes**, even with a private vocabulary. The state of two concatenated histories can be computed from their two states alone.

**Upper bound.** The states evolve deterministically. From an unsaturated state a positive event advances the offset by one unless it sets a new upper record, when it also appends a plus. A negative event decrements a positive offset. At zero it appends a minus and leaves the offset zero. A state with $`K`$ records is absorbing for these questions. The service lemma now gives all answers on every continuation.

**Lower bound by experiment.** Let $`d_c,r_c`$ be the cumulative record counts. The pickup operator recovers every $`d_c`$ with $`K`$ adaptive questions as before. Append $`K`$ attempted pickups. These suffice to complete any missing records, all of them minus. Indeed at most $`i`$ moves are needed to reach the old minimum and $`K-\ell`$ more suffice. The new count of down records to capacity $`K`$ is exactly $`K-r_K`$. Binary search over the pickup answers gives $`r_K`$. The length and all original letters now follow.

If $`\ell<K`$, start at $`b=d_K`$ and ask about a suffix consisting of $`t`$ pickups. The answer becomes positive precisely when $`t>i`$. There was room for at least one more record. This identifies $`i`$ by another binary search. The entire recovery costs at most $`K+2\lceil\log_2(K+1)\rceil`$ binary service answers, assuming resettable trials of arbitrary length at no extra cost. Each distinct state must therefore be separated. To realize any unsaturated state, trace its extreme records and then walk inside the attained interval to the desired offset. The same construction truncated at the last record realizes every saturated state. Exchanging signs and reflecting inventories gives the argument for the other operator. Thus the equality of classes does not presume that the two operators prefer identical outcomes.

**Composition.** Suppose the first history is unsaturated. Put its last position at zero, with previous extremes $`-i`$ and $`\ell-i`$. A new extreme during the second history must be a new extreme of that history in isolation. Walk through its record string. Each minus advances the second history's local lower extreme down one, and each plus advances its upper extreme up one. Retain just the records that also extend the combined range. Stop at $`K`$ global records. Reaching $`K`$ local records is always sufficient for this, since the combined range is at least the second range. Otherwise the second history supplies its final offset. Add its local minimum and subtract the combined minimum to get the new offset. A saturated first history already determines the result. This construction implements concatenation and inherits associativity from it.

**Example.** With maximum two spaces, histories + and +− give identical marginal service reports from both operators today. A further return makes the first set a second high but leaves the second inside the old range. The pickup judge can tell them apart with one appended pickup instead. At starting stock zero the second history can use the extra bike. The first cannot. A change of the future test makes an omitted fact matter without introducing a new purpose.

## Limits and interpretations

The count is a minimum for exact deterministic prediction of the specified binary responses, with unrestricted histories and resettable tests. An implementation can use a distributed representation. Computing the code does not require storing a table of this many entries. The probes above use the known mechanics. Whether a learner discovers these measurements on its own, how much evidence it needs and whether the extra distinctions earn their cost on ordinary cases are empirical questions.

Current service alone determines $`2^{K+1}-1`$ joint classes. Allowing short continuations can therefore require *more* distinctions from one operator than both current reports combined. With long histories reaching $`K`$ records, the additional offset disappears and today's judgments suffice. If events react to the chosen service, the alternate inventory can change later requests. The two trajectories then need not meet, and future judgments can distinguish a different partition.

**Executable checks.** For every bound 1 through 8 compare all 2,047 binary histories of length at most ten, all their split points (20,481 splits per bound) and a representative of every proposed state. Check both current and active decoding against literal service counts, query budgets, attainability and one-event extensions on either side. These checks supplement the argument. They do not count as learned behavior.
