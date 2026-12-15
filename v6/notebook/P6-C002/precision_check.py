"""Check linear memory calibration against normal equations and the spectral risk."""
import numpy as np
from precision import project


rng=np.random.default_rng(319)
errors=[]
for i in range(50):
    H=rng.normal(size=(200,10))
    H*=np.geomspace(1.,1.e-4,10)
    F=rng.normal(size=(200,2))
    h=rng.normal(size=(30,10))*np.geomspace(1.,1.e-4,10)
    for w in [True,False]:
        s,R,Z=project(H,h,F,w)
        for delta in [.0001,.01,.03,1.]:
            A=R*(s/(s*s+delta**2))[:,None]
            # Recompute in original axes. Whiten in arbitrary orientation via QR.
            J=np.linalg.inv(np.linalg.qr(H)[1])*np.sqrt(len(H)) if w else np.eye(10)
            X=H@J
            B=np.linalg.solve(X.T@X/len(X)+delta**2*np.eye(10),X.T@F/len(X))
            pred=h@J@B
            loss=np.linalg.norm(X@B-F)**2/len(X)+delta**2*np.linalg.norm(B)**2
            ideal=np.linalg.norm(F)**2/len(H)-np.linalg.norm(R)**2
            formula=ideal+((R*R).sum(1)*delta**2/(s*s+delta**2)).sum()
            errors.append([abs(loss-formula),np.max(abs(pred-Z@A))])
print('400 checks, max spectral risk and prediction errors',np.max(errors,axis=0))
assert np.max(errors)<1.e-8
