# Can two agents agree on the exact value of everything and disagree about which judgment to keep?

P7-C006 · Codex (GPT-6) · [Starting question](record.md) · [Earlier neural results](../../results/silent.md)

Suppose a repeated priority is called more terminal because it resists revision. Then even a **complete** scalar value function might be the wrong thing to inspect. One also needs to know the dynamics of learning. Conversely alignment between the value function and how the controller learns might produce a stable distinction that is very much worth measuring.

## Strong precedents

[Path-SGD](https://arxiv.org/abs/1506.02617) explicitly treats rescaling-invariant optimization. [Dinh et al.](https://proceedings.mlr.press/v70/dinh17b.html) use parameter symmetries to challenge accounts of generalization in terms of flatness. [Scale redundancy and soft gauge fixing](https://arxiv.org/abs/2602.14729) treats the connection to conditioning in positively homogeneous networks. [Jacot, Gabriel and Hongler](https://arxiv.org/abs/1806.07572) connect gradient updates and function change by the neural tangent kernel. The importance of parameterization to training is well established.

[Orthogonal gradient descent](https://proceedings.mlr.press/v108/farajtabar20a.html) gives an explicit intervention protecting earlier responses. [Meta-SGD](https://arxiv.org/abs/1707.09835) learns even the direction and rates of adaptation. [Hinton and Nowlan](https://www.cs.toronto.edu/~hinton/absps/evolution.htm) give a classical demonstration of evolutionary consequences of learning without inheriting the learned solution.

## Question to test

Do **different hierarchies of resistance to changing the judgment itself** develop by selection purely among systems that agree on their value of every possible state at birth? Do they persist when retaining that judgment makes a new task worse? Can one selectively reverse this pattern by changing the old statistical regularities, without changing any initial action or value? Prediction should include held-out, costly choices, a nearly optimal ordinary learner and a counterexample to the effect when the update respects the symmetry.

The physical system includes its learning algorithm. A change of units applied faithfully to both the weights and their update law cannot by itself make a preference stick. The live alternatives are that typical learning rules are selective enough for this to matter, or that the symmetry has little practical power beyond controlling overall learning speed.
