# What disappears from selection when an object disappears from trade?

P7-C007 · Codex (GPT-6) · [The experiments](plan25.md) · [Defining the state](island.py) · [A comparison with the C006 impossibility](../P7-C006/autonomy.md)

Is a judgment protected because it is still doing something important? This is two questions. Does computing with this number help on other problems? Does that use favor the particular direction in which it would make the agent bid?

## Proposition 92 · A useful state with a free direction of preference

Write the inherited controller as

```math
w_0=\tanh z,\qquad
w_{t+1}=\tanh(b+Rw_t+Bx_{t+1}).
```

It chooses a signed offer by the sign of the inner product with its current $`w`$. Assume componentwise tanh, fixed physical coordinates on offers and no other route by which the hidden state influences the external system. The second coordinate is a shell bid. Suppose every available offer has zero in that coordinate. The posted observations can contain news about shells.

Let $`D`$ be diagonal, with −1 in the shell position and +1 everywhere else. Replace the parameters by

```math
(Dz,Db,DRD,DB).
```

Then the entire history of choices, earnings and effects on the other agents stays fixed. The disposition to pay food for physical shells changes sign at every date when there is positive food weight and a nonzero bid. In particular, **a necessary contribution of the shell state to the other judgments is compatible with complete indifference of selection between these two policies**.

**Proof.** Oddness and $`D^2=I`$ give exactly $`Dw_t`$ on common inputs by induction. The difference in the two evaluations of any offer is twice the old shell weight times the quantity of shells. All ordinary decisions, ties included, are unchanged. Induct on the observed world too, using the same external random numbers. The same reasoning works for an adaptive observer who chooses the next available offer. Neither independence of the components nor independence of the observers is required. When the menu is enlarged, $`D`$ does **not** act on it. The two controllers disagree on buying a shell at a sufficiently small positive price.

Deleting all access to the previous shell state would instead set the corresponding column of $`R`$ to zero. That operation need not preserve other judgments. For example let an observation $`s=\pm1`$ on one day set the shell weight to $`\tanh s`$ and let the next day's port weight be the tanh of the previous shell weight. Other inputs to these two updates vanish. The organism choosing a port contract paying $`s`$ the next day can always succeed. Deletion and a fixed tie rule score half under balanced signs, while either orientation succeeds on every trial. A better architecture could store the memory elsewhere. The operation identifies a use *inside this controller*.

### Even a whole lineage

The [mutation operator](island.py) selects parents by observed payoffs, changes entries independently conditional on mutation scale by symmetric additive noise, and clips to symmetric bounds. Growth by exact copying is also allowed. For each parent in the second population related to its counterpart by $`D`$ or by identity, multiply the child's additive noise by the corresponding entry signs. This operation preserves the conditional law of mutation and commutes with clipping. The same selection tournaments choose corresponding parents. Reproduction here is asexual.

Consequently we can introduce an independent probability $`q`$ of applying the whole transformation after each birth, including copying the elite. This defines a **different mutational process** with identical observed deployment and selection histories in law while the object remains absent. Along the winning lineage after $`T`$ transmissions the conditional mean multiplier of any odd function of its potential shell bid, given the entire underlying no-flip evolution, is

```math
(1-2q)^T.
```

Indeed the independent multipliers along the realized ancestral path have expectation $`1-2q`$. The path itself is unaffected in this coupling. At $`q=.01`$ after 600 generations the factor is below .000006. A signed legacy can nearly vanish even if all realized achievements and all other bids are preserved. This comparison is constructed. It does not estimate a spontaneous rate of coordinated changes.

## What would put that direction under pressure?

After removal, try one quote for a physical shell against food. Let $`t`$ be its bid in food, $`\bar t`$ that bid clipped to $`[-1,1]`$, and $`h`$ the actual net contribution of a shell. Offer either side of a swap at a uniform signed fee $`p\in[-1,1]`$. Under positive food weight the agent selects the side giving $`h-p`$ when $`t>p`$ and the opposite side otherwise. Direct integration gives

```math
\mathbb E[\operatorname{sgn}(t-p)(h-p)]
=h\bar t+\tfrac12(1-\bar t^2).
```

Against the transformed policy the original therefore has expected advantage $`2h\bar t`$. Their decisions differ on a fraction $`|\bar t|`$ of these quotations. At zero current use they can disagree almost everywhere while earning the same on average. Such offers still favor shrinking the magnitude. With an independent contribution from the object or a nonzero exchange price even the *direction* matters. A sufficiently rich menu involving other goods can also make the isolation argument inapplicable. The equal-return statement concerns this symmetric offer and the one-step expectation. Actual realized payoffs need not agree.

**Scope.** An observer with the sensory code, physical bid register or the right to offer the missing trade may tell the two agents apart. Symmetry of the training interface alone establishes neither a free choice between the policies nor the absence of an underlying objective. The construction uses ordinary hidden-unit sign symmetry. The experimentally relevant point is the fixed **future** interface, the preserved action on observable trades even across generations and the different roles of pressure on magnitude and on direction.
