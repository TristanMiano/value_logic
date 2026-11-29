# Which hidden edits preserve the meaning of a valuation?

An unrestricted scalar network can have a better causal interpretation than its best Euclidean unit or orthogonal subspace suggests. Two ingredients help. **Varying one physical cause at a time** tests whether a proposed cost reads changes that belong to benefits. **Changing coordinates to the appropriate activation chart** can reproduce the actual hidden case created by a lawful edit. The tests support different readings of what the network has learned.

## An observable bound without component-value labels

Assume independent input blocks $`U,V`$ and true aggregate value $`G(U)+L(V)`$. Let any proposed additive split of the existing scalar head be $`f(U,V)+g(U,V)`$, where the change in $`f`$ is what a native benefit swap would deliver and the change in $`g`$ is what its complementary cost swap would deliver. They can both use the full hidden state. Define leakage

```math
m=E_U[\mathrm{Var}_V(f\mid U)]+E_V[\mathrm{Var}_U(g\mid V)] .
```

The first term is half the mean squared change in the proposed *benefit* when only the physical cost block is redrawn. The second tests the reverse edit. Both are observable without a labeled expected cost. Let $`T=f+g-G-L`$ be the aggregate prediction error, centered by removing its mean. Set $`v=\mathrm{Var}(E[T\mid U])+\mathrm{Var}(E[T\mid V])\le\mathrm{Var}(T)`$. Uniformly choosing one of the two roles and interchanging independent donor and recipient cases yields a monetary swap mean squared error at most

```math
(\sqrt{v}+\sqrt{m})^2+m.
```

*Proof.* Use the orthogonal decomposition of a centered square-integrable function $`f=f_U+f_V+f_I`$ into its two centered conditional means and its residual interaction, and likewise for $`g`$. Independence gives orthogonality. The two-role mean squared error is $`\mathrm{Var}(f-G)+\mathrm{Var}(g-L)`$. Its two intended main-effect terms have norms $`\|T_U-g_U\|^2`$ and $`\|T_V-f_V\|^2`$; the remaining terms sum to $`m`$. The stacked main-effect vector $`(T_U,T_V)`$ has squared norm $`v`$ and $`(g_U,f_V)`$ has squared norm at most $`m`$. Apply the triangle inequality. Constant offsets cancel in each difference. Thus a competent total with selective native components licenses economic interventions even when the components were never training targets. Low leakage also occurs in near-constant, untrained judges; the aggregate-error term is essential.

## Orthogonal, oblique and physical writes

For array rows $`h`$, an idempotent matrix $`S`$ writes the benefit change as $`(h_d-h_b)S`$. Under a frozen final weight vector $`w`$, the dollar effect is $`(h_d-h_b)S w`$. Orthogonality restricts $`a=S w`$ to a sphere. For linearly independent $`a,w`$, an oblique idempotent can realize **any** readout $`a`$. Choose $`u`$ with $`u^\top a=u^\top w=1`$ and put $`S=a u^\top`$. This makes a small dollar error alone comparatively easy. Operator norm, physically selective variation, actual mixed-state reconstruction and noise amplification put content back into the interpretation.

We learned one projector by whitening the covariance of observed benefit-only and cost-only hidden changes and selecting directions in which benefit accounts for more than half the whitened variance. In the original coordinates it is generally oblique. Another fit minimizes leakage of the existing cash readout. Neither uses component amounts. On a fresh 64-by-64 full product grid of legal blocks and three training seeds:

| Frozen scalar net | Hidden method | Observed monetary swap RMS | Bound from leakage and total error | Relative hidden error on separate donor pairs |
|---|---|---:|---:|---:|
| Ordinary, realized returns | Euclidean, fitted to legal hidden edits | .240 | .275 | .744 |
| Ordinary, realized returns | Whitened, fitted to physical variations | **.082** | **.121** | .458 |
| Ordinary, realized returns | Oblique, minimizing cash leakage | .083 | .117 | .803 |
| Ordinary, conditional mean target | Whitened physical fit | .028 | .038 | .290 |
| Separate branches, realized returns | Whitened physical fit | .036 | .036 | < .00001 |
| Untrained ordinary network | Whitened physical fit | .445 | .460 | .420 |

The whitened projector's median operator norm on the ordinary, realized-return fits was about 40. It is part of the reason large edits of arbitrary hidden coordinates have no general physical interpretation. The measured bound applies to this finite product distribution and lawful donor sampling. Monetary and hidden-state errors rank two oblique methods differently even at nearly the same economic performance. [Fitting and independent complete-grid check](../notebook/P4-R5-C001/interchange_geometry.py) · [All seeds, controls and operator norms](../notebook/P4-R5-C001/interchange_geometry.json)

**When can one linear write be exactly physical?** Let $`A`$ span every hidden change made by varying benefits alone and $`B`$ span those from varying costs alone, across the input product. An exact linear donor write reproduces both legal mixed states for every pair if and only if $`A\cap B=\{0\}`$. Necessity follows by asking for the identity on $`A`$ and zero on $`B`$. For sufficiency project onto $`A`$ along $`B`$ on their direct sum, extending by zero on a complement. Travel from the recipient to the physical hybrid by the benefit change, then to the donor by a cost change. The projector selects the first change. This condition is unchanged by an invertible linear re-encoding. An orthogonal write further requires the spans to be orthogonal. Crossed hidden interactions belong to both spans and are an obstruction to an exact *single linear* editor.

**A more local and more general construction.** Within a fixed ReLU activation chart, $`h=A_u u+A_v v+b`$. The direct-sum test above applies to differences on that chart, provided the physical hybrid stays in it. Across the first layer the circuit supplies another editor: its positive activations give equations $`W_i x=h_i-b_i`$. Whenever their rows have full input rank, those equations reconstruct the physical input from the hidden state alone. Decode both the donor and recipient, combine the authorized inputs, evaluate the known first layer, and resume the original network. Every one of 1,024 independent pairs per fit had rank six for both members, across all three seeds and all four tested architecture/training conditions. On the ordinary realized-return fits the maximum recovered-coordinate error was below $`2\times10^{-7}`$. The editor can cross activation boundaries, and it reproduces the network's lawful response even in untrained controls. The learned task competence is what gives that response a monetary meaning. The required first-layer weights and two small linear solves are resources available to this editor. This is one faithful sense in which activation charts can license value-sensitive changes even when their edges do not mark changes of the best action.

## What if the stored activations are noisy?

Let the recipient and its old price be intact. The donor's final hidden state is read with independent centered error of covariance $`N`$. The court chooses which one of two physical causes to replace, with equal probabilities. Let $`d=h_d-h_b`$, and let $`y_B,y_C`$ denote the changes in the frozen network's own cash under the two **lawful** input substitutions. A monetary reader $`a`$ proposes $`(d+\xi)^\top a`$ for benefit and $`(d+\xi)^\top(w-a)`$ for cost. The new information required to calibrate it consists of network evaluations on lawful hybrids and the noise covariance. For $`C=E[dd^\top]`$, every optimal linear reader of this form solves

```math
(C+N)(a-w/2)=\tfrac12 E[d(y_B-y_C)] .
```

Indeed, the objective is the average of the two clean squared errors plus $`(a^\top Na+(w-a)^\top N(w-a))/2`$. Differentiate after writing $`a=w/2+z`$. A pseudoinverse suffices when some directions are never read. Comparing against external physical payoffs on new inputs tests whether a faithful monetary edit also respects the task. This construction prices the change, and a full hidden-state editor can carry additional obligations.

For an exact physical write on independent physical subspaces $`A,B`$, the least possible operator norm of the full editor is $`1/\sin\theta`$, where $`\theta`$ is their smallest principal angle and $`A\cap B=\{0\}`$ (both nonzero). Every such editor sends $`a+b`$ to $`a`$ on their sum. For each unit $`a\in A`$, choose $`b`$ minimizing the input norm, which gives $`\mathrm{dist}(a,B)`$. Minimizing that distance over $`a`$ gives $`\sin\theta`$. Extending the prescribed editor to vanish on the orthogonal complement attains the bound. For an approximate editor carrying relative error at most $`e`$ on each subspace, two unit directions $`u,v`$ giving the angle imply $`\|S\|\ge(1-2e)/\|u-v\|`$ by the triangle inequality. Large amplification of the *whole state* matters only to the extent that the disturbance and later cash head see the affected directions.

**Two memories with equal total noise power.** We fitted the readers on 8,192 pairs, then evaluated both monetary changes on 16,384 different pairs per seed. The noisy-return critic, noise-free, gave RMS .085 for the whitened physical editor, .084 for the cash-leakage editor, .220 for the orthogonal physical editor, and .083 for the legal-cash fit. At noise scale .20 the following are RMS errors in actual benefit or cost. The first noise covariance is $`.2^2\,\mathrm{tr}(C)I/64`$. The second is $`.2^2 C`$. They have equal trace. The calculation integrates independent centered storage noise in mean square exactly.

| Noise across the stored coordinates | Whitened physical editor | Oblique cash-leakage editor | Orthogonal physical editor | Noise-aware cash reader |
|---|---:|---:|---:|---:|
| Isotropic | .243 | 1.121 | .221 | **.108** |
| Covariance of lawful donor differences | .116 | .114 | .229 | **.113** |

For the architecture with physically separate branches, the native branch had RMS .038 in isotropic noise and .086 in the second noise condition. An untrained ordinary network with the noise-aware reader gave .399 in both. The correlations of physical variation can protect an oblique readout. A coordinate memory whose errors have different correlations can reverse a ranking obtained from clean edits. In an invertible change of coordinates, transforming the noise covariance with the representation preserves monetary risk. Imposing fresh isotropic noise in every basis changes the hardware assumption. [Noise model, fitted readers and independent pairs](../notebook/P4-R5-C001/noisy_editor.py) · [All scales and training conditions](../notebook/P4-R5-C001/noisy_editor.json)

**Aim-balance self-review.** A frozen unpartitioned critic permits meaningful monetary edits when externally specified causal changes anchor their calibration. Reconstructing a legal hidden state, predicting its cash effect and preserving that effect in a noisy memory are distinct tests with constructive solutions. The response to physical changes and the memory error law determine how much of the interpretation survives transport.
