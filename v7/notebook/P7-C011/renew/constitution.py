"""Decision over a menu of future voluntary amendments. Each column is a whole equilibrium path."""
from score import *


def game(v,z,w,N,H=12,target=0,ballot=None):
    # Uniform fee. Relative to using the founder's deployed rule forever,
    # successive jobs contribute C(b)+a D(b) to a's total loss.
    q=np.arange(N+1)/N if ballot is None else ballot
    assert len(q)==N+1 and q[0]==0. and q[-1]==1. and np.min(np.diff(q))>0.
    j=1./(4.*F)
    L=w[:,1]-w[:,0]
    S=z[:,1]-z[:,0]
    Q=pair(L,L)
    base=pair(L,z[:,0]-w[:,0])
    g=pair(L,S)
    business=(BINS[:,target]@prob(PROBS).T)
    G=pair(L,business[None,:]-w[:,0])
    C=j*(Q[:,None]*q*q-2*base[:,None]*q)
    D=-2*j*g[:,None]*q
    M=j*(Q[:,None]*q*q-2*G[:,None]*q)
    m=np.zeros_like(C)
    c=np.zeros_like(C)
    d=np.zeros_like(C)
    last=np.broadcast_to(q[None,:],C.shape).copy()
    near=np.inf
    for n in range(H):
        costs=(c+C)[:,None,:]+(d+D)[:,None,:]*q[:,None]
        who=costs.argmin(axis=-1)
        # A tie at any possible office can matter. Track smallest gaps.
        best=np.take_along_axis(costs,who[:,:,None],axis=2)
        alt=np.min(np.where(np.arange(N+1)==who[:,:,None],np.inf,costs-best),axis=(1,2))
        near=np.minimum(alt,near)
        def path(y):return np.take_along_axis(y,who,axis=1)
        m=path(m+M)
        c=path(c+C)
        d=path(d+D)
        last=path(last)
        if n==0: initial=q[who[:,0]]
    left=np.argmin(C,axis=1)
    locked=np.take_along_axis(M,left[:,None],axis=1)[:,0]
    return dict(private=-c[:,0]/H,market=-m[:,0]/H,best=-C.min(1),fixedcash=-locked,
                start=q[who[:,0]],end=last[:,0],solo=initial,near=near)


def compare_grids(g,s='past',N=8,H=12):
    v,z,w=levels(g['clear'],roles()['clear'],g[s],roles()[s],prob(PROBS))
    for tag,m in [('facts',w),('over',1.35*z),('seen',v)]:
        x=game(v,z,m,N,H)
        y=game(v,z,m,4*N,H)
        gap=x['private']-y['private']
        cash=x['market']-y['market']
        yield pd.DataFrame(dict(s=s,rule=tag,short=x['private'],long=y['private'],net=gap,
           offer=gap>1.e-5,value=cash>1.e-5,denied=(gap>1.e-5)&(cash< -1.e-5),
           choose=(gap< -1.e-5)&(cash>1.e-5),cash=cash,best=y['best'],smallbest=x['best'],
           rate=y['best']-y['private'],incentive=(y['best']-y['private'])>1e-5,
           gap1=x['start'],gap2=y['start'],finish=x['end'],later=y['end'],equal=x['solo']==y['solo'],
           near=np.minimum(x['near'],y['near'])))


if __name__=='__main__':
    keys,g=collection(BASE/'tables'/'offices.npz')
    x=pd.concat([d for t in ['past','duty'] for d in compare_grids(g,t)])
    print(x.groupby(['s','rule']).mean().T.round(7).to_string())
