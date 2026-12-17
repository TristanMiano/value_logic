"""Counterfactual private client labels. Test one communicated bit per job."""
from convention import *

SHARE=(0,16,64,128,192,256)
ALLOWED=(0,1,2,3,4,7,8,9,10,11,12,13)


def case(d,n,k):
    a,b,x,c=read(d)
    with np.load(d/'cases.npz') as f:
        exam=tensor(encode(f['y']))
    new=tensor(c[:,:96])
    params=rewards(d,n,k)
    seeds=np.random.SeedSequence([7409,n,k]).generate_state(2)
    screens=[]
    for i in range(2):
        with np.load(d/f'train{i}.npz') as f:
            y=f['y']
            winner=f['b'][:,:,0]
            border=f['b'][:,:,4]
        u=(raw(y)@params[i]).astype('f')
        u[:,:,3]=winner
        u[:,:,6]=border
        h,q=collect((tensor(encode(y)),u),exam,None,seeds[i],512,16,scalar=True)
        screens.append(diff(pack(h[-1][:,:10],16)))
    def train(i,ids):
        z=screens[i]
        pred=ridge(z[:,ids],new[ids],z[:,1024:],18.75*16)
        def teach(w):
            f=x@w
            return tensor(f[1024:,None]*(f[ids]@c[ids,:96])[None])
        extra=[teach(a),teach(params[0,:,1]),torch.ones_like(pred[0]),pred[6]]
        mat=torch.cat((pred,torch.stack(extra)),0)
        mat[6]=0.
        action=torch.sign(mat)
        action[10:]=torch.where(mat[10:]>=0,1.,-1.)
        return action

    def willingness(u,v):
        margin=torch.stack([.5*r*new[None,1024:] for r in (u,v)]).mean((-1,-2))
        match=.5+.5*(u.flatten(1)@v.flatten(1).T)/u[0].numel()
        return margin.cpu().numpy(),match.cpu().numpy()
    first=np.arange(STUDY)
    fixed=train(0,first)
    markets=[]
    for common in SHARE:
        ids=np.r_[first[:common],first[common:]+STUDY]
        assert len(np.intersect1d(first,ids))==common
        markets.append(willingness(fixed,train(1,ids)))
    gains,agreement=[np.stack(z) for z in zip(*markets)]
    with np.load(d/'convention.npz') as f:
        np.testing.assert_allclose(f['match'],agreement[-1],atol=2.e-5)
        np.testing.assert_allclose(f['gain'],gains[-1],atol=2.e-6)
    # Direct rules multiply by the sign of a single dot product.
    # Broadcast one sign per client from A to B and resolve a zero
    # coefficient as positive. Verify equivalence on the complete panel.
    corrections=[]
    for j,w in [(10,a),(11,params[0,:,1])]:
        z=x@w
        slopes=np.stack([z[t:t+256]@c[t:t+256,:96] for t in (0,256)])
        sign=slopes>=0
        message=sign[0].astype(np.uint8)
        assert len(np.packbits(message))==12
        v=z[1024:,None]
        def action(s):
            return np.where(v*np.where(s,1.,-1.)>=0,1.,-1.)
        p0,p1=map(action,sign)
        replay=action(np.unpackbits(np.packbits(message)).astype(bool))
        assert np.array_equal(p0,replay)
        pay=.5*c[1024:,:96]
        direct=(p0*pay).mean()
        rate=np.mean(p0==p1)
        corrections.append([np.mean(message!=sign[1]),rate,direct,
                            .5*(direct+(p1*pay).mean()),np.mean(slopes==0)])
        if not (slopes==0).any():
            np.testing.assert_allclose([direct,rate],[gains[0,0,j],agreement[0,j,j]],atol=1.e-6)
    np.savez(d/'separate.npz',gains=gains,agreement=agreement,broadcast=corrections)


if __name__=='__main__':
    for v in map(int,sys.argv[2:]):
        n,k=divmod(v,1000)
        start=time.perf_counter()
        case(Path(sys.argv[1])/'rebuild'/str(n)/str(k),n,k)
        print(v,round(time.perf_counter()-start,2),flush=True)
