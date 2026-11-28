"""Which of eight unmeasured lamps best serves a material after three calibrations?"""

import argparse
from itertools import combinations

import numpy as np
from scipy.linalg import null_space
from scipy.optimize import linprog

from lamp_contracts import convex_transfer
from lamp_transfer import normalize
from metamers import cube_radius
from spectral_data import cie_table, paired_lamps

EPS = .02
LABELS = ("uniform", "nearest", "diagonal spectrum", "signed affine", "convex",
          "ridge .005", "ridge .05", "ridge .5", "passive recovery", "downshift recovery")


def predictions(x, y, emission, query, eye, cap):
    n = len(x)
    distances = np.linalg.norm(x[None,:,:]-query[:,None,:],axis=2)
    nearest = y[np.argmin(distances,axis=1)]
    denom = (x**2).sum(axis=0)
    diagonal = np.divide((x*emission).sum(axis=0),denom,out=np.zeros_like(denom),where=denom>0)
    spectrum = query @ (eye*diagonal)
    basis = null_space(np.ones((1,n)))
    dx = query-x.mean(axis=0)
    w = 1/n + (basis @ np.linalg.lstsq(x.T @ basis,dx.T,rcond=1e-9)[0]).T
    convex = np.array([convex_transfer(x,q,cap) @ y for q in query])
    # Common scalar receipts, with an intercept. Treat each spectral coordinate
    # equally in the ridge baseline. Freeze regularization before seeing outputs.
    xc = x - x.mean(axis=0)
    gram = xc @ xc.T
    ridge = []
    for alpha in (.005,.05,.5):
        const = alpha * np.trace(gram)/(n-1)
        weights = np.linalg.solve(gram+const*np.eye(n), y-y.mean())
        ridge.append(y.mean()+dx@xc.T@weights)
    recovered = []
    for bound in (eye,cap):
        center = bound/2
        result = []
        for q in query:
            _, weights = cube_radius(x*bound,q*bound,EPS)
            result.append(q@center + weights @ (y-x@center))
        recovered.append(result)
    return np.array([np.zeros(len(query)),nearest,spectrum,w@y,convex,*ridge,*recovered])


def regret(scores, truth):
    # Fairly resolve actual policy ties, including identical nearest lamps.
    chosen = np.isclose(scores, scores.max(axis=1,keepdims=True), rtol=0, atol=1.e-10)
    shortfall = max(truth)-truth
    return chosen @ shortfall/chosen.sum(axis=1), (chosen & (shortfall <= EPS)).sum(axis=1)/chosen.sum(axis=1)


def exact_regrets(x, y, query, cap):
    # Directly optimize the SAME spectral response for both actions in each
    # contrast. A point estimate for each lamp separately is unnecessary.
    A = np.r_[x,-x]*cap
    b = np.r_[y+EPS,-y+EPS]
    feasible = linprog(np.zeros(len(cap)), A_ub=A, b_ub=b, bounds=(0,1))
    if feasible.status == 2:
        return None
    assert feasible.success
    worst = np.zeros(len(query))
    lo, hi = [], []
    for j, q in enumerate(query):
        for s in (1,-1):
            sol = linprog(s*q*cap,A_ub=A,b_ub=b,bounds=(0,1))
            assert sol.success
            (lo if s == 1 else hi).append(s*sol.fun)
        for k, other in enumerate(query):
            if j != k:
                sol = linprog((q-other)*cap,A_ub=A,b_ub=b,bounds=(0,1))
                assert sol.success
                worst[j] = max(worst[j],-sol.fun)
    separate = np.array([max([0.,*[hi[k]-l for k in range(len(hi)) if j != k]])
                         for j,l in enumerate(lo)])
    assert np.all(worst <= separate+2e-7)
    return worst, separate


def main(contracts):
    eye = cie_table("CIE_xyz_1931_2deg.csv", np.arange(380,781,4))[:,1]
    cap = np.maximum.accumulate(eye[::-1])[::-1]
    surface = []
    policies = {k:[] for k in ("passive","downshift")}
    for i,groups in enumerate(paired_lamps(),1):
        x,em = normalize(groups[0],eye)
        y = em@eye
        losses, near = [], []
        for selection in combinations(range(11),3):
            train = list(selection)
            test = [k for k in range(11) if k not in selection]
            q, actual = x[test], y[test]
            if not contracts:
                scores = predictions(x[train],y[train],em[train],q,eye,cap)
                loss, hit = regret(scores,actual)
                losses.append(loss)
                near.append(hit)
            else:
                for kind, bound in (("passive",eye),("downshift",cap)):
                    rs = exact_regrets(x[train],y[train],q,bound)
                    if rs is not None:
                        joint, sep = rs
                        loss, hit = regret(-joint[None,:],actual)
                        picks = np.isclose(joint,joint.min(),rtol=0,atol=1e-10)
                        measured_max = (max(actual)-actual[picks]).max()
                        policies[kind].append((i,joint.min(),sep.min(),loss[0],hit[0],measured_max))
        if not contracts:
            surface.append((np.array(losses),np.array(near)))
            print("surface", i, "best mean-regret methods",
                  [LABELS[j] for j in np.argsort(surface[-1][0].mean(axis=0))[:2]], flush=True)
        else:
            print("finished material", i, flush=True)
    if not contracts:
        losses = np.vstack([x for x,_ in surface])
        hits = np.vstack([y for _,y in surface])
        for name,loss,hit in zip(LABELS,losses.T,hits.T):
            print(f"{name:18} mean regret {loss.mean():.6f}, worst {loss.max():.6f}, "
                  f"within .02 {hit.mean():.4f}")
        print("per-material mean regrets in label order")
        print(np.round([x.mean(axis=0) for x,_ in surface],5))
    else:
        for kind, vals in policies.items():
            a = np.array(vals)
            for tol in (.02,.05,.1):
                use = a[:,1] <= tol+1e-7
                sep = a[:,2] <= tol+1e-7
                agrees = a[:,5] <= tol+2*EPS+1e-7
                print(kind, "fit", len(a), "decision tolerance", tol, "joint / separate / observed "
                      "within tolerance + two measurement widths", sum(use),sum(sep),sum(use & agrees))
            print(kind,"mean granted-box minimax regret",a[:,1].mean(),
                  "mean observed regret on fits",a[:,3].mean())


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--contracts", action="store_true")
    main(parser.parse_args().contracts)
