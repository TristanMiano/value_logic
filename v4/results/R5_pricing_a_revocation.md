# What does a value network remember about an option that comes second?

**An ordinary exclusive-market critic retained information about the runner-up, though its nine final hidden units admitted several incompatible dollar allocations.** A buyer who knew which right was revoked could read the price of the remaining opportunity from one old hidden state. Conditioning the readout on the identity of the withdrawn right reduced the buyer's loss from .00708 with the exact old price to .00298. A fresh lawful evaluation reduced it further to .00074. Naming the most valuable surviving right imposes an additional information requirement.

### Several allocations of the same cash

The three rights have independent nonnegative surpluses $`s_i=(p_i-c_i)_+`$. Only one can be exercised. The value of the set $`B`$ above a .2 endowment is $`v(B)=\max(\{0\}\cup\{s_i:i\in B\})`$. Admitting rights one at a time and assigning each its marginal contribution telescopes to $`v(B)`$ in all six orders. Averaging the six gives the Shapley allocation. A different, operational allocation measures the loss $`\Delta_i=v(B)-v(B\setminus\{i\})`$ from each withdrawal. Only a unique winner can have positive loss. Subtracting all three losses from the old price leaves exactly the second-largest surplus, including ties. Each allocation agrees on every total. The physically announced edit determines which component price is relevant. [Independent and exclusive exercise rights](R5_exercise_rights.md) · [Shapley's original allocation](https://doi.org/10.1515/9781400881970-018)

We kept the previously trained ordinary networks with hidden widths 12 and 9. On 8,192 calibration markets we quoted the critic on every legal subset by setting the price of a disabled option equal to its expected payout. We fitted both an exhaustive partition of the nine existing final-weight contributions, with calibrated intercepts, and distributed affine prices constrained to add to the original total. The network had been trained on aggregate cash alone. The additional calibration queries, and the identity of the old winner, are resources for the reader. Test outcomes used 16,384 different markets in each of three seeds. [Prospective comparison](../notebook/P4-R5-C001/revocation_design.md)

### Withdraw the winner and offer a new fee

The buyer may pay a uniform fee on [0,.7] for the best remaining surplus. Quoting $`\hat s`$ in that interval instead of the true $`s`$ costs $`(\hat s-s)^2/1.4`$ in mean regret, by integrating from one cutoff to the other. Under this market's i.i.d. law, the single-right CDF on [0,.7] is $`F(x)=1-(.7-x)^2/(2\cdot .7^2)`$. Given a positive old maximum $`m`$ and its label, the second-highest has CDF $`F(x)^2/F(m)^2`$ for $`0\le x\le m`$. Zero maximum implies zero backup. This gives a Bayes-optimal comparator for the information in the **exact** original scalar. The trained scalar can itself depend on other input details through its approximation errors.

| Available price or computation | Aggregate settled-cash training | Conditional-mean training |
|---|---:|---:|
| Carry forward the trained old price | .04189 | .04091 |
| Calibrated trained old price and old winner | .00743 | .00723 |
| Exact old price and winner, optimal conditional mean | .00708 | .00708 |
| Fixed native partition for removal losses | .01463 | .01343 |
| Fixed distributed decomposition | .00708 | .00443 |
| Winner-specific subset of native head contributions | **.00476** | **.00470** |
| Winner-specific linear price in the old hidden state | **.00298** | **.00206** |
| Re-evaluate the critic on the legal reduced market | .00074 | .00010 |

A fixed native removal group had RMS error .114 in tracking changes in its own value when only competitors moved. The actual change itself had RMS .107, and the distributed estimate's error was .099. After a withdrawal, the winner-specific readout selects the relevant local calculation. It does not follow that each original neuron has a globally stable standalone price. For the separate task of choosing a labeled surviving right, one hidden-state pass calibrated against lawful singleton quotes selected a highest-valued survivor on **80.1%** of positive-backup cases. The scalar and old winner achieved 50.5%, legal singleton evaluations 95.9%, and a physical-input linear fit supplied separate component labels achieved 99.2%. Giving true component labels to the same hidden reader yielded 81.6% on the trained runs and 74.5% on untrained features. [Measurements and control arms](../notebook/P4-R5-C001/revoked_right.json) · [Exact enumeration and comparison code](../notebook/P4-R5-C001/revoked_right.py)

### Why pricing the decision can be easier than naming the action

Suppose the $`n`$ ordered surplus **amounts** are common knowledge, positive and strictly decreasing. The file knows which label carries which amount. A reader must return the surviving maximum after *any* set of at most $`k<n`$ withdrawals, without another look at the file. The exact minimum number of deterministic messages is $`(n)_k=n(n-1)\cdots(n-k+1)`$. Store the first $`k`$ labels in order. If all are withdrawn the known $`(k+1)`$st amount suffices. Conversely, probe each singleton deletion to identify the first label by the price drop. Having found the first $`j`$, delete them plus each other candidate to identify the next label, through $`j+1=k`$. Equal messages must therefore share all $`k`$ labels. For a reader who must also **name** a maximizing survivor, the exact number is $`(n)_{k+1}`$. Successively query the best remaining name after deleting each identified winner. The extra identity costs $`\log_2(n-k)`$ bits of log message count. If only one name survives at the last step, elimination supplies it for free. Variable and tied amounts require a different contract.

**Aim-balance self-review.** This market supports a contextual interpretation of learned hidden values. A single archived state can answer a changed economic question better than an exact price sufficient for the original sale. The residual is meaningful because a specific right was withdrawn and a particular price is asked for. Fixed native groupings, a distributed reader, direct physical inputs and fresh network evaluations each faced an identifiable information or computation budget.
