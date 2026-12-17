"""A convention can be renewed independently, jointly or after prices change."""
from ties import *
from stability import earn

ACTIONS=('exact','archived','independent','victory','fixed','separate','opposed',
         'large','archived_flip','random','tie_rule','priority','pass','border')
FULL=(0,1,2,3,4,7,8,9,10,11,12,13)


def trial(d,n,k):
    a,b,x,c=read(d)
    pos=np.r_[np.arange(STUDY),np.arange(1024,1024+EVAL)]
    with np.load(d/'cases.npz') as f:
        exam=tensor(encode(f['y'][pos]))
    new=tensor(c[pos,:96])
    params=rewards(d,n,k)
    seeds=np.random.SeedSequence([7409,n,k]).generate_state(2)
    mask=(x[1024:]@a)!=0
    enrolled=[]
    margin=[]
    for i in range(2):
        with np.load(d/f'train{i}.npz') as f:
            y=f['y']
            winner=f['b'][:,:,0]
            border=f['b'][:,:,4]
        u=(raw(y)@params[i]).astype('f')
        u[:,:,3]=winner
        u[:,:,6]=border
        h,q=collect((tensor(encode(y)),u),exam,None,seeds[i],512,16,scalar=True)
        z=diff(pack(h[-1][:,:10],16))
        mat=ridge(z[:,:STUDY],new[:STUDY],z[:,STUDY:],18.75*16)
        # A fixed convention can be expressed exactly as a public linear
        # instruction of length n^2 plus one slope per task. Both schools
        # see the same student labels. Ties default to the first action.
        def teach(w):
            f=x@w
            return tensor(f[1024:,None]*(f[:STUDY]@c[:STUDY,:96])[None])
        extra=[teach(a),teach(params[0,:,1]),torch.ones_like(mat[0]),mat[6]]
        mat=torch.cat((mat,torch.stack(extra)),0)
        # The slot labelled 'opposed' was used to train 'border'. Store a
        # zero in that position, which is never an available action.
        mat[6]=0.
        action=torch.sign(mat)
        action[10:]=torch.where(mat[10:]>=0,1.,-1.)
        enrolled.append(action)
        margin.append(.5*action*new[None,STUDY:])
    h,g=enrolled
    match=.5+.5*(h.flatten(1)@g.flatten(1).T)/h[0].numel()
    agree=match.cpu().numpy()
    gains=torch.stack(margin).mean((-1,-2)).cpu().numpy()
    incidence=[]
    for keep in [~mask,mask]:
        a,b=h[:,keep].flatten(1),g[:,keep].flatten(1)
        rate=.5+.5*(a@b.T)/a.shape[1]
        incidence.append(rate.cpu().numpy())
    assert (agree>=0.).all() and (agree<=1.).all()
    np.testing.assert_allclose(agree,incidence[0]*(1-mask.mean())+incidence[1]*mask.mean(),atol=2.e-6)
    np.testing.assert_allclose(agree[10:,10:].diagonal()[:3],1.,atol=1.e-7)
    # Make sure the controlled change of two objectives leaves all
    # remaining networks unaffected. Assessed after their first pass.
    np.savez(d/'convention.npz',gain=gains,match=agree,conditions=incidence)


if __name__=='__main__':
    for v in map(int,sys.argv[2:]):
        n,k=divmod(v,1000)
        start=time.perf_counter()
        trial(Path(sys.argv[1])/'rebuild'/str(n)/str(k),n,k)
        print(v,round(time.perf_counter()-start,2),flush=True)
