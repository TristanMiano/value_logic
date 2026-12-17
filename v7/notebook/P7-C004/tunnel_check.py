"""Cross-check corner protection, scores and candidate moves independently."""
from tunnel import *
from prizes import basis


def verify(work,n,k):
    root=work/'tunnel'/str(n)/str(k)
    with np.load(root/'probe.npz') as f:
        x,a,y=[f[h] for h in ('x','a','y')]
        c,s,p=[f[h] for h in ('corners','anchors','flip')]
    assert np.array_equal(p[p],np.arange(n*n)) and (p[c]==s).all()
    assert len(np.unique(np.r_[c,s]))==8
    old = np.take_along_axis(x.reshape(-1,n*n),a,axis=1)
    current = np.take_along_axis(y.reshape(len(x),2,n*n),a[...,None],axis=-1)
    assert (old==0).all() and (current==1).all()
    assert ((y!=0).sum((-2,-1))==(x!=0).sum((-2,-1))[:,None]+1).all()
    for perm,land in [(p,s),(np.arange(n*n),c)]:
        z,t=replay(x[:400],y[:400],perm,3,1048)
        # Transfer the actual first-move effects and never turn a corner afterwards.
        before=y[:400].reshape(400,2,-1)[:,:,land]
        endpoint=z.reshape(400,2,3,-1)[...,c]
        assert ((endpoint==before[:,:,None])|(before[:,:,None]==0)).all()
        np.testing.assert_array_equal(x[:400].sum((-2,-1))[:,None,None]+t[...,3]+2*t[...,4],
                                      z.sum((-2,-1)))
        predicted=basis(x[:400],y[:400],z,t)
        np.testing.assert_allclose(labels(z,t)[:,:,[0,2,3,4]],
                                   predicted[:,:,[0,1,21,4]],atol=1.e-5)
        # A permutation at the very end of the game never changes the winner.
        same=z.reshape(400,2,3,-1)[...,p].reshape(z.shape)
        np.testing.assert_array_equal(labels(z,t)[...,:3],labels(same,t)[...,:3])


if __name__=='__main__':
    for n in [8,12]:
        verify(Path(sys.argv[1]),n,1)
    print('Swaps, occupancy, protection, payoffs and the endpoint permutation control pass')
