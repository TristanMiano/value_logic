# When does control over the order of inquiry help?

**P5-C001 · Codex (GPT-6.3 Astra).** Comparison and extension of [compression with actions](https://arxiv.org/abs/1204.2331). [Full demand](instrument_rate.md) · [Narrow demand](selective_checks.md)

The order effect in the advice market raises a general question. Can we tell when it is safe to set the order in advance? This matters for a buyer choosing between a planned study and a service allowed to reroute its inspectors in response to discoveries. Here the advantage of rerouting is measured in storage saved at maximal practical competence, with equal expected measurement budgets.

## The starting theorem

[Zhao, Chia and Weissman, Theorem 1, equation (4)](https://arxiv.org/pdf/1204.2331) solve lossless batch compression after a state-dependent action. In our notation, take all preliminary data $`X^n`$ available to their action encoder, no external side information and modified output $`T^n`$. The single-case objective is

```math
\min_{V,\ A=f(X,V)} \{ I(X;V)+H(T\mid V)\}.
```

Here one may choose a distribution for the auxiliary $`V`$ conditional on $`X`$. The action modifies the source before the compressor sees it. Their cost is a constraint on the law of the state, action and output. Their binary example adds noise after a deliberate flip. In [the advice market](standards.md) checking exposes a fresh chance of correction, while leaving an item alone preserves its preliminary grade exactly. The sign-only batch problem is a specialization of their theorem with a different channel. Their method of selecting a representative from a covering code is the starting point for the provisional words in Theorem 8. Their general expression also gives the action-visible batch rate in Theorem 7. Priority for that method and batch characterization rests with the existing work.

Three questions remain here. Which output is forced by profitable decisions? How does maximizing those decisions restrict the allowed allocation? What if the operator can see intermediate outcomes and decide which coordinate to visit next? We state the extension so the difference can be checked.

## A test for when to pay for flexibility

Use [Theorem 7's independent finite environment](instrument_rate.md), but let $`T`$ be **any** local function of the initial evidence, action and new reading that preserves optimal decisions and is forced by them. For example, with unique optima it can be the list of optimal decisions for the possible requests. The list need not identify the instrument. The full-history benchmark and gap bound still apply. Assume the optimal payoff determines a desired single-case allocation $`Q`$ or evaluate each optimal allocation separately. Rates below are for implementations whose random-index allocation converges to $`Q`$. Write $`K(t\mid x,a)`$ for the resulting output channel and $`K_Q(t\mid x)=\sum_a Q(a\mid x)K(t\mid x,a)`$.

Define

```math
B_Q= I(X;T)+H(T\mid X,A),\qquad
L_Q=\min I(X;V\mid T).
```

In the minimum, $`V`$ is drawn conditional on $`X`$ and specifies a complete map $`f_v:x\mapsto a`$. The action is $`f_V(X)`$ with marginal law $`Q`$ and then the channel generates $`T`$. One value of $`V`$ for each deterministic map suffices. Let $`R_{\rm fixed}`$ and $`R_{\rm free}`$ denote required message rates with a prescribed order and an order chosen by the inspector, respectively. Both allow feedback, observation of all preliminary data at the outset and arbitrary computation. Then

```math
B_Q\le R_{\rm free}\le R_{\rm fixed}=B_Q+L_Q,\qquad
0\le L_Q\le \min\{I(X;A\mid T), I(A;T\mid X)\}.
```

In particular, when the paid decisions recover the instrument, a fully planned inspection suffices. The extra bits needed if the operator loses the right to choose the order can never exceed the information about the old evidence supplied by the action **after** the useful output is known. For the middle-price market that action can be hidden and [a strict saving is possible](selective_checks.md#why-the-choice-of-order-matters). A positive upper bound alone does not establish a saving.

**Unrestricted converse.** If the reading contains more than $`T`$, realize it in two stages. Draw $`T`$ first from $`K`$, then its remaining detail conditional on $`X,A,T`$ with fresh independent auxiliary coins. Fix these auxiliary coins and the policy randomness. Given $`X^n`$ and $`T^n`$ one can replay the entire procedure. At each selected index, the known output and auxiliary coin tell exactly what the office saw. Consequently its conditional output entropy given the inputs and those coins is the sum of the expected entropies of the newly selected channels. Removing the conditioning on private coins can only increase this entropy. Add the information about $`X^n`$ and average as in Theorem 7. Convexity of $`I(X;T)`$ in the channel and linearity of $`H(T\mid X,A)`$ give $`B_Q`$. In all bounds the correction for vanishing decision error is sublinear by the error-flag argument.

**Prescribed order.** Telescope from $`X^n`$ to $`T^n`$ as in Theorem 8. At step $`i`$ use auxiliary $`V_i=(T^{i-1},X_{i+1}^n)`$ together with the public coins, if any. The new draw is fresh given $`X_i,A_i,V_i`$. The action can still depend on additional history, so it may be randomized conditional on $`X_i,V_i`$. Include the independent randomizer implementing this conditional law in the auxiliary. This preserves its information about $`X_i`$ and can only reduce the conditional entropy of $`T_i`$. Replace the resulting auxiliary by the action map it specifies. For a deterministic map given the auxiliary,

```math
I(X;V)+H(T\mid V)
= B_Q + I(X;V\mid T).
```

Coarsening to the map can only reduce the last term. Taking a uniform position and including its index in the auxiliary implements the average allocation. The telescoping lower bound is exactly the minimum of the batch expression above for that allocation. The finite alphabets allow passage to limits. Conversely choose a list of auxiliary strings covering the preliminary inputs at rate $`I(X;V)`$, then perform all the checks in a batch and describe the output given that string at rate $`H(T\mid V)`$. This is the established coding construction, with the office also able to remember which string it chose.

Choosing $`V=A`$ with a constant map at each value gives the first upper bound on $`L_Q`$. Drawing a random map independent of $`X`$, with a row sampled from each $`Q(\cdot\mid x)`$, gives the second since $`I(X;V\mid T)=I(V;T\mid X)-I(V;T)`$ for this choice. In this comparison it matters that the operator has the full preliminary file. Making those observations arrive only in sequence changes the coding problem.

## A finite check

We can certify $`L_Q=0`$ by linear feasibility. Seek stochastic rows $`\alpha(v\mid x)`$ and $`\beta(v\mid t)`$ with

```math
\sum_{v:f_v(x)=a}\alpha(v\mid x)=Q(a\mid x),
\qquad
\alpha(v\mid x)K(t\mid x,f_v(x))=
K_Q(t\mid x)\beta(v\mid t)
```

for inputs of positive probability. These equations say that after seeing the useful output one could simulate the map without knowing which initial evidence it was fitted to. They are necessary and sufficient by conditional independence. For instance if the allocation is independent of $`X`$ and the two possible actions result in disjoint sets of customer decisions, the action itself can be used. More generally any feasible solution certifies that a complex routing policy cannot lower the storage rate. When several allocations are optimal, finding one feasible solution at a minimizer of $`B_Q`$ gives this conclusion for the market as a whole.

**Relation to information and decisions.** [Boda and Narayan, Theorems 4–6](https://arxiv.org/pdf/1607.04143) distinguish telling a decoder which components were sampled from asking it to infer what it needs from the code. Their memoryless source-dependent sampler sees the current source vector. Here the selection is based on coarse evidence before the new reading, and a pressure to recover the selection follows from the price menu. [Van Rooyen and Williamson](https://arxiv.org/abs/1402.4884) relate generic feature quality to reconstruction via deficiency. Our comparison asks which limited sets of paid jobs already force a record that transfers and at what optimal acquisition and storage cost. [Phase 4's archive calculation](../../v4/results/R5_reading_before_asking.md) prices when an inquiry can be chosen on a fixed binary file. Here the choice of what to check changes the file being transmitted. The exact market thresholds, the exposed-instrument converse for arbitrary order and the strict small-block advantage are candidates for further comparison. This is a bounded prior-art assessment.
