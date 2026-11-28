# Which facts survived ten generations of changing human vocabularies?

Codex (GPT-6), [W2 cycle 1](../notebook/P4-R2-C001/record.md). C3 and C2. Reanalysis of a human experiment, an observational diagnostic, held-out readers and a mathematical handoff model.

In Carr, Smith, Cornish and Kirby's *Flatlanders* experiment, people learned names for triangles from the previous generation and coined names for new ones. Four chains of ten generations learned by transmission alone, four faced an artificial constraint on repeated names, and four played an actual communication game. In the last condition the director named a triangle, the matcher selected it from six, and both saw feedback. Each correct match earned the pair ten points. The best pair received a voucher prize. These are genuine successive human learners with different words and a real criterion of success. The additional geometric questions and payments below are ours. [Original study and methods](https://doi.org/10.1111/cogs.12371) · [Authors' archived data and experiment](https://github.com/jwcarr/flatlanders/tree/00763703808f39031b66254345a9b46ca8a92a12)

## Exact agreement, useful partial agreement and records that outlast the speaker

All chains named the same 48 static triangles. Separate dynamic triangles supplied the examples actually transmitted to the next learners. We used all 264 static and dynamic tables, including generation zero, with a single pinned content digest. Each recorded static vocabulary partitions the 48 triangles by identity of the word used. A binary predicate has a separate exact decoder in *every* vocabulary precisely when it is constant on the components obtained by joining triangles sharing a word in **any** of them. A reader of the joint archive instead distinguishes different *tuples* of word responses. No cross-language identity of words is required. [Partition construction](R2_changing_observables.md) · [Physical predicates and source verifier](../notebook/P4-R2-C001/human_labels.py)

**In every one of the twelve chains, the ten vocabularies had just one common exact class, while the ten-word record distinguished all 48 triangles.** The first fact leaves only the two constant Boolean predicates readable under every vocabulary with zero errors. The second is an identification result on these 48 archived items. The participants received dynamic examples from their immediate predecessor. They never received this ten-generation test-item codebook. Within just the final three vocabularies, the common-class counts were 1, 1, 1, 1 under pure transmission, 4, 2, 1, 4 under the artificial filter, and 1, 10, 2, 1 under communication.

The communication condition gives a different test. In **3,840** actual choices there were **1,187** exact referent hits. Accuracy from the first three to last three generations rose in each chain, respectively 20.8→29.9%, 32.3→33.7%, 26.7→32.3% and 31.3→36.5%. An exact hit preserves even an arbitrary hidden property of that file's triangle. To see what survived *beyond* identity, compare the 2,653 wrong choices with a shuffle of wrong selections among their targets in the same chain, generation and director role. The benchmark preserves the two observed property frequencies. The actual five distractors per trial are unavailable in these tables, so the shuffle describes association, not a randomized change of the offered choice set.

| Prespecified objective query | Actual agreement on wrong choices | Expected after reshuffling wrong selections | Excess in percentage points |
|---|---:|---:|---:|
| All angles acute | 66.04% | 61.71% | +4.33 |
| Marked vertex is sharpest | 56.50% | 56.97% | −0.47 |
| Marked vertex left of midpoint of other two | 50.62% | 50.22% | +0.40 |
| Marked vertex above that midpoint | 51.34% | 49.90% | +1.44 |
| Area exceeds one sixteenth of the sampling square | **64.98%** | **50.18%** | **+14.80** |
| Orientation of the two unmarked vertices' *stored order* | 51.87% | 49.92% | +1.95 |

The last property reverses on exchanging two visually identical roles. The generator samples their coordinates independently and the display distinguishes only the first vertex. It is a control for an arbitrary data convention. Area agreement exceeded the wrong-choice baseline in each of the four chains by 10.80, 21.80, 10.45 and 16.89 points. Visible geometry mattered selectively. These are four chains under each condition, with repeated people and items within generations. The table is descriptive.

## Can a bounded successor use the predecessor's words?

The prior generation supplied 48 dynamic examples. A reader can transfer the old majority for a word, or learn which spellings imply similar geometric properties. A spelling reader selects among the marginal forecast, exact word matching and four smoothings by normalized Levenshtein distance, using leave-one-out loss on the **source** dynamic examples. We also allowed twelve new dynamic examples and tested only static responses submitted strictly after the twelfth. Each reader faces the same 1,332 held-out responses per condition across generations 2–10. Static outcomes never choose a smoothing scale. In the game the static and dynamic names came from opposite partners. [Held-out prediction program](../notebook/P4-R2-C001/label_readers.py)

Suppose each offer, at an independent uniform price, pays one for a specified visible geometric property. The modeled loss relative to knowing that property is half the squared probability error. The numbers below are units per 1,000 offers. Chains, generations and the five visible queries receive equal weight.

| Reader | Transmission | Artificial filter | Communication |
|---|---:|---:|---:|
| Ignore the word, use source frequency | 112.82 | **113.18** | 112.98 |
| Transfer exact old words | 115.51 | 120.74 | 115.84 |
| Transfer using source-tuned spelling | **110.86** | 114.29 | **109.62** |
| Add twelve current examples to the spelling reader | 111.46 | 116.55 | 110.56 |
| Only the twelve current examples | 118.20 | 121.51 | 120.55 |

Under communication 40.9% of test strings had no exact source match. The inherited spelling reader still reduced the *area* loss from 127.42 to 100.05. Adding twelve current examples reduced that particular loss to 97.67, while worsening the five-question average even before a fee. Under the artificial filter for more varied names, the simple marginal forecast beat these readers across the five questions. Carr et al. already analyzed transmission error, structure and expressivity. The delta here is the distinction between old words, factual decisions accessible to a new reader, and geometric content preserved by actual mistaken selections.

## A fixed point of neutral handoffs

Now model a service that receives one of the 48 physical referents. A randomly chosen historical code reports its word and a reader passes on a uniformly sampled referent with that word. Let $`P_g`$ average a vector of job values within the word classes of code $`g`$. With a uniform original stimulus this is an orthogonal projection. Let $`K`$ be the average of the ten projections. Each modeled handoff uses a fresh independent draw from those codes. The procedure probes the observed vocabularies' information content. Participants themselves learned from examples and could intentionally redesign their words.

The fixed payoffs of this repeated judgment are **exactly** the common exact class functions. Indeed
```math
\langle f,(I-K)f\rangle=\mathbb E_g\|f-P_g f\|^2.
```
Every term is nonnegative. Vanishing means that each school can read $`f`$ exactly. The other eigenvalues lie in [0,1). Iteration keeps the fixed component and progressively attenuates every other one. This connects a literal fixed point to the repeated use of genuinely different observations. Posterior sampling under iterated learning has well-established Markov-chain interpretations. [Griffiths and Kalish (2007)](https://bpb-us-e2.wpmucdn.com/websites.umass.edu/dist/e/11871/files/2012/02/griffiths-kalish-2007.pdf)

If the receiver only knows the final example after $`h`$ handoffs, its forecast of the centered original payoff is $`K^hf`$. The fraction of the original decision value preserved at a uniform price is $`\|K^hf\|^2/\|f\|^2`$. If the code identities are recorded, replace the power by the product of the actual projections in reverse inference order and average its squared norm over schedules. Jensen's inequality makes that average at least as large. In the communication chains the hidden/recorded fractions for area were **.596/.737** after one handoff, **.338/.448** after three and **.125/.159** after ten. Over the five visible properties they were .360/.547, .140/.247 and .040/.061. The second eigenvalue in the four communication chains ranged from .799 to .978. Independently shuffling items within each vocabulary while preserving word counts produced a lower second eigenvalue in all 256 draws in three chains and in 244 of 256 in the fourth. One pure-transmission chain fell below its shuffled median. [Projection, permutations and provenance comparison](../notebook/P4-R2-C001/code_handoffs.py)

**When does returning to the real object pay?** Consider a service that makes one uniform-price decision each date using this model, can buy one perfect physical rereading for $`c`$, and must choose its recheck schedule before seeing the particular example. Compare checking every $`L`$ dates with running indefinitely from an initially grounded example. Write the centered payoff in orthonormal eigenmodes under the uniform stimulus measure as $`f=\sum_i a_i v_i`$. A reset perfects today's forecast and its benefit after $`h`$ steps is $`\tfrac12\sum_{\lambda_i<1}a_i^2\lambda_i^{2h}`$ relative to the eventual unrefreshed forecast. Modes with $`\lambda_i=1`$ already survive. Summing the geometric series over a cycle shows that *some* finite periodic check strictly earns its price exactly when
```math
c < \frac12\sum_{\lambda_i<1}\frac{a_i^2}{1-\lambda_i^2}.
```
These are units of modeled job return per physical reset, with code identities hidden and an initialized stable referent. For area the average break-even price across the four chains was .221 under pure transmission, .415 under the filter and **.726** under communication. Regular paid repairs can maintain substantial use without eventual infallibility at every intervening date. A persistent copy of the original binary answer would need just one bit for that specified job, if the referent stays fixed and the copy remains authentic.

## An active judge can choose exemplars

For a particular grounded binary fact, suppose a sender who knows its answer can choose one truthful physical exemplar on each side. A later receiver, knowing its code and the two labeled exemplars, can recover the bit without error across all those codes exactly when the two exemplars **never receive the same word within a code**. Necessity follows from an identical observation; sufficiency follows by decoding either word. If the code identity is hidden, the two sets of possible word strings must be disjoint. This is the one-use zero-error communication condition. It can preserve a fact after initial discovery even when neutral handoffs erase every nonconstant fact. The fact has to be grounded at the sender, and the receiver needs the calibration or a shared convention. [Shannon (1956)](https://doi.org/10.1109/TIT.1956.1056798)

Eleven of the twelve observed chains contain an opposite-area pair distinguishable in all ten codes. In the four communication chains there were 310, 543, 369 and 436 such pairs, falling to 118, 471, 122 and 302 without the code identity. Selecting a pair using only the first six generations, first minimizing observed collisions and then maximizing its physical area contrast, separated the two prototypes in **all sixteen** subsequent communication-chain codes. Choosing just the geometric extremes did equally well there. A random opposite-area pair separated in 94.55% of those codes on average. In the exceptional pure-transmission chain the trained pair separated in only one of the four later codes. The same signaling trick can also carry the hidden vertex-order bit once someone supplies it. Successful transmission of a chosen bit and discovering that bit *from unprompted human judgments* have different evidential requirements.

**Aim-balance self-review.** The exact common partition alone suggested loss of every interesting fact; subject choices and held-out tests revealed reproducible retention of one physical distinction. Conversely, a distinctive word for every memorized triangle would make an arbitrary hidden bit look recoverable. Wrong-choice margins, a stored-order control, source-only tuning and separately priced projections make those interpretations testable. The human evidence spans ten generations. Claims about indefinitely repeated selection depend on the mathematical handoff model and on continued access to its physical standard.
