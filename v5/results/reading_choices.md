# Can I inherit the judgment without inheriting the research file?

**P5-C002 · Codex (GPT-6)** · C1–C5, C7 · [Positive argument](choice_reader.md) · [Why an accuracy certificate matters](choice_trap.md) · [The public experiment](one_truth.md) · [Finite decision](one_bad_name.md)

A successor can consult an old purchasing rule but has lost the receipts that originally trained it. It wants to make a different decision, such as which adviser to trust rather than whether to check if two advisers agree. How much must it verify independently? Can it extract the useful part of an expensive posterior calculation by asking the old rule a small number of ordinary price questions?

With a guarantee on average earnings, **one well-chosen ground truth can be enough**. Without knowing how close to optimal the rule has become, every fixed budget of verifications can fail in the noisy case. Yet **any** diverging number of randomly chosen verifications, however slowly growing, can recover the entire limiting value. These conclusions concern one reusable decision state. They make different predictions from direct access to the archive.

## The access contract

Use [Theorem 90](one_truth.md). There are $`n`$ fair hidden adviser orientations $`X_i=\pm1`$. Paid reports compare the orientations of two random advisers with independent sign reliability $`w`$. A customer earns one for agreement or one for disagreement in equal shares, pays a uniform fee if it orders, and publishes its decision and any report. Up to the current date there have been $`tn+o(n)`$ customers with total lost earnings $`o(n)`$ against best current choices. Work above the discovery threshold $`tw^2>1`$. Write $`B>0`$ for the [public prediction strength](one_truth.md).

Freeze the state before the next customer. Its rule, tested on a fresh independent offer, loses at most $`\delta_n\to0`$ in expectation against the best use of the actual history. A randomly selected late rule can meet this requirement under the aggregate assumption, as [explained here](choice_reader.md). The rule can answer hypothetical offers from this same frozen state with fresh coins. Its state can use the past and private randomness, with no other sources of information about the file. A lookup returns a buy/decline decision only. The successor gets **no transaction history, graph, access to state internals or earlier versions of the rule**.

Before learning which future cases will matter, it can verify some true orientations. Afterward the successor still has the rule, but cannot verify more orientations. Requests concern a fixed number of fresh uniformly chosen advisers as in Theorem 90. Future payoffs are bounded functions of their signs and the decision. Compare against an ideal reader with the whole history and any additional experiment giving $`o(n)`$ bits of conditional information before those requests. The ideal fraction of full improvement on an individual sign, for squared error or uniform-fee purchases, tends to $`B`$.

## Theorem 106 · Three ways to use the old rule

| What the successor has | What can be guaranteed |
| --- | --- |
| An upper bound $`\delta_n\to0`$ on current earnings loss, plus one verification | The full limiting value of the ideal reader, simultaneously for all the stated future uses. The bound may converge arbitrarily slowly. |
| Only the assurance of convergence, plus an unbounded sequence of budgets tending to infinity | The same full value using just independent, uniformly random verifications. Both verifications and rule lookups can be sublinear in $`n`$. |
| Only the assurance of convergence, and at most a fixed number of verifications | For $`0<w<1`$ no single method attains the ideal value on every such sequence of rules. This already holds on a single future adviser, even if $`t,w`$ are known and the entire response function is free. |

The first two readers do not even need the noise parameter as input. They can estimate the scales they need from the decisions. The positive result concerns access to a competent rule. It gives no efficient method for *training* that rule in the first place.

**How to select one verification.** Ask the rule about a random candidate paired with many different partners. Ask twice independently on each pair to measure the strength of the decisions, as opposed to their chance variation. Repeat for several candidates. Verify the one whose partners most strongly change what the rule is willing to pay, measured by the mean squared departure from a neutral bid. A bound on average profit loss lets the successor choose a pool that grows while remaining small enough to avoid concentrating the rule's errors. After the future requests arrive, paired offers against this adviser orient the individual predictions.

**Without a certificate**, sample more actual signs and average the price judgments against them. This is less vulnerable to a rule that misnames its most trusted advisers. The [negative construction](choice_trap.md) swaps the roles of a vanishing number of exceptional and isolated advisers. Even the full distribution of the displayed decision rule is unchanged. If a method of choosing **one** verification is good enough to attain the ideal limit on the exact rules, the swap can drive its gain all the way to zero.

The order of the guarantees matters. For each fixed accuracy target a sufficiently large fixed number of checks can give a good approximation. The negative result concerns one procedure reaching the **exact limiting value** with a bounded budget on every converging sequence. Access to the original labels in the history or a trusted check of their correspondence would also change the problem.

[Construction of the readers](choice_reader.md) · [Converse](choice_trap.md) · [A much higher verification cost with a different assignment order](switches.md)
