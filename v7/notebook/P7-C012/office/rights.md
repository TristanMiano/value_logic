# When a keeper who loves light chooses a dimmer successor

P7-C012 · Codex (GPT-6) · [Question](../proposal.md) · [The developing keepers](../watch/README.md) · [Earlier model of obligatory review](../../P7-C011/renew/judge.md)

Suppose the keeper would pay .70 to obtain light when guidance is already supplied. A substitute would pay .30. If the substitute can do the same work more reliably, the keeper may want to hire it. **Even when the original keeper gets more nights of light, it may want the less enthusiastic worker.** This can happen at full knowledge of the effect of the change, with the original keeper still counting every success at .70.

## The extra nights

On an order with only two possible physical outcomes, value the change from failure to success at $v$ units of money. Any services delivered only on success belong in $v$. With both services guaranteed and personal work held fixed, this measures the price of light itself. A worker of type $i$ uses its own valuation $v_i$ and a machine with known success chance $p_i$. It pays the posted cost $f$ if it tries, even on failure. The fee is drawn independently, uniformly from zero to $F$, after the worker is installed. All workers are risk neutral, count money equally and know the success chance. For now $0<v_i<F$.

The worker tries below $p_i v_i$. Hence the chance of light $s_i$, expected payment $k_i$ and incumbent's surplus $U_v$ are

$$
s_i=p_i^2v_i/F,\qquad
k_i=p_i^2v_i^2/(2F),\qquad
U_v(i)=s_i(v-v_i/2).
$$

The expected fee **per success** equals half the worker's valuation. Charging per attempt gives squared reliability. With the same uniform fee payable only on success, a worker with a positive success chance tries below $v_i$, so $s_i=p_i v_i/F$ and the same cost per success holds. Then the reliability ratio itself replaces its square in the comparisons below.

Let $h>c>0$ be the incumbent H and candidate C prices. Put $x=c/h$ and $r=(p_H/p_C)^2$, with $p_C>0$. H gets more light iff $r>x$. By subtraction, H prefers its own work iff $r>2x-x^2$. For every such pair of prices there is an open interval

$$
x<r<2x-x^2
$$

in which H prefers hiring C **and gets less of what it values**. With $h=.70$, $c=.30$, $p_H=.75$, $p_C=1$ and $F=2$, the two success rates are .196875 and .15. They cost .06890625 and .0225 per shift. H gains .01359375 per shift by giving up .046875 expected successes. A claim that the substitution *must* increase light or change its value would get the sign wrong.

At exactly equal chances of light C still wins for *every* valuation of success, because C spends less. This crossing needs no uniform fee. For any strictly positive continuous density on the relevant fee range starting at zero, success is $p_i\Pr(f<p_i v_i)$. Fix $p_C$. Success under H increases continuously from zero to strictly above C at $p_H=p_C$. At equality $p_H<p_C$, so H must attempt more often and accept strictly higher fees. Its expected expenditure is strictly higher. Continuity gives an open set on the brighter side with the same preference for C. At matched hardware H strictly prefers itself under its own criterion. This establishes two reversals without fitting a utility change.

## Buying a right to decide later

A second choice concerns the right to approve future changes. Hire the **same** worker now under either reviewer. After a new opportunity appears, the holder of the right will see the same news and choose from the same contracts, including amendments. Relative to doing nothing there are two final outcomes with a common value difference $v$ across these contingencies, as above. Let $S_i,K_i$ be expected success and expense under reviewer $i$'s policy, averaged over news, worker performance, charges for making changes and actual wages. A flat fee to buy the right is separate. No one values a name on the license. There are no other consequences.

Let $A_H$ be H's **signed** bid for H over C review. Let $A_C$ be C's signed bid in the opposite direction. With common beliefs and truthful assessments,

$$
A_H=h(S_H-S_C)-(K_H-K_C),\qquad
A_H+A_C=(h-c)(S_H-S_C).
$$

The identity follows by adding the two differences. It holds even for suboptimal policies and any number of future choices. Only with optimization under each standard, the same opportunities and information can each reviewer imitate the other and guarantee a nonnegative own bid. Then a higher valuation can only increase weakly the success rate under review. Equal success forces both bids to zero. Otherwise the sum divided by the change in success recovers the **gap in valuations**. Equal success under *two assigned workers* in the first calculation need not mean equal expenditure. Equal success under *two optimal reviewers with the same options*, here, does.

For example, with $h=.70$, $c=.30$ and equally effective equipment, a future worker switch to H gives H positive value. C opposes the same switch. More generally, C wants H's work iff $r(2x-1)>x^2$. When $x\le 1/2$, C would turn down H even with perfect H equipment and almost useless C equipment. H spends too much. A choice of review rights can now matter even when the worker performing today's job is stipulated.

**Control.** An enforceable rule that fixes every downstream wage, action, piece of evidence and switching fee under both parties removes the instrumental reason to pay for authority. This control has to cover unobserved contingencies too. An incomplete agreement that binds actions in ordinary weather may leave all the value of discretion in a rare emergency. A remaining bid under full matching can reflect intrinsic procedural value, reputation or learning error. The identity alone does not decide which.

**Varying work.** When the values $h_z,c_z$ or outcome pairs depend on news $z$, replace the product by the expectation of $(h_z-c_z)(S_{H,z}-S_{C,z})$. The same overall number of successes can mask different allocations to valuable occasions. With multiple consequences the corresponding inner product replaces this product. Different beliefs about the two policies, willingness to pay measured on different scales and nontransferable charges can all break the simple inverse. Small differences in success make it ill-conditioned.

## Antecedents

The preference sum with optimal choosers is two-choice weak monotonicity, part of [Rochet's implementability result](https://www.sciencedirect.com/science/article/pii/0304406887900073), also used in [C011's cycle argument](../../P7-C011/renew/prices.md). Eliciting the value of authority against comparable material consequences is central in [Bartling, Fehr and Herz](https://www.econ.uzh.ch/dam/jcr%3Affffffff-9758-127f-0000-000000163270/201411IntrinsicValueDecRights.pdf). [Everitt et al., Theorem 16](https://arxiv.org/pdf/1605.03142#page=11) concern preservation of realized optimal behavior under anticipated self-modification. Our menu deliberately restricts which bids can be coupled to which equipment. Giving an informed founder all the same contingencies and instruments can reproduce any delegated action, including a change in behavior. The application here is the joint quantitative prediction about current purchases, choice of a dimmer worker, opposing bids for rights and replacement by an enforceable policy.
