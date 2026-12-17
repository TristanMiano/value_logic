"""Independent checks on stability, evidence, transfer and public communication."""
from notices import *
from letters import assign,plan,run
from scipy.stats import beta


def binary():
    # Exhaust all single-bit errors around all possible public orientations.
    for message in BITS:
        p=np.tile(message,12)
        # 'decode' interleaves by family. Flip one entire family at a time.
        p=p.reshape(12,8).T.flatten().astype(bool)
        for j in range(8):
            q=p.copy()
            q[j*12:(j+1)*12]=~q[j*12:(j+1)*12]
            assert np.array_equal(decode(p,q,np.ones(96)),p)
    print('All 2,048 one-error cases corrected.')


def bit_prices(d,prior,sent):
    a,_,x,c=read(d)
    with np.load(d/'ties.npz') as f:
        w=f['parameters'][0,:,1]
    def direct(w,s):
        obs=x@w
        prices=c[:,:96]
        first=obs[s:s+256]@prices[s:s+256]
        next_obs=obs[s+256:s+512]@prices[s+256:s+512]
        def play(y):
            return np.where(obs[1024:,None]*np.where(y>=0.,1.,-1.)<0,-1.,1.)
        left,right=play(first),play(next_obs)
        return np.array([.25*((left+right)*prices[1024:]).mean(),(left!=right).mean()])
    check=run(plan(d,512),prior,sent)
    np.testing.assert_allclose(check[0,0,:,:2].mean(0),direct(a,512),atol=1.e-12)
    np.testing.assert_allclose(check[1,0,:,:2].mean(0),direct(w,512),atol=1.e-12)
    np.testing.assert_allclose(check[1,0,:,1].mean(),check[1,1,:,1].mean()+
                         (check[1,0,::2,1].sum()/96),atol=1.e-12)
    assert ((check[...,1]>=0.)&(check[...,1]<=1.)).all()
    assert np.all(check[:,4,:,1]==0)
    assert np.all(check[:,7,:,1]==0)


def unconditional(work):
    for n in (8,12):
        # Recompute the disjointness of positions in the new evidence panel
        # and the private student panel using all afterstates up to symmetry.
        from games import keys
        prior,marked,_=assign(work,n)
        for k in range(401,437):
            d=work/'rebuild'/str(n)/str(k)
            bit_prices(d,prior,marked)
            with np.load(d/'cases.npz') as f:
                ban=set(keys(f['y']).tolist())
            for name in ('train0','train1','community0','community1'):
                with np.load(d/(name+'.npz')) as f:
                    assert ban.isdisjoint(keys(f['y']).tolist())
        print(n,'All independent orientation tests and training exclusions verified.')


def limits(work):
    # For all-success proportions never construe a zero-width Student
    # interval as a confidence statement. Use whole-world indicators.
    for n in (8,12):
        ok=[]
        for k in range(301,341):
            d=work/'rebuild'/str(n)/str(k)
            a,b,x,c=read(d)
            with np.load(d/'invent.npz') as f:
                w=f['w'][:,0]
            sites=np.argsort(-abs(w),axis=1)[:,:4]
            with np.load(d/'seats.npz') as f:
                fraction=f['benefits'][6,1,11]
            ok.append([np.all(a[sites]>0),fraction==1.])
        for label,passed,family in zip(['four','fund'],np.sum(ok,0),[26,20]):
            print(n,label,passed,beta.ppf(.025/family,passed,41-passed))


if __name__=='__main__':
    binary()
    limits(Path(sys.argv[1]))
    unconditional(Path(sys.argv[1]))
