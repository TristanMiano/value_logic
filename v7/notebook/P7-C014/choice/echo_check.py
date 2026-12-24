"""Extra checks on disjoint example histories and offered prices. Run python echo_check.py."""
import numpy as np
import torch
import echo as m


def check():
    # Verify both directions of withdrawal, training gains and cold controls,
    # with an independent scalar-network update loop.
    w = 12
    keys = list(range(99640,99640+m.GROUP))
    items,success = map(np.stack,zip(*[m.design(i) for i in keys]))
    assert np.all(success.sum(1)==128)
    assert np.take_along_axis(success,items,axis=-1).all()
    assert np.all(items[:,0]!=items[:,1])
    index = lambda *a:np.stack([m.streams(k,*a) for k in keys])
    idx = index(22,16,True)
    assert (idx[:,[0]]==idx[:,[1,3]]).all()
    assert (idx[:,:,:,:8]==items[:,0,None,None,None]).all()
    assert (idx[:,:,:,8:16]==items[:,1,None,None,None]).all()
    early = (np.arange(m.N)==items[:,[0,1,0,0],None]).astype(float)
    net = [torch.nn.Parameter(torch.tensor(np.concatenate(s),dtype=torch.float32))
           for s in zip(*(m.params(k,w) for k in keys))]
    m.train(net,index(1,8,True),early,[],None)
    before = [p.detach().clone() for p in net]
    with torch.no_grad():
        y = m.reversal(net,items,idx,early)
        s = m.stats(net,items,early)
    for left,right in zip(net,before):
        assert torch.equal(left,right)
    np.testing.assert_allclose(y[:,0,3],s[:,m.MET.index('signed_bid')],atol=1e-5,rtol=0.)
    jj = 1
    a,b = items[jj]
    def one(person,i,j):
        W,b1,V,b2,U,b3 = vv = [p[4*jj+person].detach().clone().requires_grad_()
                              for p in before]
        opt = torch.optim.Adam(vv,lr=.01)
        def score(r):
            return ((m.X[r]@W+b1).relu()@V+b2).relu()@U+b3
        result = []
        for k in range(17):
            if k in m.AGAIN:
                vals = score([int(i),int(j)]).detach().numpy().astype(float).clip(0,1)
                bid = vals[0,0]-vals[1,0]
                # Uniform common fees and an independently computed opportunity cost.
                price = (np.arange(100000)+.5)/50000-1
                result.append(((price>bid)*(1-price)).mean())
            if k<16:
                opt.zero_grad()
                r = idx[jj,0,k]
                loss = (score(r).flatten()-torch.tensor(r==i,dtype=torch.float32))**2
                loss.mean().backward()
                opt.step()
        return np.array(result)
    ref = np.stack([one(0,a,b)+one(1,b,a),one(0,b,a)+one(1,a,b),
                    one(3,a,b)+one(3,b,a)],axis=1)/2
    np.testing.assert_allclose(y[jj,:,:3],ref,atol=.00005,rtol=0.)
    print('Independent tariff, update, withdrawal, reset and signed fee checks passed.')


if __name__=='__main__':
    check()
