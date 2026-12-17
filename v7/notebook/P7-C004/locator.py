"""Identify the protected positions from the judgments of unrelated teachers."""
from carry import *
from tunnel import GRADES,LABELS,ROUNDS,slots
from itertools import product

LOOK=('loud','founder','final','end_loud','cyclic_in','cyclic_out','opposite','quiet',
      'one_pred','mean_pred','actual','untrained','control','contrast')
TASKS=('victory','defeat','margin','swing','border')
RANKS=('recover','full','none','old','new','first','overlap','mass','valid',
       'hits','oldest','newest')
USE=('passed','initial','physical','direct','error','match','energy','load')
PROFILE=('largest','width','cos','other','original','replacement','support','pooled','efficiency',
         'one','own','angle','match','early_old','early_new','gain','oracle')


def dot(x,y):
    return np.einsum('bnd,bnd->bd',x,y)


def unit0(x):
    return x/np.maximum((x*x).sum(1,keepdims=True)**.5,1.e-15)


def sim(x,y):
    return np.sum(unit0(x)*unit0(y),1)


def get(folder):
    with np.load(folder/'probe.npz') as h:
        d=h['y'].astype(float)
        cash=h['cash'].astype(float)
        goals=h['goal'].astype(float)
        anchors=h['anchors']
        original=h['corners']
    y=(d[:,0]-d[:,1]).reshape(len(d),-1)
    q=cash[:,:,0]-cash[:,:,1]
    x=goals[:,0]-goals[:,1]
    return y,q,x,original,anchors


def bases(folder):
    school=[]
    preds=[]
    for j in range(ROUNDS):
        matrix,r=coordinates(folder,j,np.float64)
        school.append(matrix.reshape(2,3,11,STATES,WIDTH))
        with np.load(folder/f'space{j}.npz') as h:
            preds.append(h['pred'].astype(float))
    return np.stack(school),np.stack(preds)


def fit(x,h):
    # Move-contrast slopes from the common archive, without using
    # which cells are truly stable or any rollout labels at the new seats.
    return (x@inner(h))[...,0]


def lens(y,cost=1.):
    a=y[:SEEN]
    eye=np.eye(a.shape[1])
    return np.linalg.solve(a.T@a+eye*cost,a.T)


def locate(coeff,axis,original,anchors):
    # Unknown signs. Determine the four largest magnitudes anywhere,
    # including center squares, which can also affect payoffs.
    w=abs(coeff)
    order=np.argsort(-w,axis=-1,kind='stable')
    def hits(loc,count=4):
        return np.isin(order[:,:count],loc).sum(1)/4
    normal=hits(original)
    swapped=hits(anchors)
    correct=np.where(axis==0,normal,swapped)
    masses=w[:,original].sum(1)
    upcoming=w[:,anchors].sum(1)
    primary=np.where(axis==0,masses,upcoming)
    foreign=np.where(axis==1,masses,upcoming)
    one=np.where(axis==0,hits(original,1),hits(anchors,1))
    focus=np.where(axis==0,hits(original,8),hits(anchors,8))
    rows=[correct,correct==1.,correct==0.,normal,swapped,4*one,
          primary/np.maximum(1.e-15,w.sum(1)),primary,primary>foreign,focus,
          masses,upcoming]
    assert len(rows)==len(RANKS)
    return np.stack(rows,-1)


def signal(arr):
    k=trans(inner(arr[1]))@inner(arr[0])
    for i in range(2,len(arr)):
        k=(trans(inner(arr[i]))@inner(arr[i-1]))@k
    q,s,v=np.linalg.svd(k,full_matrices=False)
    primary=arr[0]@trans(v[:,:1])
    result=arr[-1]@q[:,:,:1]
    return k,primary,result,s


def scores(arr,x,goal,y,original,anchors,pred):
    a=arr[0]
    axis=np.repeat([0,1],5)
    m=np.arange(10)
    # Single-rule and opposite-direction teachers use independent
    # cohorts even if the principal objective is changed between stages.
    field=arr[:,m]
    swap=arr[:,m].copy()
    for j in range(1,len(arr)):
        if j%2:
            swap[j]=arr[j,[1,0,2,3,4,6,5,7,8,9]]
    across=np.stack([arr[j,5*axis+(m+j)%5] for j in range(ROUNDS)])
    k,early,late,s=signal(field)
    z,ab,uv,_=signal(across)
    _,_,alt,_=signal(swap)
    raw=arr[:,10:11]
    _,_,control,_=signal(raw)
    learn=x
    designs=[a[m,:,-1:],early,late,arr[-1,m,:,-1:],ab,uv,alt,
             a[m,:,:1],pred[0,:,:,None],pred.mean(0)[:,:,None],goal.T[:,:,None],
             np.tile(control,(10,1,1)),arr[0,10,:,-1:][None].repeat(10,axis=0)]
    coefficients=[fit(learn,q) for q in designs]
    # Compare the signal change in the original and exchange conditions.
    # Taking the slope change can also reveal which cells lost influence.
    fixed=coefficients[9]
    shift=(abs(fixed)-abs(fixed[(m+5)%10])).clip(min=0.)
    coefficients.append(shift)
    report=np.stack([locate(f,axis,original,anchors) for f in coefficients])
    return report,(k,early,late,s)

def study(folder):
    y,cash,goal,orig,anchors=get(folder)
    arr,saved=bases(folder)
    axis=np.repeat([0,1],5)
    signs=np.column_stack([y[:,orig].sum(-1),y[:,anchors].sum(-1)])
    records,returns,views=[],[],[]
    for im,size in enumerate(CAP):
        pred=saved[:,:size].mean(1)
        for j in range(3):
            network=arr[:,im,j]
            fits,pars=scores(network,lens(y),goal,y,orig,anchors,pred)
            k,early,late,s=pars
            g=out(late)
            old=out(early)
            a=abs(sim(g,signs[None,SEEN:,0:1]))[:,0]
            b=abs(sim(g,signs[None,SEEN:,1:]))[:,0]
            known=np.where(axis==0,a,b)
            wrong=np.where(axis==0,b,a)
            align=abs(sim(g,old))[:,0]
            o=abs(sim(old,signs[None,SEEN:,0:1]))[:,0]
            p=abs(sim(old,signs[None,SEEN:,1:]))[:,0]
            output=pred.mean(0)[:,SEEN:]
            train=goal[SEEN:].T
            direct=.5*(np.sign(output)*train).mean(1)
            oracle=.5*abs(train).mean(1)
            curr=(.5*np.sign(pred[0,:,SEEN:])*train).mean(1)
            repeat=abs(sim(pred[0,:,SEEN:,None],pred[-1,:,SEEN:,None]))[:,0]
            match=.5+.5*(np.sign(pred[0,:,SEEN:])*np.sign(pred[-1,:,SEEN:])).mean(1)
            stable=np.stack([s[:,0],(s*s).sum(1)**2/(s**4).sum(1),
                             known,wrong,a,b,align,direct,direct/oracle,curr,curr/oracle,
                             repeat,match,o,p,direct-curr,oracle],1)
            assert stable.shape==(10,len(PROFILE))
            records.append(fits)
            views.append(stable)
            stage=[]
            for stream in cash:
                x=network[0,:10]
                w=starter(x,stream)
                start=x@w
                end=network[-1,:10]@(k@w)
                owner=profit(out(start),stream[SEEN:])
                take=profit(out(end),stream[SEEN:])
                # Single surviving physical cue with orientation learned
                # from the first 128 examples for each of the new clients.
                r=signs[:TAUGHT].T@stream[:TAUGHT]
                plays=signs[SEEN:,axis].T[:,:,None]*r[axis,None]
                simple=profit(plays,stream[SEEN:])
                newer=network[-1,:10]
                straight=newer@(trans(inner(newer))@inner(start))
                keep=profit(out(straight),stream[SEEN:])
                change=sq(out(start)-out(end))
                m0=.5+.5*prod(np.sign(out(start)),np.sign(out(end)))
                chain=sq(inner(end))
                v=[take,owner,simple,keep,change,m0,chain,sq(out(end))]
                assert len(v)==len(USE)
                stage.append(np.stack(v,-1).reshape(10,8,-1,len(v)).mean(2))
            returns.append(stage)
    for outdata in (views,records,returns):
        assert np.isfinite(outdata).all()
    np.savez(folder/'locator.npz',loc=records,profiles=views,rewards=returns)


if __name__=='__main__':
    for v in map(int,sys.argv[2:]):
        n,k=divmod(v,1000)
        study(Path(sys.argv[1])/'tunnel'/str(n)/str(k))
        print(v,flush=True)
