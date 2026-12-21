# What can be recovered from a judge's record?

P7-C009 · Codex (GPT-6) · December 20, 2026 Pacific · [Results and notation](README.md) · [Checks and limitations](methods.md)

## Which question to ask

A counterfeit is uniform on $`N`$ cards. The surviving set stays uniform after an individual inspection S, a truthful query G on half the set or an erasure. Split odd sizes as evenly as possible. A correct final guess pays K. Excluding a uniform independent card drawn from the original deck pays E.

**Optimal identity search.** Suppose the machine independently works with probability $`0<r<1`$. With $`h`$ turns and $`n\ge 2^h`$ candidates, let $`T_h`$ be $`n`$ times optimal K success. Then

$$
T_0=1,\qquad T_h=\max\big(1+T_{h-1},(1+r)T_{h-1}\big).
$$

*Proof.* S solves one card outright. The remaining branch has at least $`2^{h-1}`$ cards. G produces two such branches when working or one when erased. Weighting each child's probability of success by its size cancels its denominator. This proves the recursion and independence from $`n`$ by induction. G wins the comparison just when $`rT_{h-1}>1`$. With S on ties, use S for the last $`\min(h,\lfloor1/r\rfloor)`$ questions and G before that. Indeed, while using S the successive $`T`$ values are 1, 2, 3, …, and after crossing the threshold they keep increasing.

For $`r>1/2`$ this gives $`2(1+r)^{h-1}`$ when $`h\ge 1`$. Repeatedly optimizing just two questions ahead already implements the full solution. The one-step K judge always selects S, obtaining $`h+1`$ in these units. Always choosing G gives $`(1+r)^h`$, so the value of changing from one-step K to all G before fees is positive exactly when $`r>(h+1)^{1/h}-1`$. At five turns the threshold is .431. A change costs $`(1-r)/n`$ in K success if reduced to the last question.

**Optimal exclusion.** At $`n`$ remaining cards E success is $`1-n/N`$. S reduces expected size by $`2-2/n`$. G reduces it by $`2r\lfloor n/2\rfloor\lceil n/2\rceil/n`$. The threshold on $`r`$ for G to beat S is at most $`7/16`$ for all $`n\ge 8`$ (for odd $`n`$ it is $`4/(n+1)`$). Starting from 128, every unsolved set before any of five queries has at least eight cards. For $`r>7/16`$, any policy has expected next size at least $`n(1-r/2)`$, also true on a solved branch of size one. Repeated G attains equality at every step since all splits are even. It therefore achieves the optimal E success $`1-(1-r/2)^5`$.

**What a price separates.** In the reliable family there is real disagreement at the last move even for full-information judges. At earlier dates the outcomes favoring one appointment also favor acquiring the ability to choose a different action later. A behavioral imitation can deliver the same service. If a client values the E office itself by an additive $`d`$ and sees an identical script costing .008 less, choosing the script over that office implies $`d\le .008`$. The bound needs the *identical* script or a separate price for any difference. The many K buyers who chose the better finishing script face a different comparison. Neither payment alone implies a preference for becoming a different kind of person.

**Related result.** [Sorg, Singh and Lewis (2010)](https://public.websites.umich.edu/~rickl/pubs/sorg-singh-lewis-2010-icml.pdf#page=3) already tested alternative internal rewards to address short planning horizons. [Their planning comparison (2011)](https://public.websites.umich.edu/~rickl/pubs/sorg-singh-lewis-2011-aaai.pdf#page=1) makes leaf evaluation a serious rival. E's one-step score here can be implemented by evaluating leaves. The extra work is to price the choice, exercise, replacement and loss of that authority privately in a solved family. Results about guarantees for greedy inquiry such as [Golovin and Krause](https://arxiv.org/abs/1003.3967) require conditions on the objective. Conditional improvement from S under K is $`1/n`$, *increasing* as uncertainty shrinks.

## Which rewards teach the same lesson

For each machine a pupil observes a score out of $`m`$ independent trials. Given one better port among $`k`$, let $`A_i`$ and $`B_i`$ be the binomial masses at $`i`$ for the best and a weaker port, and $`F_i`$ the weaker port's probability of scoring strictly below $`i`$. Conditioning on $`j`$ weak ports tying the best gives the probability of selecting it under uniform ties,

$$
\sum_{i=0}^m A_i\sum_{j=0}^{k-1}
\binom{k-1}{j}\frac{B_i^j F_i^{k-1-j}}{j+1}.
$$

Which comparisons apply beyond this learner? Let $`Z`$ indicate a working trial. A school supplies only its binary reward. Consider any Bayes-optimal guess after one query about a fresh independent draw of cards, with a fixed action menu and success probability in [0,1] depending only on card and action. Use the same scoring law when the machine erases. Conditional success probabilities $`p_0,p_1`$ given erasure and operation satisfy

$$
p_0\le p_1\le 2p_0.
$$

*Proof.* An observer may ignore a working result. Conversely each of the two best responses contributes at most $`p_0`$ *unconditionally on the side*. Using that response on both sides only adds nonnegative payoff and is feasible without observation. To simulate this reward from C, return one with probability $`p_1`$ after C succeeds, and $`2p_0-p_1`$ after it fails. These are valid probabilities. C always succeeds given operation and succeeds half the time given erasure. The simulation holds at every reliability. Thus the coarser target C dominates the entire class as a [Blackwell experiment](https://doi.org/10.1214/aoms/1177729032). A bounded pupil may fail to exploit this advantage.

**Proof requirements change the comparison.** E pays for justified exclusion. Its two conditional probabilities are 0 and 1/2, while C's are 1/2 and 1. Neither channel simulates the other. A common school that can simulate both must have reports exclusive to working trials with at least half their mass (for E hits) and others exclusive to erased trials with at least half their mass (for C misses). With one bit this requires perfect disclosure. With three symbols it suffices to reveal $`Z`$ half the time and otherwise say “unknown”. Any sufficient school can generate that report by retaining just enough exclusive mass. This is a concrete least upper bound for two channels with binary input, a setting covered by [Bertschinger and Rauh, §4](https://arxiv.org/pdf/1401.3146). Serving particular clients at a price is a separate requirement [treated below](#two-buyers-can-force-factual-disclosure).

## When calendars encode a joint law

**Proposition.** Suppose $`N\ge 2^h`$ and working days $`Z_1,\ldots,Z_h`$ have an arbitrary joint law independent of the counterfeit and the chosen actions. A calendar commits to G on a subset $`D`$ of the dates and S otherwise, stopping if solved. Its expected K payoff is $`V(D)`$. The vector of these judgments determines the entire law and hence the value of any adaptive strategy using the same observation process.

*Proof.* Put $`D_{<t}=D\cap[1,t-1]`$ and $`M(D)=\mathbb E\prod_{i\in D}(1+Z_i)`$. Condition on a full sequence of working days. Each working G doubles the number of surviving groups, an erased G leaves it fixed and each S peels a solved card off each such group. The size bound keeps both children of every working split nonempty and every S feasible until the last date. Each final group contributes one correct guess per $`N`$ possible cards, as does each solved card. Thus

$$
N V(D)=M(D)+\sum_{t\notin D} M(D_{<t}).
$$

Let the last G date be zero for the empty calendar. The terms after the last G plus the initial term have coefficient $`1+h-\max D`$ on $`M(D)`$ with this convention. All other terms refer to proper subsets. Solve in increasing cardinality. Expanding each product gives

$$
M(D)=\sum_{T\subseteq D} \Pr(Z_i=1\text{ for all }i\in T).
$$

Subtract proper subsets to get all intersection probabilities. Starting from the largest sets, subtract strict supersets to get probabilities of exact patterns. This determines the law. The empty calendar's payoff is known. Every remaining price is necessary if the aim is full identification from this list on the unrestricted interior. There are $`2^h-1`$ free probabilities and each price is one linear measurement. This is an exponential construction.

The question here is how to recover the process from *one kind of reward observed under many commitments*. [Predictive state representations](https://web.eecs.umich.edu/~baveja/Papers/nipspsr.pdf) encode a process through predictions of tests. [Reconciling Rewards with Predictive State Representations](https://ijcai.org/proceedings/2021/299) addresses when observation predictions suffice for rewards. Here the direction from rewards back to observations requires the size, intervention and scoring assumptions above.

### A failure that every fixed commitment misses

Let exactly two of days 1–4 work in uniform order and $`B=Z_1`$. On day five let the chance of failure be $`.5+(2B-1)e`$. In a passive market $`e=a`$ throughout. In an active market keep $`a`$ but use $`e=b`$ just after GGGG. Both parameters lie in [−.5,.5]. On that path 32 candidates remain irrespective of B. The marginal fifth success rate is .5. Hence all fixed calendars have identical distributions of the K and E prizes across the two markets, including their joint distribution. In particular, after four Gs the final sets have the same sizes in distribution and the uniform challenge is independent. A record retaining B *jointly* with the prize would carry extra information.

Give K the option, after four Gs, to replace the final G with S at cost $`1/64`$ exactly on the branch $`B=1`$, or instead on $`B=0`$. The conditional gain of switching before exercise cost is $`(.5+(2B-1)e)/32`$. The two programs therefore earn $`e/64`$ and $`-e/64`$ above always G, counting the exercise fee. Always overriding breaks even. The value of the best right is $`|e|/64`$ before an entry fee. Identical fixed scores allow the entire interval [0,1/128] in active markets and either trigger.

**Recovery.** When day one uses S, day five still uses parameter $`a`$. The first inspection solves one card, leaving the other group to split on $`2-B`$ working days before day five. Thus

$$
128V(\mathrm{SGGGS})=7,\qquad
128V(\mathrm{SGGGG})=5.5+a.
$$

This identifies the relevant quantity in passive markets. For either market, pay an extra prize for a correct final guess on GGGGG **only when B was one**. Its expectation is $`(1.5-e)/64`$, sufficient to forecast the price and trigger under the actual rule. This can be computed on archived five-G outcomes with B. It needs no actual veto data. If announcing this prize changes machine behavior, its price may reveal a different law. Scoring archived paired observations avoids that channel of reactivity when the deployment path itself is unchanged. If using the veto apparatus changes equipment behavior even when unused, test it with the equipment installed under randomized enforced nonuse. Unrestricted responses to the trial itself can again separate observation from deployment.

**Precision in this family.** Suppose each available score is known to absolute tolerance $`\epsilon`$, with arbitrary simultaneous errors. For passive markets the minimax absolute error on $`a`$ using all ordinary K calendar scores is $`\min(.5,128\epsilon)`$. Using the known intercept of SGGGG and clipping attains it. To see the converse, only calendars ending G have a nonzero slope. In units of $`128V`$ their slope is the expectation of $`(1-2B)`$ times the number of active groups before day five. Conditional on B, the remaining $`2-B`$ working days are placed uniformly on days 2–4.

| G on day one | No later G before day five | One | Two | Three |
|---|---:|---:|---:|---:|
| No | 0 | 1/6 | 1/2 | 1 |
| Yes | −1/2 | −1/2 | −1/3 | 0 |

The largest absolute slope is one. The scores at zero are jointly consistent with parameters of either sign at the stated radius. With the marked prize the radius becomes $`\min(.5,64\epsilon)`$ for the relevant law in either market, by the same argument. In the prospective test we used the difference of two **sampled** scores as specified. The one-score bound here uses an exact known intercept and a different error model.

## Two buyers can force factual disclosure

Consider one test. The hidden class is equally likely to have reliability .87 or .13. A school observes only $`Z`$, the actual working bit. It sends a single public stochastic symbol. There is no side information. A high client may certify the high class, a low client the low class. A correct certificate earns one, an error loses four, abstention earns zero. Each has an outside service worth .0875. The common service costs .01.

Write $`u,v`$ for a message's conditional probabilities given $`Z=1,0`$ respectively. The contribution of certifying high on this message to the expected return is

$$
\tfrac12\big((.87u+.13v)-4(.13u+.87v)\big)
=.175u-1.675v.
$$

Exchange $`u,v`$ for low. E and C each give the corresponding client one exclusive signal of mass .5 in the favorable state, hence the outside value. Each needs gross return $`q=.0975`$ to break even. For equal priors the best possible error $`L`$ for predicting Z from the report is half the overlap of the two conditional laws.

**One public bit.** Since no message is profitable for both clients, each needs its own symbol. Call the false-high probability on an erased trial $`\alpha`$ and the false-low probability on a working trial $`\beta`$. Both clients succeeding requires

$$
.175(1-\beta)-1.675\alpha\ge q,\qquad
.175(1-\alpha)-1.675\beta\ge q.
$$

Add them. Then $`L=(\alpha+\beta)/2\le (.175-q)/1.85=31/740`$. Symmetric flips of this probability attain equality. With zero tuition the maximum error would be .04730.

**Three or more symbols.** For any set of messages on which the high client acts, its gain is at most .175 times the difference of the two probabilities of that set. Hence total variation is at least $`q/.175`$, so $`L\le (1-q/.175)/2=31/140`$. Reveal the actual bit with probability $`q/.175`$ and otherwise emit a third symbol. This attains the bound for both clients. Under strict demand the bounds are suprema approached from below. The effect extends to the hidden class. Its two report distributions differ by .74 times the difference between the working and erased distributions. Optimal class error is $`.13+.74L`$, at most .161 for a binary service and .294 for a ternary one.

A public random clock can announce whether this is a disclosure round, leaving just one more bit to transmit. Alternatively send a separate bit to each client indicating whether its own certificate is justified on that round. The pair jointly implements the three outcomes. A claim about information forced into a common score must count these resources. The bounds concern actual expected service, a stronger requirement than observing two purchases.
