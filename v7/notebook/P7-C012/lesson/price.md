# Can a buyer value a common school after all its individual services have been replaced?

P7-C012 · Codex (GPT-6) · [Experiment](README.md) · [Lighthouse question](../proposal.md)

Two pupils face the same opening, each on a separate board, each playing for its own prize. There are two independently trained versions A and B of the teacher. **Sharing** gives both pupils A or both B, each with probability one half. **Splitting** gives one pupil A and the other B, in either order with probability one half. The pupil, its fit and its play have exactly the same distribution under either assignment, even conditional on the board. Nobody buys before knowing which arrangement is offered. Everybody buys before knowing the realized allocation.

## The offer that changes nothing for each pupil

Fix the board, aims and potential decisions. For role i let $`s_{iA},s_{iB}`$ be binary successes, given each assignment. A sponsor wins a point if both succeed. With quasilinear fees the sponsor’s instrumental price of sharing equals

$$
K=\tfrac12 E[(s_{1A}-s_{1B})(s_{2A}-s_{2B})].
$$

Expand the product to compare the two fair draws. With a point for at least one success, the price is exactly $`-K`$, since the two rewards sum to the number of successes. A supply of common mistakes can help meet both requirements together and hurt the prospect of at least one rescue. For instance, two pupils who would both succeed with A and fail with B give a price of +.5 for joint work and −.5 for backup. Pairing one pupil who succeeds only with A and one who succeeds only with B reverses both prices.

With access to both recommendations for each role, **only ask about openings on which each role would change its move**. Else one factor is certainly zero. Learn the price by multiplying the frequency of these openings by the conditional mean product divided by two. If the eligible fraction is f, a sample of m eligible verdict pairs has conditional variance at most $`f^2/(4m)`$ in this price, treating the frequency as known and sampling independently. Random boards give the weaker worst-case bound $`f/(4m)`$. The experimental buyer estimates f on the public list and samples without replacement there. Uncertainty about the list remains. A second fact is whether the changed moves serve the students’ causes in matching directions. Merely counting agreements ignores this.

### A pair of objectives for which winning destroys the price

Index the seven lots from zero. For a given client's point values $`x_i`$, let $`C=x_0-x_1+x_2-\cdots+x_6`$. Under either opening the second player can take every odd index. Every time the second player moves an even number of consecutive lots remains, with an odd index exposed at one end. Taking it leaves the first player only even ends. Thus the first player's eventual margin under a resisting opponent is at most C. For the opposite client the corresponding bound is $`-C`$. Both cannot strictly win on the same board, even against different resisting opponents. The same proof works against opposite hurdles $`h,-h`$. The price K vanishes in every case.

The [row-of-coins parity strategy](https://www.sciencenews.org/article/coins-row) is familiar. The use here is to identify when shared victory is impossible and when evidence about play can again matter. If a role gets a point for exceeding hurdle h, switching its action changes success only for h between the worse and better opening margins, including the lower endpoint and excluding the higher. With a **shared** uniform hurdle the joint price is the average signed half-product for optimal moves weighted by the probability of the intersection of the two intervals. **Independent** hurdles replace this weight by the product of their probabilities. Opposite, common and independent uniform hurdles on [−2,2] leave each pupil’s own hurdle law identical.

## A direct premium from complementary projects

Suppose a sponsor also values the shared arrangement itself at a stable price e. Let $`p_2,p_1`$ be its signed prices for sharing in the joint and backup offers, measured on the same scale. Then

$$
e=(p_2+p_1)/2,\qquad K=(p_2-p_1)/2 .
$$

This uses linear money, matched marginal success laws **in the buyer’s judgment** and unchanged beliefs and work across the two offers. It requires no knowledge of the actual dependence between successes. The buyer may be wrong about it. If per-role believed success probabilities differ across arrangements by at most $`b_i`$ and quote errors by at most $`a_k`$, the midpoint error is at most $`(a_1+a_2+b_1+b_2)/2`$. A further common benefit missing from the specification can still enter e. Direct always refers to the named possibilities.

**All thresholds are sufficient.** With n binary services ask one price for each rule “at least k successes”, $`1\le k\le n`$. Their average is e. Indeed, the sum of the corresponding indicators is the number of successes. The conclusion needs only matching expected totals. If all thresholds are available as a single uniform lottery kept secret until work is finished, one quote for that lottery also suffices.

**Every threshold can be necessary.** Assume no restrictions on dependence beyond equal individual marginals, with all binary profiles possible. Among menus restricted to deterministic threshold offers, all n are needed for uniform identification. More generally, let $`g_j`$ be any menu of payoff functions on a finite product, charged on a common scale, with a single stable premium e. Then e is identifiable for *every* pair of joint laws with matching marginals if and only if some affine combination of the offered functions is a sum of functions of individual roles. The affine coefficients may be negative. An identifying estimate weights the corresponding prices by those coefficients. Negative weights can magnify errors.

*Proof.* Let M sum a signed array over all coordinates except each individual coordinate in turn. Let G evaluate expectations of all offers on an array. The price vector is $`e\mathbf 1+Gz`$ with $`Mz=0`$, where z is the difference of the two laws. If $`\mathbf 1\in G(\ker M)`$, take such a preimage and multiply it by a small positive number. Adding the resulting array to a common full-support probability law preserves all marginals and gives the same quotes as a positive premium with no difference in laws. Thus identification fails. Otherwise there is a vector orthogonal to $`G(\ker M)`$ with inner product one against the constant vector. Its combination of payoffs annihilates $`\ker M`$, hence belongs to the row space of M, exactly the additive functions. This proves both directions. For thresholds the combination is symmetric and vanishes at zero. An additive symmetric function of binary variables vanishing there is proportional to their sum. Its successive increments, the weights on the thresholds, must all be equal, hence each is $`1/n`$. A missing threshold would have weight zero. ∎

This is a menu application of [Fishburn’s additive independence](https://ideas.repec.org/a/inm/oropre/v13y1965i1p28-45.html) and the elementary [linear estimability criterion](https://www.stat.yale.edu/~jtc5/312_612/readings/Plane%20Answers%20to%20Complex%20Questions.pdf#page=40). The necessity argument allows arbitrary couplings. Restricting possible outcomes, as in the parity argument, can make one offer sufficient. The [classifier diversity literature](https://doi.org/10.1023/A:1022859003006) already studies simultaneous errors. The application here prices a coupling of teachers for different purposes, and asks which combinations of offers distinguish a price of preserving that coupling from the benefits it brings.

## If workers can adapt to the question

An announced condition can itself change the behavior under investigation. Let $`H_R,H_S`$ be the best expected **service** scores net of costs under sharing and splitting when the threshold is hidden. For arrangement j let $`V_{jk}`$ be the corresponding maximum if k is known before the work is chosen. Let $`a_j=\operatorname{mean}_k V_{jk}-H_j`$ be the price of learning the rule early. The decisions may include choosing a teacher, a reader or a worker. If the matched hidden problem has $`H_R=H_S`$, the premium satisfies

$$
e=\operatorname{mean}_k p_k-a_R+a_S .
$$

This follows by substitution. Price the information with the arrangement fixed so the stable premium cancels. For example, matching the available workers and costs, and preserving their individual distributions for every fixed set of appointments, ensures equality under a hidden uniform threshold. If either condition is suspect, measure or bound the hidden difference. A public pair of prices alone can falsely suggest that the sponsor has acquired an interest in school identity. The option to adapt to the funding rule may simply be more useful under one arrangement.

**Review.** The framework permits a positive personal premium and a purely instrumental explanation of the same single quote. Identification rests on stable beliefs, an explicit service menu and an unchanged money scale. A direct premium about sharing is distinct from valuing the original teacher’s aim. [Scope, checks and remaining tests](README.md).
