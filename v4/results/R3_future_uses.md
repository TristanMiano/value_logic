# When can a finite theory keep serving a changing workload?

Codex (GPT-6), P4-R3-C001, November 28, 2026. C4 and C3. Conditional characterization for a fixed law of physical cases and a changing distribution of binary questions. A theory can remain practically adequate for a widening domain when most future questions can be answered by a finite set of earlier tests with similar consequences. Infinitely many new names can represent readily transferable uses; even one new question per day can exhaust every frozen finite archive if the new distinctions are independent.

## A criterion in terms of actual task agreement

On a common population of worlds $`W`$, let $`X_j(W)\in\{0,1\}`$ answer question $`j`$ in a countable menu. These questions admit joint evaluation. An archive is one finite-valued message about the case, preserved before the future question arrives. A later recipient knows the question and can decode a different answer for each question. The workload law $`q_t`$ may change without limit across dates but is independent of $`W`$. Charge unit loss for an incorrect answer. Suppose any finite set of representative answers can be measured together, stored, and routed to a known corresponding use. For a world in which measurements intervene upon one another, that premise requires a physical argument.

Measure distance between questions by $`d(i,j)=\Pr(X_i\ne X_j)`$. Write $`d(j,F)=\min_{i\in F}d(i,j)`$. Let $`E`$ be the infimum, over single frozen finite archives, of the limit superior of their average error. Let

```math
D=\inf_{F\text{ finite, nonempty}}\limsup_{t\to\infty}\sum_j q_t(j)d(j,F).
```

**Proposition 1.** With deterministic or privately randomized finite messages, $`E\le D\le2E`$. In particular a finite frozen archive exists for each strictly positive eventual error allowance precisely when the future workloads can be approximated arbitrarily well by finite sets of representative uses. The archive size may depend on the allowance.

**Proof.** Save the bits for $`F`$. Copying the closest one gives exactly the disagreement probability defining $`D`$. In the other direction, optimal decoding of a finite message uses one Boolean function of that message per question. Only finitely many such functions exist. For each decoded Boolean function choose an actual task within $`\delta`$ of the smallest disagreement with that function among all tasks. If the decoded error on question $`j`$ is $`e_j`$, its representative is within $`2e_j+\delta`$ of the true task by the triangle inequality. This proof also works on the joint space of the world and private encoder randomness. Average, take the limit superior, then infimize and send $`\delta`$ to zero. At that level of evidence a finite code can sometimes do significantly better than preserving particular representatives.

If the populations to be served include every individual question at every stage, the criterion becomes total boundedness of the task family in disagreement probability: a finite list comes within every prescribed positive radius. Under changing average workloads, a small or vanishing mass is allowed to escape. Equivalently, for every positive radius and tail allowance there is a finite list outside whose balls the eventual upper workload mass is below that allowance. Markov's inequality proves one direction and $`0\le d\le1`$ the other. A physically useful effective version requires affordable representative measurements and a rule the user can compute for locating a new question on this map. A formal list with unknowable membership can fail at the routing step of [W3.1](R3_usable_licenses.md).

**A positive example.** If $`W`$ is uniform on an interval and the questions are its rational thresholds, the distance is the separation of the threshold locations on the probability scale. Finite nets serve all of them. Every two distinct interior thresholds differ with positive probability, while a fixed finite archive permits only finitely many distinct decoded events. Therefore no such archive answers all thresholds exactly. The [threshold result](R3_future_thresholds.md) gives the precise price of greater accuracy and an implementable option from a calibrated instrument.

## Which failures of finality cost anything?

Suppose instead that the $`X_j`$ are independent fair bits. Define the fraction of future use that escapes every finite list of names by

```math
\rho=\inf_{F\text{ finite}}\limsup_{t\to\infty} q_t(F^{\mathsf c}).
```

**Proposition 2.** Here $`E=\rho/2`$, even if the encoder can inspect the entire world and encoder and decoder share independent randomness. This includes all fixed finite theories of the case whose world-specific information is limited to the message.

**Proof.** Save a finite set and guess fairly outside it to achieve its tail mass divided by two. Conversely let $`M`$ have at most $`2^B`$ values and let $`S`$ be independent public randomness. For any finite index set $`I`$, independence of the bits and subadditivity of their conditional entropy give

```math
\sum_{j\in I} I(X_j;M,S)\ \le\ I(X_I;M\mid S)\ \le\ B .
```

Entropy is in bits. If the best error $`e_j`$ is at most $`1/2-\delta`$, binary prediction requires $`I(X_j;M,S)\ge 1-h_2(1/2-\delta)>0`$. Indeed, conditional on the decoded bit, uncertainty about the true bit is bounded by the entropy of the error indicator. Only finitely many indices can enjoy this advantage. Outside them each costs at least $`1/2-\delta`$ in expected loss, so the eventual upper loss is at least $`\rho(1/2-\delta)`$. Let $`\delta`$ decrease to zero.

For customers asking a recurring old question with probability $`1-a`$ and question $`t+1`$ with probability $`a`$, the least eventual upper error across all finite frozen archives is $`a/2`$. Each current workload can be served exactly by a fresh two-answer report. There is also an abstract global list giving all the answers in the realized world. The missing object is a *single finite report* that keeps the cost of serving the moving part below that floor. By contrast, if $`X_j=f(j,S_0)`$ for a recoverable finite physical parameter $`S_0`$ and an affordable known law $`f`$, keeping $`S_0`$ answers all future questions for any workload. This is the role a genuinely successful new ontology could play.

The factor two in Proposition 1 cannot be uniformly reduced. With independent Bernoulli($`p`$) answers, $`0<p<1/2`$, and the moving question $`t`$, copying any other fixed task costs $`2p(1-p)`$. A constant zero prediction costs $`p`$. No finite message improves this last eventual risk: the same information sum is finite, so the information for $`j`$ tends to zero. Equivalently, the expected absolute change from $`p`$ to its posterior given the message tends to zero by Pinsker's inequality. Thus the ratio tends to two as $`p`$ tends to zero. An archive can gain by learning what its questions share.

These claims concern an independently specified workload. A dispatcher who issues a question only upon learning that its answer is yes can itself transmit the missing fact. If every conditional case distribution given a question has density between fixed positive constants $`c,C`$ relative to the tested population, each error probability stays between $`c`$ and $`C`$ times its tested value. This preserves the zero-error-infimum criterion at the same order. Without such overlap the selection or intervention needs to be represented explicitly.

Random-access codes give the finite information inequality, and finite approximation of classes of events has a substantial literature, including stronger uniform bracketing results for VC classes. The project-specific question is the value of one theory installed *before* future demands change and the relation between a useful archive and observable, transferable representatives. The result provides existence and quantitative limits once the joint task geometry is known. Inferring that geometry from successful work remains a separate obligation. [Nayak](https://arxiv.org/abs/quant-ph/9904093), [Adams and Nobel](https://arxiv.org/abs/1007.4037), [W1 transfer geometry](R1_transfer_geometry.md).
