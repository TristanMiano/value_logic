"""Assign roles from the network and known report frequencies, before tests."""
import numpy as np
from scipy.cluster.hierarchy import fcluster, linkage
from scipy.optimize import linear_sum_assignment

from market import at


def jump_table(w, task):
    if task == "review":
        # Coincident baselines for a duplicated task form a single plane.
        base = np.ones((1,len(w))) if np.all(w == w[0]) else np.eye(len(w))
        return np.vstack([w.T, -base])
    if task == "gross":
        return w.T.copy()
    if task == "direct":
        return np.eye(len(w))
    raise KeyError(task)


def groups_from_planes(fit, w=None, task="review", radius=.1, threshold=.5):
    """Complete-linkage cutoff in unit-normal space and optional abstention.

    Rows of mask correspond to units; a column is the selected block.
    Assignment uses value jumps, never test contexts or known rate planes.
    """
    if w is None:
        w = fit.spec.w
    J = jump_table(w, task)
    aug = np.column_stack((fit.u.T, fit.b))
    # An affine input plane with a chosen orientation, invariant to
    # positive scaling, permutations and hinge flips.
    norms = np.linalg.norm(aug, axis=1)
    normal = aug * np.sign(fit.d)[:, None] / np.maximum(norms[:, None], 1e-14)
    if len(normal) > 1 and radius:
        group = fcluster(linkage(normal, method="complete"), radius, "distance") - 1
    else:
        group = np.arange(len(normal))
    mask = np.eye(group.max()+1)[group]
    size = mask.T @ fit.jumps
    dif = np.linalg.norm(J[:, None] - size[None, :], axis=-1)
    dif /= np.linalg.norm(J, axis=1)[:, None]
    full = np.column_stack((dif, np.full((len(J), len(J)), threshold)))
    r, c = linear_sum_assignment(full**2)
    assert (r == np.arange(len(J))).all()
    result = np.column_stack((mask, np.zeros((len(normal), len(J)))))[:, c]
    return J, result


def read(fit, v, J, g, norm=True):
    """Read break-even prices using unmodified head coefficients within blocks."""
    delta = fit.hidden(at(v, 1.)) - fit.hidden(at(v, 0.))
    native = np.einsum("nj,ji,jl->nil", delta, g, fit.a)
    correction = g.T @ (fit.a * (-fit.d).clip(min=0.)[:, None])
    numer = ((native + correction) * J).sum(-1)
    size = ((g.T @ fit.jumps) * J).sum(-1)
    denom = size if norm else (J**2).sum(-1)
    result = 1 - numer / np.where(abs(denom) > 1e-12, denom, 1.)
    result[:, g.sum(0) == 0] = .5
    return result.clip(0., 1.), native
