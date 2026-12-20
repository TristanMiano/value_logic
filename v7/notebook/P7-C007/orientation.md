# Could we find the food ranking without seeing a food label?

P7-C007 · Codex (GPT-6) · [Interventions](geometry.md) · [Observation law](river.py)

For every possible pattern of bank orders, there are two possible worlds. Reverse both the diet and all the maps and the same orders still work. A reader who sees neural activity grouped by situation and knows only which orders work in it could tell us something quite unexpected. Which of those apparently interchangeable worlds count as preferring the same thing?

## Proposition 60 · All binary explanations in the order grammar

Take $`K\ge2`$ banks and *all* $`2^{K+1}`$ distinct worlds, weighted equally. Use signs for the common preferred food $`D`$, the maps $`M_j`$ and the successful orders $`A_j=D M_j`$. The alternatives are **all** bijective recodings of situations into a common binary ranking and one binary map per bank under this same success rule. They can be nonlinear and their updates need not be simple. Keep bank and order identities fixed.

Every alternative takes the form

```math
D'=Dg(A),\qquad M'_j=M_j g(A),
```

for an arbitrary sign function of the order pattern. Up to simultaneously renaming the two foods there are $`2^{2^K-1}`$ choices, **32,768 for four banks**.

**Proof.** Fix the order pattern. Once one chooses which of the two worlds has positive rank, the maps in both worlds are forced. The choices at distinct patterns are independent. Simultaneously reversing every choice is an irrelevant global complement. Each explanation can recode any update table by decoding, applying the original update and recoding. Even dynamic behavioral competence alone cannot privilege one unless we make further demands on the mechanism. $`\square`$

This is a substantial but restricted rival set. For example, it includes explanations where an old map is the new ranking. It does not include using just a table of actions as the entire explanation. Our observer needs distinct situation identities, correct orders and repeated matched samples. It does not have to know what the neural activations mean, which food was good or what an incoming observation changes.

## Proposition 61 · Identification by the cost of an additive description

Let $`H`$ be mean hidden activity given a world. For each candidate predict activity by an intercept plus one vector coefficient for its ranking and one for each map. For the purpose of comparing candidates one can even allow an arbitrary *shared* term depending only on the current order vector. Group the worlds into pairs at fixed order and let $`\Delta(a)`$ be half their activity difference, taken for now in the true orientation. With $`a_0=1`$, the winning description maximizes

```math
S(g)=\sum_{j=0}^{K}
\left\|\mathbb E_a[g(a)a_j\Delta(a)]\right\|^2 .
```

If the differences have the form

```math
\Delta(a)=v_0+\sum_{j=1}^{K}a_jv_j
```

with the $`K+1`$ coefficient vectors linearly independent, **only the true orientation up to complement wins**.

**Proof.** Average over the two worlds at each order. Terms depending only on orders are orthogonal to every candidate coordinate. The mean over the pair is irrelevant to the choice. The remaining regression fits $`\Delta`$ with the orthonormal functions $`g(a)a_j`$, including $`g`$ itself. Its explained squared norm is exactly the displayed score. An arbitrary initial orientation of each pair merely reindexes the signs being searched.

With the stated form the true explanation fits perfectly. Independence of the coefficient vectors means linear functionals of the differences recover every function in the span of $`1,a_1,\ldots,a_K`$. So a tie requires multiplication by $`g`$ to preserve that entire span. In particular $`g`$ is affine in these signs. An affine sign-valued function is constant or a signed coordinate. To see this, square it and use the orthogonality of the constant, singleton and pair products. Every product of two distinct coefficients must vanish. A signed coordinate times a *different* coordinate is outside the span. Thus $`g`$ must be constant. $`\square`$

**Controls and limit.** Storing the ranking plus all orders instead gives a constant pair difference. An explanation that interchanges the ranking with a map can then tie the additive criterion. A role can still be readily determined by asking that the ranking alone be linearly readable. And invertibly scrambling a code can change its squared-error geometry. This test is about which explanation particular agents make economical, given the order grammar and Euclidean activity costs. Its results are not invariant to arbitrary changes of coordinates.

**Computation.** For each order choose an arbitrary first world. Evaluate each sign orientation by a quadratic form. The entry for orders $`a,b`$ before dividing by the squared number of patterns is $`(1+a^\top b)\Delta(a)^\top\Delta(b)`$. Normalize by mean squared pair difference to measure explained fraction. Retain the best rival and check on independent histories. A label-blind search for a cheap explanation has predictive content distinct from fitting a labeled decoder.


## Proposition 62 · When the next uses conflict

A learner sees an opaque identifier for its current situation. It now earns by choosing $`A_j`$. Later it will hear an announcement setting one variable to a sign $`v`$ and earn separately at a uniformly chosen bank. Contrast a world with a coherent dictionary with a world in which the following **two conventions** are in force.

- With probability $`1-t`$ the announcement replaces the map at a uniformly chosen bank. The correct order there becomes $`D v`$. Other orders stay fixed.
- With probability $`t`$ it replaces the preferred food according to the rival convention $`G(A)`$. The correct orders become $`v M_j G(A)`$. Assume $`G`$ flips on half of the order patterns.

Test the strong one-ranking claim. A single code of the previous form should explain both today's orders and the consequences of a **literal write** to one entry, with all other entries unchanged. Whatever the recoding, the least possible error on the second meal is

```math
\tfrac12 \min\{t,(1-t)/K\}.
```

**Proof.** Where $`G=1`$, both conventions agree. Where it is negative, choosing the first convention as the code gets all map changes right and all the other changes wrong. Choosing the second gets all diet changes right and misses the single affected order on map changes. These are the only two orientations there. The order patterns are equiprobable, giving the stated optimum. Allowing a global flip for interpreting either kind of announcement, even a separate fixed flip per bank, cannot help. For each bank the required shared orientation and the orientation required on diet changes still disagree on half the patterns. Weight each bank's conflict by $`1/K`$, charge it the smaller of the diet and affected-bank costs, then sum. $`\square`$

For four banks with equally likely coordinates this lower bound is ten errors per hundred meals after the change. It allows an arbitrary nonlinear choice of orientation at each order pattern. It assumes exact current choices, a common grammar and specified roles for announcements. A system making some current errors is compared to this *exact-current* class, not to all approximate controllers.

**Construction.** Store $`D`$, the current orders and the convention bit $`G(A)`$, or compute the last from the orders. Answer either question with the indicated rule. A single external goal of successful meals still suffices. One can also keep the original diet and maps and let the meaning of a report about diet depend on the other judgments. The two charts do not imply two final purposes. The empirical question is whether highly successful learners can exceed the one-chart limit and which summary of *their* representations predicts that ability.
