"""An oracle mixture of all signed coordinate-code forecasts, fit separately per old start."""

import numpy as np
from scipy.optimize import minimize

from reset_bench import CODE, LEFT, RIGHT, coord_codes, source_tables
from reset_customers import Workshop, gross, outside_lamps, table_ids
from rule_accounts import CAP, ETA


def main():
    tables = source_tables("full")
    work = Workshop(LEFT,RIGHT,tables,np.full(256,1/256))
    maps = list(coord_codes(3)) + [CODE]
    y = outside_lamps(RIGHT,11,4)
    data = np.stack([y[table_ids(tables[:,c])] for c in maps]).astype(float)
    mean = data.mean(axis=1)
    assert np.allclose(mean,mean[0])
    z = ((1-2*ETA)*(data-mean[:,None,:])).transpose(1,0,2).reshape(256,-1)
    gains = []
    concentrations = []
    for mass, rows in zip(work.mass, work.weights):
        inside = np.any(np.abs(rows-work.prior)>1e-10,axis=1)
        weights = np.sqrt(mass[inside]/len(mean[0]))
        vec = (rows[inside] @ z).reshape(-1,len(maps), len(mean[0]))
        vec = (vec*weights[:,None,None]).transpose(1,0,2).reshape(len(maps),-1)
        gram = vec @ vec.T
        G, g = gram[:-1,:-1], gram[:-1,-1]
        def objective(w):
            return w @ (G @ w)/2 - g @ w
        ans = minimize(objective,np.zeros(len(g)),jac=lambda w:G@w-g,
                       bounds=[(0,1)]*len(g),constraints=[{"type":"ineq","fun":lambda w:1-w.sum(),
                                                            "jac":lambda w:-np.ones_like(w)}],
                       method="SLSQP",options={"ftol":1e-12,"maxiter":250})
        assert ans.success
        # Linearization over the entire constraint simplex certifies a global upper bound.
        grad = G @ ans.x-g
        gap = grad @ ans.x-min(0,float(grad.min()))
        gains.append((-ans.fun, -ans.fun+max(0,gap), gram[-1,-1]/2))
        concentrations.append(int(np.sum(ans.x>1e-3)))
    gains = np.array(gains)
    use = np.clip(gains/CAP,0,1)
    b = ETA+(1-2*ETA)*mean[0]
    base = gross(b,b).mean()
    net = base+np.mean(gains*use-CAP*use**2/2,axis=0)
    print("title, feasible mixture, convex upper bound, unrestricted truth",base,net.tolist())
    print("mean gross, storage, nontrivial mixing weights",gains.mean(axis=0).tolist(),
          use.mean(axis=0).tolist(),np.mean(concentrations))


if __name__ == "__main__":
    main()
