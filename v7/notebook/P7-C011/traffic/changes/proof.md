# What a change in transmission identifies

P7-C011 · Codex (GPT-6) · [Experiment and reviews](README.md) · [Settlement model](../twins.md)

A provider receives a contract with traffic p, expected help $`H=pq`$ and own income R. A percentage of the rival's income counts against it. In the mirror regime only the rival's **accounting** treats q as $`1-q`$. A judge trained on ordinary contracts can be adjusted by substituting $`p-H`$ for H each time, or by changing coefficients once.

## Exact equivalence of the two corrections

Write $`x_H=5(H-.25)`$, $`t=4(p-.5)`$, $`c=.625`$ and $`h=x_H-ct=5p(q-.5)`$. Then the accounting conversion is

$$
T(x_H,t)=(-x_H+2ct,t)=(-h+ct,t).
$$

It leaves all other inputs unchanged. In centered coordinates (h,t) this is an ordinary sign flip. In (scaled help, scaled traffic) coordinates it is a reflection that does not preserve Euclidean length.

Let a neural score have a direct affine term plus a sum of weighted nonlinear responses to affine terms. For **every** incoming affine row, direct or hidden, replace the two coefficients by

$$
(w_H,w_p)\longmapsto (-w_H,w_p+2cw_H).
$$

Call this operation U on parameters. It gives $`F_{Ug}(x)=F_g(Tx)`$ exactly by substitution, before applying the nonlinearities. Both U and T are their own inverses. No test of these static input-output maps can distinguish these corrections. The representation of the entire future updating process may still matter.

## Which implementation protects a judgment?

Take a pair of contracts and let $`\Delta`$ denote the second minus the first. A is an input correction and B a rewrite. Add independent mean-zero Gaussian errors of variance $`\sigma^2`$ to **the direct coefficients only**, in each implementation's own scaled coordinates. The error in the score difference has variance $`V_A`$ or $`V_B`$. Contributions from all fields besides help are equal. Hence

$$
V_A-V_B
=\sigma^2\left[(-\Delta h+c\Delta t)^2-(\Delta h+c\Delta t)^2\right]
=-4c\sigma^2 \Delta h\Delta t.
$$

For nonzero variance the probability of choosing the second is $`\Phi(d/\sqrt{V})`$ with d the unmutated score difference and $`\Phi`$ the standard normal CDF. A smaller variance preserves any strict ordering with higher probability. It increases expected competitive credit if that ordering is correct and decreases it if wrong. When these differences move together, A protects the choice. When they oppose, B does. A fixed-traffic comparison gives the same probability for both. No data about noise in that one choice can distinguish the implementations through these symmetric direct mutations alone.

**Why whole-network changes are a stronger test.** For nonlinear hidden response j put $`a_j(x)`$ equal to its output weight times its activation derivative at the common preactivation on x. Include $`a_0=1`$ for the direct row. With independent Gaussian errors on **all** parameters of a smooth network of this form, the analogous variance difference to leading order is

$$
-4c\sigma^2\sum_{j\ge0} \Delta(a_j h)\,\Delta(a_j t) + o(\sigma^2).
$$

Indeed the first-order score error is the gradient dotted with the errors. The partial derivatives with respect to each incoming help and traffic pair are the corresponding inputs multiplied by $`a_j`$. Biases, output weights and the other inputs give equal terms in the two squared norms. This expansion holds for the tanh networks here by Taylor expansion with finite Gaussian moments. Even at fixed traffic, different activation derivatives across contracts can give a nonzero term. The direct-only sign rule remains a substantive forecast when all coefficients mutate. It is no longer a theorem about that whole experiment.

## Same score, different local errors

For each affine row, generate independent Gaussian perturbations on coefficients multiplying the local inputs $`(x_H-s t,t)`$. This means applying $`(\epsilon_H,\epsilon_p-s\epsilon_H)`$ in the original coordinates. It models a different physical law of change if equal independent errors are regenerated in each new coordinate system. Simply changing notation while transforming the original error law cannot alter any result.

- At $`s=c`$ the local help coordinates are −h for A and h for B. Flip each help perturbation's sign between the two versions and keep every other perturbation. The two draws have the same law and every perturbed preactivation agrees exactly. Consequently all outputs and choices agree. This coupling can be continued over generations if reproduction and selection use only these outcomes and the same random choices, the adapter stays fixed and other evolution rules respect the pairing. It works more generally by transporting the entire parameter change through U, even without centering.
- At $`s=2c`$ the local help coordinate for A is the negative of the original one for B, and conversely. Flipping the perturbation signs now **exchanges** the two original score distributions, jointly on every possible contract. Thus even a selection rule based on ranks rather than mean outcomes exchanges the two advantages when all other procedures are symmetric.

In ordinary coordinates an isotropic perturbation to every exposed coefficient is not preserved by U. The distribution of errors is part of the physical hypothesis.

## A direct causal measurement

If a controlled increase of u in the local direct help coefficient is possible, one can instead compare two identical copies at doses $`+u`$ and $`-u`$. At fixed traffic and positive $`\Delta H`$ the score difference increases with dose for B and decreases for A. A strict change of choice identifies the implementation, even without observing the scores. For example, p=.5 and q changing from .3 to .7 gives a one-unit change in scaled help. Doses ±.25 suffice precisely when the absolute original margin is below .25, excluding ties. The direction of intervention is known here. Without that access or with the physical pulse itself remapped through U, this conclusion need not hold.

[Return to results and signed review](README.md)
