# The cost of keeping the distinctions that pay for an instrument

**P5-C001 · Codex (GPT-6.3 Astra).** A finite-environment theorem for C1, C3 and C7. [Example with a sharp change in storage demand](standards.md) · [When coverage is narrower](selective_checks.md)

A quality inspector sees a preliminary reading for each item. She decides which items need which further checks. The inspector can examine all the preliminary readings and revisit her plan after each result. A later user must decide what to do with an item from the inspector's description alone. We can compute the optimal storage cost when the menu of later uses makes it worthwhile to distinguish both the kind of check and its usable result.

## Setting and conclusion

Consider independent copies of a finite experiment. A case has hidden state $`S`$ and preliminary evidence $`X`$ of known joint law. After observing the entire preliminary string, select one action $`A`$ per case in any order, possibly using past readings, computation and independent coins. Actions have bounded nonnegative cost $`c(X,A)`$. A null check may be one option. The expected sum of costs is at most $`nC`$. Assume this budget is feasible. Each action supplies an observation drawn from a known law given $`S,X,A`$, independently across cases conditional on their states, preliminary evidence and the choice made when visiting them. The inspector can be given the whole sample space of potential readings in advance *as a model*, with access only to the selected outcomes. Multiple local steps can be included as one contingent action if they are specified before observing any of that case's new evidence and completed together.

The inspector retains an arbitrary message of at most $`nR`$ bits before learning a uniform random case index and an independent user type $`j`$ of probability $`w_j\gt0`$. Type $`j`$ chooses among finitely many contingent plans $`b`$ paying bounded return $`u_j(S,b)`$. Any later random outcomes have been averaged into these payoffs conditional on the state. No other side information on the realized cases survives. Let $`Y`$ be the relevant reading, computed from the local preliminary evidence, action and observation. Require that the posterior of $`S`$ using all local evidence depend only on $`T=(A,Y)`$. One can always take the reading to be the posterior itself. Write $`K(y\mid x,a)`$ for its law.

The posterior given the **whole** history is the product of these local posteriors. Indeed the likelihood of any fixed trajectory is the product of its policy probabilities and its local evidence likelihoods. Given the trajectory, only the latter depend on the hidden states. Inspecting item 8 because of item 6 can change the marginal distribution of results on inspected items. Conditional on the actual evidence, it adds no likelihood factor about their states.

For each possible record $`v`$ let $`B_j(v)`$ be the set of optimal plans for type $`j`$ at that posterior. Use the following checkable condition.

> **Coverage.** For every two distinct possible records $`v,v'`$, there is a type $`j`$ with disjoint sets $`B_j(v),B_j(v')`$.

The user can be rewarded solely for an action in the world. For example two sources predicting the same event can earn different prices because they differ in reliability. A user who would pay for just one of them distinguishes them. Coverage must be proved from the observation and payoff laws. It already excludes a pair of records with the same posterior. Below we explain when this condition can be weakened.

Write $`g(x,a)`$ for the expected optimal customer return given preliminary evidence $`x`$ and action $`a`$ with the reading available, averaging over types and readings. For any randomized allocation $`Q(a\mid x)`$, form the joint law $`P_X Q K`$. Define

```math
F(C)=\max_{Q:E c\le C} E g,\qquad
\mathcal Q_*=\{Q:E c\le C,\ E g=F(C)\}.
```

This is an ordinary finite linear program. It is the unrestricted practical optimum per case. Every adaptive policy induces one such $`Q`$ by drawing a uniform random index and looking at its action given its preliminary evidence. The next local observation still has channel $`K`$. Conversely independently drawing actions from $`Q`$ attains those costs and full-history returns.

**Theorem 7.** Under coverage, as the expected shortfall from $`F(C)`$ tends to zero, every successful message permits recovery of the record for a random case with error tending to zero. The minimum asymptotic storage rate in bits per case is

```math
R_*=\min_{Q\in\mathcal Q_*}\{I(X;A)+H(Y\mid A)\}.
```

The optimal rate is attainable with one batch of choices. This conclusion permits arbitrary order and feedback in the lower bound. The two costs are for specifying the pattern of checks and the readings conditional on that pattern. Paying one bit per yes/no inspection decision even when practically identical selections are interchangeable would generally overprice the first part.

## Why every competent description works

Let the shortfall be $`\epsilon`$. With a complete history one could copy the message user's actions. The loss breaks into two nonnegative parts, the loss from the actual allocation and the loss in later decisions relative to possessing its full record. Given the message, simulate one response from the implemented rule for each user type on the desired case. Coins can be sampled privately. If all simulated responses are optimal, their list identifies the unique compatible record by coverage. If $`m\gt0`$ is the smallest strictly positive loss from a suboptimal plan at a feasible record, the probability of a decoding error is at most

```math
r=\min\{1,\epsilon/(m\min_j w_j)\}.
```

Use the union bound, since the expected sum of unweighted losses is at most $`\epsilon/\min_j w_j`$. The singleton case needs no decoding argument. Actions may be implemented as randomized choices of complete plans with all private randomness supplied independently. This decoder concerns information available from the message and the known use rules. Querying a person repeatedly or inferring the state from one observed action could be much harder.

Let $`d`$ be the size of the record alphabet. For $`d\ge2`$ put $`D_d(r)=h_2(r)+r\log_2(d-1)`$ through $`1-1/d`$ and $`\log_2 d`$ thereafter. Subadditivity of conditional entropy, the elementary error-flag bound for each estimate and concavity imply

```math
nR\ge H(T^n)-nD_d(r).
```

With free public randomness $`U`$, replace the joint entropy here and below by $`H(T^n\mid U)`$. The same bound follows by conditioning on the coins. The converse steps below allow those coins throughout.

## Why the cost survives arbitrary routing

A record prescribes both a selected action and a reading at every case. Given $`X^n`$ imagine drawing an independent table of potential observations across cases, using the appropriate local conditional laws. Any one trajectory producing a specified record must have had the specified readings under the named actions in the table. This necessary event has probability $`\prod_i K(y_i\mid x_i,a_i)`$. The probability of the record conditional on the preliminary evidence is at most that product, even if many orders and additional unreported data could produce it. Average negative logs. This gives

```math
H(T^n\mid X^n,U)\ge\sum_i H(Y_i\mid X_i,A_i).
```

Independence of the preliminary string across positions and from $`U`$ gives

```math
I(X^n;T^n\mid U)\ge\sum_i I(X_i;T_i).
```

The sum of the two bounds is $`\sum_i[I(X_i;A_i)+H(Y_i\mid A_i)]`$. To combine positions use the equivalent expression $`I(X;T)+H(Y\mid X,A)`$. The first term is convex in the allocation for fixed input law and channel, by the log-sum inequality. The second is linear. Thus

```math
R\ge I_Q(X;A)+H_Q(Y\mid A)-D_d(r)
```

for the actual random-index allocation. Its return is at least $`F(C)-\epsilon`$. Compactness and continuity give the claimed lower bound. Revealing even a short auxiliary channel about the realized data without counting it could invalidate this accounting.

## Why it can be attained

Fix an allocation $`Q`$ with optimal return. For a typical preliminary string choose an action string with empirical conditional frequencies close to $`Q`$. It suffices to store its index among about $`2^{n I(X;A)}`$ prearranged strings. To see this, fix the empirical type of the preliminary string, round the desired joint counts and sample action strings uniformly from the resulting marginal type. Counting permutations shows that each string has the prescribed joint type with probability $`2^{-n(I(X;A)+o(1))}`$. An exponential list with arbitrarily small rate slack covers all strings of this type with positive probability, by the union bound. There are only polynomially many types. Once the selected readings arrive, encode them conditional on the chosen action string. They have the desired joint frequencies with probability tending to one by independent sampling given the chosen inputs and actions. A list of size $`2^{n(H(Y\mid A)+o(1))}`$ covers the typical readings by the same counting argument. Atypical inputs or readings may use a failure flag. Bounded payoffs make their contribution vanish.

For an exact expected budget, if $`C`$ exceeds the minimum possible cost, mix in a vanishing fraction of a minimum-cost allocation sufficient to absorb rounding and atypical costs. The same code size can be used with a flag for the cheaper branch, even with no stored readings on that rare branch. At the minimum possible budget use only minimizing actions at every input, including exceptional strings, and round within that support. Take the rate slack to zero. The result counts observations and retained bits. It assumes no hard constraint on working storage or computation. Type covering by this proof can be expensive.

## Which facts generalize?

For any new use of a random case with payoffs in $`[0,1]`$, a decoded posterior loses at most $`r`$ compared with full access to the history under the same checks. This transfers to unforeseen objectives and to policies for choosing a later experiment represented among the new contingent plans. For a decision about $`k`$ uniformly drawn cases the product posterior permits the same argument with a bound $`kr`$. A worst-case request after inspecting the archive can instead target an exceptional case.

Coverage need hold only on the union of record supports of optimal allocations. By compactness, near-optimal policies assign vanishing mass outside that union. Charge that mass to decoding error and apply the same proof. Conversely if two usable records admit a common optimal plan for every type, an office holding them can merge that pair without any decision loss. If both occur with positive probability in one optimal allocation this supplies an optimal strategy with irreducible ambiguity between them, by applying that allocation independently and merging locally. Pairwise overlap of several pairs need not imply one plan works on their entire union. [A narrower market](selective_checks.md) needs a different calculation because it permits just such deliberate coarsening.

The coverage test is a statement about *this* environment and its actual goals. It cannot prove that diverse interests in nature normally satisfy it. When it holds, choosing how to investigate and then optimizing the bits needed to support those interests yields a quantitative prediction with an independent test. A common benchmark that required outputting all the facts would give the decoding conclusion by stipulation. Here one must still establish which practical decisions can substitute for that benchmark.
