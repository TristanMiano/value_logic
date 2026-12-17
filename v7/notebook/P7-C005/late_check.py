"""Check continuation values independently at unique-right offers and ties."""
import numpy as np
from exchange_late import *
from last_claim import at,solve,model,HALF,END
from courts import simulate,tally


def verify():
    b,dirs,k=court(H)
    rng=np.random.default_rng(72957)
    n=0
    for left in (3,5,7):
        roots,metadata=boards(8,891333+left,left)
        for b,m in zip(roots,metadata):
            mask=np.empty(64,np.int32)
            q=candidates(b,1,dirs,mask)
            _,y=solve(model(b),True)
            for v,a in enumerate(mask[:q]):
                x,w=rng.normal(size=(2,10))
                for r in (0,1):
                    for p in (HALF,END):
                        z,d=value_of(b,a,x,w,1-2*r,float(p),k,dirs,float(p))
                        assert z[3]==float(at(y[v][r],p))
                        if k[a]==H:
                            assert d[3]==float(at(y[v][r],END)-at(y[v][r],0))
                        else:
                            assert np.all(d==0.)
                        assert z[2]<=min(z[3],z[0])+1.e-10
                        assert z[1]>=max(z[3],z[0])-1.e-10
                        n+=1
            # A policy with equal scores chooses uniformly by index.
            prob=np.empty(64)
            chance(b,k,1,dirs,mask[:q],np.zeros(10),prob)
            np.testing.assert_allclose(prob[:q],1/q)
    print(n,'root moves agree at perfect play, pure and mixed backups ordered')


if __name__=='__main__':
    verify()
