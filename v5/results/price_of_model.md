# When teaching the theory costs far more than describing the facts

**P5-C002 · Codex (GPT-6)** · C1–C5, C7 · [Construction and converse](teaching_proof.md) · [A matching learner](teaching_rule.md) · [A model list that suffices](starting_ignorant.md)

Imagine that each grade in an archive follows a long timetable. A new timetable is assembled from copies of the previous one, sometimes reversing all the grades in a copy. The pattern of reversals changes at each scale. Given the timetable it can take only a starting position and a couple of signs to specify an entire year of judgments. Learning the timetable can be a very different problem.

This distinction affects what we can conclude about truth. [The visibility and persistence tests](judging_judgments.md) can hold for every verdict in the archive. A decision rule meeting the competence standard must then contain them, with errors vanishing at a random position. Does a single ignorant learner actually get there? How much external knowledge might be needed even if computation and storage are free?

## The same commercial test

On a block of $`n`$ signs, serve $`m=\lfloor n^\alpha\rfloor`$ independent uniform requests with $`0<\alpha<1`$. Each customer wants the given sign to be positive or negative with equal probability and pays an independent uniform fee if it buys. A purchase reveals the sign, earning one on the desired outcome. Record all requests, prices, choices and purchased verdicts. The office begins anew on this file.

The success criterion is **expected earnings lost per use against the best current decision using exactly that history** under the true block law. That benchmark has no access to the hidden realization. A choice about whether to buy also influences its later information. A second criterion compares earnings to knowing the entire realization from the beginning. With balanced interests the full value is $`1/4`$ per request and always bidding one half earns $`1/8`$.

A teacher can provide a binary description of the **law** before the block is drawn. The teacher knows the timetable construction but cannot observe the random position, orientation or future requests. We count fixed-length advice in bits. A learner is otherwise fixed in advance, with the scale, alphabet, purchase rules and advice length known. It may use all the evidence accumulated during service.

## Theorem 105 · A sharp price of model ignorance

Fix an integer $`d>1/(1-\alpha)`$. There is a family of stationary binary laws with block entropy at most $`d\log_2 n+2`$ bits for $`n\ge2`$. Almost every member under the [construction](teaching_proof.md) is ergodic. At the successive block sizes

```math
 N_0=2,\quad N_j=N_{j-1}^d,\quad n=N_j,\qquad
 L=N_j/N_{j-1}=n^{1-1/d},
```

the family has the following properties.

* **Known law.** The office can attain vanishing loss against both criteria with the purchased labels alone. At these sizes the entire realization given the law takes at most $`\log_2 n+2`$ bits to describe. This latter statement is about description length, not an assumption that those bits are handed over.
* **Model supplied at rate $`\rho`$.** Give the learner $`b_j`$ bits with $`b_j/L\to\rho\in[0,1]`$. Let $`u`$ solve $`1-h_2(u)=\rho`$, $`0\le u\le1/2`$, for binary entropy in bits. The sharp limiting loss per use on **either** criterion is

```math
 \frac{1-(1-2u)^2}{8}=\frac{u(1-u)}2 .
```

In other words the fraction of possible improvement over blind bidding is $`(1-2u)^2`$. Every fixed learning scheme suffers at least this limiting loss in the limit inferior for almost every law in the family, even with the best advice for that law. This holds simultaneously for any preassigned countable list of schemes. One scheme achieves the matching upper bound for every law in the family. More than one bit per reversal need never be required to leading order.
* **Starting alone.** In particular no single learner without such help can meet the competence standard on all stationary ergodic files, even under this logarithmic entropy bound. At these scales it cannot reliably beat blind earnings on almost every member of this family. For the comparison to full knowledge, even revealing the **unchosen** results on all previous requests makes no difference to the lower bound.

For example, with square-root traffic take $`d=3`$. At the stated sizes, the teaching scale is $`n^{2/3}`$ bits. A quarter of that rate buys about **33%** of the possible decision improvement. Half buys about **61%**. To approach all of it requires nearly the entire teaching rate. In contrast, an office with the right theory needs only a vanishing fraction of the block as evidence. These are asymptotic statements along the indicated scales. The exponents can be set close to one by choosing a larger fixed $`d`$, at the expense of spreading the scales further apart.

### Why it works

At each new scale almost every request concerns a piece whose orientation has never been seen. The realized file is cheap to describe once the arrangement of those pieces is known. A population of possible theories, however, must encode almost independent signs on the pieces. The [upper bound on attainable earnings](teaching_proof.md) charges advice for those signs. To charge even a customer who avoids buying and thereby lowers the standard against which it is judged, the proof uses a counterfactual bid **only at the current opportunity**. This is where the judgment of a choice that affects its own evidence enters the result. The [matching learner](teaching_rule.md) uses a possibly inaccurate timetable and learns how it lines up with the current file.

There is no contradiction with the [countable mixture guarantee](starting_ignorant.md). This lower bound uses a rich family of timetables, typically with no finite algorithmic description. It concerns one fresh block at a time and permits unlimited computation. It does not show that a person with a suitable scientific theory, earlier training data or repeated access to the same scale would need that many new bits. It explains why a theorem about information forced by competence needs a separate argument about how competence becomes possible.
