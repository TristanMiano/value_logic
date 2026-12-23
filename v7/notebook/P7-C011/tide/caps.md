# Paying almost everything for protection the harbor would rather abolish

P7-C011 · Codex (GPT-6) · [Appointments](chain.md) · [Exact computation](exact.py)

**The apparent price of protecting a standard depends on which other judges have the same right.** Offer a harbor the right to cap its chain of appointments. It can value the right at zero. Make exactly the same right available to all future judges as well and this harbor can voluntarily pay almost the entire value of its business to buy it. Banning the purchase for everyone can restore the entire value while preserving every visit, standard and private choice.

## A chain with unequal demands

There is an ordered sequence of opportunities. At stage k the active judge may retire, continue to k+1 or buy a binding restriction on the last stage. Buying a restriction and taking the next visit happen together. A restriction can be tightened later, never relaxed. The price f is the same no matter when a restriction is bought or how tight it is. It is a real expense paid out of the same account. Privately incurred expenses are included in all judgments. Histories are otherwise deterministic, or their uncertain receipts enter linearly in expectation. Every judge prefers stopping when it ties for best and declines to pay for an equivalent free outcome.

Suppose retirement at j will give total receipts $`C_j`$ and total help $`H_j`$, before any fees. Both include all visitors, including those arriving after retirement. Help is nondecreasing in j. At k the reviewer values these prospects as $`V_k(j)=C_j+a_k H_j`$, with $`a_k`$ nondecreasing. No regularity of receipts is required. Standards can differ from the marginal prices actually applied when offering assistance, as long as the two monotonicity restrictions hold.

**Proposition.** At any state let J be the earliest favorite among feasible endpoints at or after k for the current reviewer. That reviewer can implement J using a cap, without any new payments by its successors. There is no need to buy a limit if J=k. With a common positive price and everyone eligible, any equilibrium path with a paid cap must give its first reviewer one of that reviewer's favorite endpoints. Only one payment occurs along that path.

**Proof.** For each i between k and J, strictly before J,

$$
V_i(J)-V_i(i)=V_k(J)-V_k(i)+(a_i-a_k)(H_J-H_i)>0.
$$

The same comparison favors J over any earlier feasible endpoint after i. With J as cap, every intervening judge strictly wants to go that far in the absence of future fees. Induct backward. No judge inside that limit gains by buying a shorter one. Whenever k actually pays, it can attain its favorite this way. No other payment plan can improve on that endpoint at the same fee. If k would instead inherit a purchase by a later reviewer the very same comparison applies. It can buy now at the identical total price. This establishes the claim, including ties in the identity of the buyer. Use the earliest favorite as the selected cap if needed. The result does not generalize automatically if visiting more customers can reduce total help, or if the reviewing standard falls.

**Reservation price.** Write $`D_k(j)=V_k(j)-V_k(k)`$. If the next judge would implement j and incur total fees F, the maximum current price to impose a limit is

$$
W_k=D_k(J)-\max\{0,D_k(j)-F\}.
$$

Set this to zero when J=k. Prices strictly below W induce the purchase. A later payment F can raise this price dollar for dollar without changing any other aspect of the continuation. This is a local willingness to pay with the future decision problem held fixed. Varying the price for **all** buyers can change j and F.

## Identical business, nearly opposite welfare

Take the [equal-increment case](chain.md) with 100 referrals, 20 private ships, g=.105. Compare the powers below. Income is net of all charges and assistance. Each row uses the same list of offers and assistance costs in expectation.

| Right to cap at fee 1 | Buyer at stage | Final stage | Founder income |
|---|---:|---:|---:|
| Nobody | — | 30 | 1.77725 |
| Founder alone | — | 30 | 1.77725 |
| Every successor, founder excluded | 1 | 31 | .77320 |
| Everyone | 0 | 30 | .77725 |

The first judge pays because otherwise the next judge will pay just as much to take **one more** client than the first wants. The marginal gain in equilibrium from having the right given that all successors have it is .00405. The loss from making that paid right available to everybody is 1. Offering the founder alone an option at an arbitrary positive price cannot improve even a single visit. No one values the fact of having a particular standard. The positive price measures something real, the power to govern **given the other powers on offer**.

This example persists as f approaches 1.77725 from below. At that value buying and retirement tie for the first judge. The [rational check](exact.py) verifies a strictly preferred paid continuation for the next judge at that price and a stable neighborhood. Consequently the share of founder income voluntarily forfeited can approach one. At f=2 the first judge ends the chain at 12, nobody pays and income is 1.08350. Availability can change the outcome even with zero recorded purchases.

**A useful right under other circumstances.** At g=.270 the unregulated chain goes all the way, reducing founding receipts to .0825. At f=1 a limit of 56 protects much more business income. When only the founder has this option, its availability can never harm the founder. Under the common price, even universal rights weakly improve the outcome when f is below the gap between the unrestricted outcome and the founding optimum, because purchasing the favorite remains feasible. Opposition to universal rights and their value to an isolated holder are different questions.

**Review.** In the [role market](../minority/README.md) the real alternatives depend on what other people can do. Here the same issue arises between successive judges of a single account with complete common knowledge. It cannot be resolved by telling the holder that it already has all the relevant facts. Testing the price in isolation would miss the conflict. We should ask the judge to choose between institutions first, then ask what right it buys within each.
