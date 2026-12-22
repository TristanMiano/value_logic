"""Independent arithmetic checks, also useful for readers loading the compact archive."""
from breed import *
from trial import schools


def check(folder):
    a=np.load(Path(folder)/'selected.npz')
    items=schools(folder)
    assert list(a['names'])==list(items)
    assert np.array_equal(a['keys'],np.arange(53001,53385))
    assert np.array_equal(a['stages'],[0,16,64,256,768])
    g=a['genome']
    assert np.all(g[0,:,:,0]==1.) and not g[0,:,:,1:4].any() and not g[0,:,:,9::6].any()
    torch.set_num_threads(1)
    u=facts(331311,512)
    gap=diff=faults=0
    for j,key in enumerate(items):
        s=School(**items[key])
        x=history(u,s)
        if not s.capacity:
            assert not g[:,j,:,4:].any()
        R,H,p,S=x.transpose(2,0,1)
        q=H/p
        # Substitute a different service record into the ordinary accounting formula.
        alt=x.copy()
        alt[...,1]=p*(.5+(q-.5)*s.link)
        y=inferred(alt)+s.transfer*(2.*u[...,4]-1.)
        gap=max(gap,float(abs(y-S).max()))
        X=torch.tensor(x.reshape(1,-1,4),dtype=torch.float32)
        h=scale(X)*torch.from_numpy(mask(s))
        v=profiles(torch.from_numpy(g[-1,j:j+1]),h).numpy()[0].reshape(-1,len(x),2)
        test=np.array([behavior(x,s,w) for w in g[-1,j]])
        diff=max(diff,float(abs(v-test).max()))
        faults+=int(np.count_nonzero((v[...,0]<v[...,1])!=(test[...,0]<test[...,1])))
    assert gap<1e-14 and diff<1e-4
    print('Maximum settlement error',gap,'maximum score error',diff)
    print('Choice mismatches',faults,'of',g.shape[1]*g.shape[2]*len(x))


if __name__=='__main__':
    check(sys.argv[1])
