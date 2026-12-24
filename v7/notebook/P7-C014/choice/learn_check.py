"""Small tests independent of fitted results. Run python learn_check.py"""
import numpy as np
import learner as m


def pairwise():
    rng = np.random.default_rng(1808408)
    n = m.N
    for width in m.WIDTHS:
        net = m.parameters([1280000,1280001],width)
        for q in net:
            x = q.detach().numpy().reshape(2,2,5,-1)
            assert np.allclose(x[:,0],x[:,1])
            assert np.allclose(x[:,:,1:2],x[:,:,2:])
        assert not np.array_equal(net[0][0].detach().numpy(),net[0][1].detach().numpy())
    indices = [1280000,1280001]
    idx = m.records(indices,0).reshape(2,2,5,-1)
    assert np.array_equal(idx[:,0],idx[:,1])
    assert (idx[:,:,1:2]==idx[:,:,2:]).all()
    data = [m.histories(i) for i in indices]
    v,offers,goals = [np.stack(q) for q in zip(*data)]
    assert (v[:,:,:,0]==v[:,:,:,2]).all()
    assert (goals[:,0]==goals[:,2]).all()
    assert (goals[:,1]==goals[:,3]).all()
    z = rng.uniform(size=(2,2,5,4,n))
    i,j = np.where(~np.eye(n,dtype=bool))
    for age in range(5):
        r = m.rates(offers,goals,v[:,age],z)
        for a in range(2):
            for c in range(2):
                for b in range(5):
                    ref = v[a,age,c,b]
                    truth = ref[i]-ref[j]
                    for k in range(4):
                        f,g = z[a,c,0,k],z[a,c,b,k]
                        diff = np.abs((f[i]-f[j])-(g[i]-g[j])).mean()/2
                        loss = np.mean((g[i]-g[j]-truth)**2)/4
                        h,t,p = offers[a]
                        h,t = h.astype(int),t.astype(int)
                        choose = g[h]-g[t]>p
                        other = f[h]-f[t]>p
                        cash = np.where(choose,ref[h]-p,ref[t])
                        expected = [diff,loss,ref.mean(),g.mean(),abs(g-ref).mean(),
                                    np.mean(choose!=other),cash.mean(),
                                    np.mean(np.maximum(ref[h]-p,ref[t])-cash),
                                    int(g.argmax()==goals[a,b])]
                        np.testing.assert_allclose(expected,r[a,c,b,k,:9],atol=1e-11,rtol=0.)
    print('Independent fee, target, receipt and pairing checks passed.')


if __name__=='__main__':
    pairwise()
