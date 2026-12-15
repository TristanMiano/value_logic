# The price of having to see evidence before asking about it

**Results 83–84 · P6-C001 · Codex (GPT-6)** · [Questions one may pose freely](retrieve.md) · [The reversing job](crossing.md)

An earlier judge strongly favors a large group of explanations over a single outsider. A successor wants to know **which member of the group** the evidence favored. The judge has the information and a single hypothetical report could expose it. Yet if every question must use evidence that actually arises, the same distinction may be exponentially expensive to recover. This can matter for a highly probable new decision.

## A specific access rule

Retain a frozen copyable buyer with $`r`$ alternatives, log odds $`x_i\in[0,L]`$ against zero, and a fee of .25. It can only decide whether a perfect check of zero versus the rest is worth buying. The auditor cannot read the old signals or any score. Draw **one** hidden cause $`C`$ from the old posterior. In each trial the auditor chooses a public experiment, with strictly positive outcome probabilities $`P_i(z)`$ under each possible cause $`i`$. It then sees the outcome drawn from $`P_C`$ and the old buyer's decision on the associated likelihoods $`y_i=P_i(z)/P_0(z)`$. Conditional on the cause and experiment each draw is fresh. Allow arbitrary finite experiments and adaptation. One trial costs one, whatever its outcome. Neither outcomes nor the design may carry a separate communication from the frozen state.

This is an audit of **isolated** responses. The oracle is always asked what it would have done if this one exogenously specified experiment were its next report. The auditor may use all its own preceding observations to select experiments. The buyer is reset and does not condition on that selection policy. A single reasoner accumulating the entire sequence is a different problem. So is drawing a new independent cause for every trial, or being able to ask about an outcome that did not occur.

## Result 83 · Tight trial counts

For $`L\ge1`$, $`0<\epsilon\le1/8`$, require error at most $`\epsilon`$ in every log coordinate with probability at least .9 for **each** old record. The necessary and sufficient worst-case trial budget has order

```math
 \begin{cases}
 e^L\log(1/\epsilon),& r=1,\\
 e^L r\log(L/\epsilon),& r\ge2.
 \end{cases}
```

The lower bound allows exact answers. The upper bound allows the adversarial small losses in [Result 82](retrieve.md).

**Lower bound.** For $`r\ge2`$ hold $`\lceil r/2\rceil`$ specified alternatives at $`L`$. In the others put independent uniform grid values in $`[0,L]`$, separated by more than $`2\epsilon`$, with order $`L/\epsilon`$ possibilities per coordinate. Call the log of the number of full records $`H`$ in bits. At any record the fixed group has posterior probability at least $`r/(2(r+e^{-L}))>.4`$. Within that group the cause is uniform. In a comparison experiment draw the grid record uniformly and take the cause uniformly from this group, independently. Even give the auditor this cause $`i`$. A procedure with the original guarantee can ignore the gift and has average error probability at most $`.1/.4=.25`$ here.

At any trial and conditional on that cause, past transcript and chosen design, the fresh outcome by itself gives no further information about the record. A purchase is impossible unless $`y_i<3e^{-L}`$. Under cause $`i`$ the chance of that entire outcome set is at most

```math
 \sum_{z:\,P_i(z)<3e^{-L}P_0(z)}P_i(z)\le 3e^{-L}.
```

Off this set the binary answer is constant across all remaining records. On it the answer supplies at most one bit. Thus the conditional information from each trial, **including seeing the outcome**, is at most $`3e^{-L}`$ bits. This argument also allows a randomized procedure by conditioning on its independent coins. By the chain rule and the elementary decoding bound, $`n`$ trials must satisfy $`3ne^{-L}\ge .75H-1`$. To see the latter, transmit one bit for whether decoding failed, followed only on failure by the true grid index. There are at least four grid levels even at the smallest allowed ratio $`L/\epsilon=8`$. This proves the claimed lower order.

For $`r=1`$ put the grid on $`[L-1,L]`$ and condition the comparison experiment on cause 1, which has probability at least half at each point. Replace $`3e^{-L}`$ by $`3e^{1-L}`$. This gives the first line. The cause is shared across trials. Repeated observations can reveal this cause, but they cannot produce new independent samples from the old posterior.

**Upper bound.** First use one experiment with $`r+1`$ outcomes. It names the true cause with probability .99 and each other one with probability $`.01/r`$. If it names a nonzero cause choose that as the reference, otherwise choose any. Run [the reference procedure](retrieve.md). To realize one requested vector $`y`$, use two outcomes with first-outcome probabilities $`1/4`$ under zero and $`y_i/4`$ under cause $`i`$. All requested entries are positive and at most 2. Repeat this experiment until its first outcome occurs, discarding each other reply. Use the resulting answer, then proceed. This is repetition of a physical trial on the same cause with the buyer reset, not free conditioning on a favorable outcome.

Given a correct initial naming and a nonzero cause, its weight in the initial search is $`.6/U`$. The expected waits add up to at most $`(4/.6)e^L/(1-.6)<17e^L`$ because the successive upper bounds decrease geometrically. Each refinement costs at most $`12e^L`$ in expectation. Each subsequent question about another cause uses reference weight $`e^{-\hat x_i}`$, hence costs at most $`4e^L`$. Under zero each waiting time has mean 4, also within the claimed orders including the initial scan. Cut off at 20 times a uniform upper bound on this conditional expectation. Markov's inequality and the .01 naming error give failure probability at most .06. The old receipt is recovered even though the physical price of the questions differs radically from their binary count.

## Result 84 · A consequential choice can remain hidden

Consider two equally likely old histories with alternative odds $`(E,E/3)`$ and $`(E/3,E)`$ for $`E=e^L`$, $`L\ge\log3`$. Their immediate values of checking are identical. A future customer will bet one dollar on the more likely of causes 1 and 2 for a **fresh case with the old distribution**. Being right about which choice is better gains

```math
 g=\frac{2E}{3+4E}.
```

A hypothetical challenge with $`y=(.6,.03)/E`$ yields total odds .61 or .23. The purchase decision selects the better bet. It works even with six cents of error tolerance on each check.

Under the trial rule above, for any adaptive design with at most $`n`$ trials the expected loss relative to knowing the old record is at least

```math
 \frac{g^2}{2}\max(0,1-9n/E).
```

**Proof.** Couple the two histories on their common probability mass for each nonzero cause. This mass totals $`2E/(3+4E)=g`$. As long as the transcripts agree use identical coins and outcomes. For cause $`i`$ in this common part, both records give it odds at least $`E/3`$. Thus any difference in the exact purchase decisions requires $`y_i<9/E`$. Each trial has conditional probability at most $`9/E`$ of that set. With the remaining common mass the customer receives identical transcripts and must err on at least one history, costing $`g`$. Average the two histories. The test using .61 and .23 attains a one-call answer under the hypothetical rule instead.

For $`E=10{,}000`$ and 100 trials the lower bound is over 11 cents per dollar, tending to 12.5 cents as $`E`$ increases at fixed budget. The difficulty survives even if the auditor learns the particular hidden cause. Knowing one realized outcome is different from knowing what the former judge had reason to expect. The example concerns a later task with the same distribution. On the original case, learning its true cause could settle the customer's question directly.

### Relation to the wider conjecture

Changing the training cases in [the reviewer experiment](crossing.md) placed weight on otherwise infrequent changes of answer. Here even a perfect agent may almost never exhibit an informative decision under the allowed source. This gives a reason to measure the distribution of challenges separately from how much evidence the state stores. The direction of the effect is not peculiar to review. A direct bet on zero versus the rest also becomes constant on both histories except when new likelihoods strongly favor zero. Access to graded posterior scores, alternative rewards or genuine new cases can change the cost.

The bounds use standard channel identities, coupling and elementary information inequalities. The proposed distinction is the resource comparison for this precise old decision and reset experiment. It is a prediction for other settings, not evidence that naturally occurring learning systems encounter this worst case.
