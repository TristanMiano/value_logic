"""Independent arithmetic checks on a reproduction and a constructed bypass.

Uses the official inputs and role masks. Recomputes economic values from
two explicit return tables and interventions with weight masks, checking a
slice of recorded metrics through a separate path.
"""
from pathlib import Path
import csv
import argparse
import numpy as np

from market import Fit, Spec, rotation, ideal, W
from market_tests import discover, paired, mirrors


def quote(v, w):
    delta = (.5+.42*v[:, :3]) - (.5+.5*v[:, 3:4])
    reject_all = np.maximum(0., delta) @ w.T
    accept_all = np.maximum(0., -delta) @ w.T
    return np.minimum(reject_all, accept_all)


def direct(f, v, k=None):
    z = v.copy()
    if k is not None:
        z[:, 3] = 2*k-1
    return np.maximum(0., z @ (f.q @ f.u) + f.b)


def alternative(f, g=None):
    s = f.spec
    if g is None:
        _, g = discover(f)
    w = s.w
    old,new,donors = paired(s.seed)
    gold = quote(new,w)
    values = []
    for k in (None,0.):
        base = direct(f,old,k)
        y = base @ f.a + f.intercept
        for i in range(3):
            y += (direct(f,donors[i],k)-base) @ (f.a * g[:,i:i+1])
        values.append(y)
    raw = values[0]
    anchored = raw - values[1]
    a,b = mirrors(s.seed,2048)
    assert np.max(abs(quote(a,w)-quote(b,w))) < 1e-12
    assert np.allclose((.42*old[:,:3]) @ w.T, (.42*new[:,:3]) @ w.T)
    assert np.max(abs(gold[::2])) < 1e-12 and np.min(gold[1::2]) > .0039
    qty = lambda v: np.round((direct(f,v) @ f.a + f.intercept)*200.)
    blind = (qty(a)==qty(b)).all(1)
    # Test suppression of every role on every reflected case, with the
    # hidden sign computed from preactivations and cost derivatives.
    job_loss = 0.
    for i in range(3):
        slots = np.nonzero(g[:,i])[0]
        for v in (a,b):
            if len(slots):
                u = f.q @ f.u
                size = [(np.linalg.norm(f.a[j])*abs(u[3,j]),-j) for j in slots]
                j = -max(size)[1]
                bit = (v @ u[:,j] + f.b[j])*u[3,j] < 0.
            else:
                bit = np.zeros(len(v))
            job_loss += np.mean(np.maximum(0.,v[:,i])-bit*v[:,i]) * .42/6
    return {"raw_error":np.mean((raw-gold)**2)**.5,
            "ref_error":np.mean((anchored-gold)**2)**.5,
            "raw":((raw>.002)==(gold>.002)).mean(),
            "ref":((anchored>.002)==(gold>.002)).mean(),
            "ref_loss":np.mean((gold>.002)*(gold-.002)-(anchored>.002)*(gold-.002)),
            "price":gold[1::2].mean(),
            "mirror_job":job_loss,"floor_0.005":np.mean(blind*abs(a[:,:3]).mean(1))*.21}


def bypass_check():
    # Flip one report's orientation. Add two permanently active units
    # carrying the requisite affine correction and a constant endowment.
    f = ideal(Spec(837, "both"))
    u = f.u.copy()
    chosen = u[:,0].copy()
    u[:,0] *= -1
    u = np.column_stack([u,chosen,np.zeros_like(chosen)])
    b = np.r_[f.b, 2., 1.]
    a = np.vstack([f.a, f.a[0], -2*f.a[0]])
    f2 = Fit(f.spec, f.q,u,b,a,f.intercept)
    old, new, ds = paired(f.spec.seed)
    for v in [old,new,*ds]:
        assert np.max(abs(f2.predict(v)-quote(v,W))) < 1e-12
    blind = alternative(f2)
    # Both this always-active unit and the flipped unit have the same
    # price jump. The frozen empirical matching may choose either one.
    # Test the theorem using only exposed planes, also showing the blind fit.
    exposed = np.vstack([np.eye(5),np.zeros((2,5))])
    ans = alternative(f2,exposed)
    print("Blind matcher with a planted decoy, corrected RMS", blind["ref_error"])
    assert ans["raw_error"] > .01 and ans["ref_error"] < 1e-12
    return ans


def audit(folder):
    with open(folder/"market.csv") as file:
        data = list(csv.DictReader(file))
    assert len(data)==384
    n = 0
    for condition, clients in [("review","one"),("pair","both"),("duplicate","dup")]:
        for row in data:
            if row["condition"] != condition:
                continue
            seed = int(row["seed"])
            off = (seed - 61001)%16
            with np.load(folder/f"{condition}_{seed-off}.npz") as v:
                f = Fit(Spec(seed, clients), rotation(seed),
                        *(v[k][off] for k in ("u","b","a","intercept")))
            for name,value in alternative(f).items():
                assert abs(value-float(row[name])) < 1e-8, (condition,seed,name,value,row[name])
            n+=1
    assert n==192
    print(n, "trained models checked")


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("folder", nargs="?", type=Path)
    args = p.parse_args()
    print("Same quotes after a sign flip and bypass",bypass_check())
    if args.folder:
        audit(args.folder)
