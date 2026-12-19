"""Independent small checks, no data from the registered series."""
import numpy as np
from carrier import PERMS, steps, initialize, law, measure


def verify():
    for seed in range(1,65):
        # Recover one online experience using NumPy RandomState rather than
        # the compiled implementation. Check ascent by a directional derivative.
        rng=np.random.RandomState(seed)
        i,j=rng.randint(24),rng.randint(24)
        if rng.random()<.55:j=0
        c=rng.randint(8)
        slot=j+(24*(c+1) if c<2 else 0)
        new=rng.random()<(c if c<2 else .36)
        x=rng.normal(size=3)
        x=x/np.linalg.norm(x)*np.sqrt(3.)
        target=PERMS[j]@np.linalg.solve(PERMS[i],x) if new else x
        e,d=initialize(seed,3)
        def value(a,b):
            z=b[slot]@a[i]@x
            return target@z-z@z*.5
        a=e.copy()
        b=d.copy()
        steps(a,b,PERMS,seed,.36,.55,1,.005)
        ge,gd=rng.normal(size=e.shape),rng.normal(size=d.shape)
        diff=(value(e+1.e-6*ge,d+1.e-6*gd)-value(e-1.e-6*ge,d-1.e-6*gd))/.000002
        full=(((a-e)*ge).sum()+((b-d)*gd).sum())/.005
        assert abs(diff-full)<1.e-8
    for p in (.36,.5,.64):
        for st in (0.,.55):
            b,mass,w,H,val,vec=law(p,st)
            ca,sa=vec[:,1]
            e=ca*np.eye(3)+sa*PERMS.transpose(0,2,1)
            d=np.concatenate([(1-j)*ca*np.eye(3)+j*sa*PERMS for j in b])
            r=measure(e,d,p,st)
            assert abs(r['gap'])<1.e-10
            assert abs(r['ac']-ca*sa)<1.e-10
            # Direct SVD of the weighted, fully informed transaction matrix.
            X=[]
            for j,v in enumerate(b):
                full=(1-v)*np.eye(3)+v*PERMS[:,None]@PERMS.transpose(0,2,1)[None]
                X.append((np.sqrt(w[:,None,None,None]*mass[j]/24.)*full).transpose(0,2,1,3).reshape(72,72))
            s=np.linalg.svd(np.concatenate(X),compute_uv=False)
            assert np.max(np.abs(s[:6]**2-np.repeat(val[::-1],3)))<1.e-10
            assert s[6]<1.e-9
    print('64 gradient, six weighted spectrum and optimal controller checks passed.')


if __name__=='__main__':verify()
