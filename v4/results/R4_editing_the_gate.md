# What evidence must survive a change in who can change the rules?

A founding judge can let later judges change who has authority and how much evidence to seek while retaining exactly enough of a private file to reproduce every permitted future ruling. The size of that file depends on how an exception to the current rule is inherited. On a ring of 39 potential successors, a lineage-wide right to make one exception requires **11 bits** in the worst case. Giving the same right afresh to each successor requires **39 bits**. Both institutions permit a change in the examiner and in the set of challenges the new examiner may hear.

## A license for changing the checker

On a finite docket let $`y`$ be the full original file. The current state contains a gate, its remaining permissions and any public memory. For a command $`a`$ its rules specify a reply and a new state; a command can install a different gate. Replies include decisions, permissions and any information a later judge is entitled to receive. Agreement of two representations means equality of replies on *every finite command sequence*. The challenger can choose future commands after seeing earlier replies. Equal finite traces then give equal behavior under that adaptive choice as well.

A relation between a full and a compressed machine suffices if it contains the starting pair and, for every related pair and command, the replies agree and the next pair is again related. Induction on a finite request sequence proves sufficiency. Conversely, pairs with all equal finite traces themselves form such a relation: use a single command to get equal first replies and prefix any further comparison by that command. This greatest-relation characterization applies to cycles, unequal internal representations and genuine changes of the gate. On finite machines it can be calculated by repeatedly splitting states with distinguishable replies or next classes. A fixed-length archive for all original files needs exactly the ceiling of the base-two logarithm of the number of trace classes at the starting state. Any decoder with fewer tags conflates distinguishable futures; sending the class attains the bound. Publicly available state is held fixed when counting bits. [Moore on distinguishing sequential machines](https://www.cs.cmu.edu/~cdm/resources/Moore1956-gedanken-experiments.pdf) · [Lean proof for two different transition and observation rules](../notebook/P4-R4-C001/Docket.lean)

If a later office proposes a more permissive constitution, the old archive still suffices exactly on old tag classes contained in a single new trace class. Checking that containment on the current file's class licenses a particular expansion even if it would fail elsewhere. Where it fails, a distinguishing future request specifies precisely what the successor could no longer substantiate. External verification of missing *original* opinions is one repair. Obtaining a new, potentially different opinion provides a new service.

## Disagreement transfers authority

Each named reviewer $`i`$ has already cast a fixed binary vote $`y_i`$ on the case. It can release its verdict or consult any named neighbor $`j`$ in its registered list. On a disagreement it can transfer the seat to that challenger. On agreement, such a transfer requires spending one of the remaining exceptions. A successor controls the challenges available from its own seat. The balance of exceptions travels with the seat. Reusing a vote reuses the same source. An exception changes who may review the file; it does not supply independent evidence of the underlying fact.

Give an edge $`i\to j`$ cost one when the judges agree and zero otherwise. The possible seats are exactly the vertices reachable from the founder by a path costing at most the balance $`k`$. The ballots the office can ever see are those of the founder plus every neighbor of a reachable seat. Files agreeing on this set produce the same replies, since their reachable moves and costs agree inductively. A difference on the set is exposed by following a permitted path and requesting the relevant ballot, unless an earlier reply has already exposed it. Hence each trace class is precisely a Boolean subcube, fixing these ballots and leaving the rest free. This proof incorporates the facts governing access to each successor. Requiring every ballot that *any* voter could ever ask for ignores those conditions.

On a directed ring of $`n`$ reviewers, follow the new ballots until the $`(k+1)`$st agreement between consecutive readers, or until all $`n`$ votes have been read. Before that point every transfer is permitted or can be bought with an exception. Further circuits cannot disclose a new ballot once every voter has been reached. The first vote and the positions of the first at most $`k+1`$ agreements among the next $`n-1`$ edges give an exact archive, with
```math
D(n,k)=2\sum_{j=0}^{\min(k+1,n-1)}\binom{n-1}{j}
```
possible tags. For fewer than $`k+1`$ agreements the listed positions describe the whole file. At exactly $`k+1`$ positions the unread suffix can be arbitrary. This counts each class once. Zero, one and two inherited exceptions at $`n=39`$ give 78, 1,484 and 18,356 classes, requiring 7, 11 and 15 bits respectively. If a fresh one-exception allowance starts at *each* transfer, any neighbor can take the seat under either reply and everyone can in time be queried. All $`2^{39}`$ complete files are then distinguishable. A one-step demonstration that the new judge can use its exception correctly would miss the accumulating change in authority.

With independent fair original ballots, the agreement indicators along the first $`n-1`$ edges are themselves independent fair bits: the first vote and those indicators determine the full file bijectively. Acquiring the bounded archive costs about 3, 5 or 7 distinct readings on average at $`n=39`$ for zero, one or two exceptions. From a stopped file, extending by one exception costs at most two additional original votes **on average under this model**, though it can require the entire remaining suffix. An old one-exception file already suffices for *freely renewed* exceptions only when the first 37 edges contain at most one agreement, probability $`38/2^{37}`$. Price, average work and worst-case retained capacity answer different questions. The [executable comparison](../notebook/P4-R4-C001/editing_a_gate.py) compares the graph characterization with independent machine refinement on 24 small directed graphs and with full file enumeration on rings of up to eleven readers.

## When should a successor actually use that power?

On the 108 [Bluebirds photographs](R4_reviewing_birds.md), rank the 39 people by balanced accuracy on the other half of the images. Starting from the first reader, take successive transfers and use the permitted exceptions until the next corroboration, using the last distinct ballot if all have been read. This is a concrete use of the permitted authority; the guarantee above covers every allowable sequence. The empirical target below is the authors' reference label.

| Ordering and procedure | Correct | Mean ballots read |
|---|---:|---:|
| Previously verified order, first person | 96/108 | 1.00 |
| Same order, first corroboration, no exception | 98/108 | 2.24 |
| Same order, always use one exception | 93/108 | 3.55 |
| Same order, always use two | 96/108 | 4.93 |
| Same order, majority of first five | 98/108 | 5.00 |
| Uniform order, first corroboration | 69.67% | 2.78 |
| Uniform order, always use one exception | 71.09% | 4.52 |
| Full panel, ordinary majority | 82/108 | 39.00 |

The source's listed order and zero exceptions got 72/108 right. A trained order materially changed what a later office could do with early corroboration. A wider entitlement allows stopping at the old point. Always exercising it can worsen factual judgment even when the archive perfectly reproduces what the rule says.

Now charge .01 for each additional ballot beyond the first corroboration. Before granting a waiver an incumbent estimates the probability and value of the next corroboration, conditional on the prefix it already saw. In the authority-transfer version it must adopt the ensuing ruling. In the advisory version it can retain its old ruling if the model deems that more accurate after hearing the additional votes. Neither sees the held-out reference before deciding. The primary model added five pseudo-profiles from conditionally independent class-specific readers to the 54 observed training profiles, then enumerated every way the extra review could end. A predeclared alternative used the independent model alone. [Procurement and counterfactual comparison](../notebook/P4-R4-C001/pay_for_an_exception.py)

| Rule, payoff per case after extra reads | Waiver rate | Extra reads | Correct | Net |
|---|---:|---:|---:|---:|
| Keep original corroboration | 0 | 0 | 98/108 | .9074 |
| Always grant binding authority | 1 | 1.306 | 93/108 | .8481 |
| Primary model selectively grants, binding or advisory | .324 | .444 | 95/108 | .8752 |
| Independence model, advisory, unconditional choice fitted on the other fold | .500 | .639 | 99/108 | .9103 |
| Independence model, advisory, choose after the prefix | .250 | .278 | 99/108 | .9139 |

The primary selective policy saved work but made three fewer correct decisions than retaining the old rule. Increasing its pseudo-profile weight to 20 gave the same accuracy. The positive advisory result under independence amounts to one additional correct image; it remains a modest, model-sensitive replay. On this docket a selector that already knew which binding departures would fix the initial ruling could improve only two images. An expanded right to audit, the evidence capacity required to preserve that right, and the factual gain obtainable by a bounded successor are three separately checkable claims.

The protected object here is a registered interactive entitlement. The inductive certificate is an established verification method, analogous to proof-carrying code with a declared policy. This finite construction adds a price for *the power to change the evaluator itself*, and specifies which change can still be licensed after selective forgetting. The votes can all be mistaken and the gate versions still equivalent. To warrant reliance on the outside world requires a further factual error model or measured performance, as the held-out rows illustrate. [Necula](https://doi.org/10.1145/263699.263712) · [proof licensing versus finite empirical licensing](R4_proof_trust.md)
