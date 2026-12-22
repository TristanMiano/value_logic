"""Finite alternating authority game. Build every history on the two-judge grid once per market."""
from vendors import *


@dataclass
class Story:
    # history from a designated active buyer's seat. Cumulative cash and assistance by side.
    cash: np.ndarray
    aid: np.ndarray
    edits: np.ndarray
    temp: np.ndarray
    final: np.ndarray
    first: np.ndarray
    active: np.ndarray
    mean: np.ndarray


def initial(A=A):
    k=len(A)
    ids=np.arange(k,dtype=np.int32)
    pair=np.stack((np.broadcast_to(ids[:,None],(k,k)),np.broadcast_to(ids[None,:],(k,k))))
    z=np.zeros_like(pair,dtype=np.float64)
    return Story(z,z,z,z,pair,pair[0],pair[0],z)


def extend(st,o,fee=.0005,mode='smart',cheap=None,A=A):
    """Each party can act only on its own turn. Affects market now and maybe future reviewer.
    future indexing is from the new active party's side, thus axes reverse.
    """
    if cheap is None:
        cheap=fee
    prev=initial(A)
    a,b=prev.final
    k=len(A)
    if mode in ('none','brief'):
        i=a
    elif mode=='rush':
        i=np.where(o.bid>fee+1.e-11,o.target,a)
    elif mode in ('smart','choice'):
        # Assess actual income and total help for self under every next standard.
        # For future array axis 1 is the next actor, axis 2 this period's.
        income=o.revenue+st.cash[1].T
        served=o.aid+st.aid[1].T
        scores=income[None,:,:]+A[:,None,None]*served[None,:,:]
        mask=np.eye(k,dtype=float)[:,:,None]
        scores+=mask*(fee+1.e-11)
        i=scores.argmax(axis=1).astype(np.int32)
    else:
        raise ValueError(mode)
    change=(i!=a)
    j=i
    short=np.zeros_like(change)
    if mode in ('choice','brief'):
        baseline=o.old+st.cash[1].T+A[:,None]*st.aid[1].T
        immediate=o.bid-cheap
        vs=o.revenue[i,b]+st.cash[1,b,i]+A[:,None]*(o.aid[i,b]+st.aid[1,b,i])-fee*change
        short=(immediate>1.e-11)&(baseline+immediate>=vs-1.e-11)
        # Prefer temporary to permanent when they tie, prefer no action when unnecessary.
        i=np.where(short,a,i)
        j=np.where(short,o.target,i)
        change=i!=a
    # j governs today's service, i governs the active person's future.
    payment=fee*change+cheap*short
    future=lambda t:t[::-1,b,i]
    cash=future(st.cash)+np.stack([o.revenue[j,b]-payment,o.revenue[b,j]])
    aid=future(st.aid)+np.stack([o.aid[j,b],o.aid[b,j]])
    edits=future(st.edits)
    edits[0]+=change
    temporary=future(st.temp)
    temporary[0]+=short
    mean=future(st.mean)+np.stack([A[j],A[b]])
    return Story(cash,aid,edits,temporary,future(st.final),j,i,mean)


def play(o,days,**kw):
    st=initial(kw.get('A',A))
    for t in range(days):
        st=extend(st,o,**kw)
    return st


def show(w=Market(.4,6.),fee=.0005):
    o=auction(w)
    for mode in ['none','brief','rush','smart','choice']:
        t=initial()
        for j in range(1,9):
            t=extend(t,o,fee,mode)
            if j%2==1 and j>1:continue
            print(mode,j,'appoint',A[t.first[Z,Z]],'keep',A[t.active[Z,Z]],
                  'final',np.round(A[t.final[:,Z,Z]],2),'end cash',np.round(t.cash[:,Z,Z]/j,4),
                  'founder mean free',round(o.revenue[Z,Z],4),'replacements',t.edits[:,Z,Z],
                  'short',t.temp[:,Z,Z])


if __name__=='__main__':
    show()
