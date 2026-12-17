"""Pilot selection of which teachers to offer under a limit on messages.
Development check with fresh orientation examples. No new independent worlds.
"""
from notices import *
from summary import contrasts

SOURCES=('core','discovered','opposite','weak','none')
CHANNELS=('local','half','specific','weighted','all','obvious','flat','default')
BUDGET=(0,48,48,48,96,0,0,48)
RATES=(0.,.005,.01,.02,.04,.08,.16)
SEATS=(0,48,96)
FIELDS=('price','disagree','positive','reversed','receive','high')


def score(guide,signal,u,v,h,marked):
    # u,v = 256 x 96 local evidence. A single signed contribution per client.
    # h = payoffs on the separate 2,048 cases.
    def signs(data):
        return data.sum(0)>=0
    a,b=signs(u),signs(v)
    average=np.linalg.norm(v,axis=0)
    weight=np.divide(abs(v.sum(0)),average,out=np.zeros(96),where=average>0)
    idx=np.arange(96)%2==0
    c=decode(a,b,weight)
    assert np.sum(marked)==48
    # Two extra ways to settle every action without asking other schools.
    # 'obvious': shared positive orientation. 'flat': same sign estimated
    # from pilots by family. 'default': send 48 signs, use public defaults.
    fixed=np.where(marked,a,guide)
    left=np.stack([a,a,a,a,a,np.ones_like(a),guide,fixed])
    right=np.stack([b,np.where(idx,a,b),np.where(marked,a,b),c,a,np.ones_like(a),guide,fixed])
    # For exactly zero scores, both choose first. Expand signs analytically
    # to avoid evaluating every decision separately.
    same=(signal==0)
    direct=.5*same@h/len(h)
    effect=.5*np.sign(signal)@h/len(h)
    price=direct[None]+(left.astype(float)+right.astype(float)-1)*effect[None]
    disagreement=(1.-same.mean())*(left!=right)
    return np.stack([price,disagreement,left,right,
                     direct+(2.*left-1)*effect,direct+(2.*right-1)*effect],2)


def plan(d,start=0):
    a,_,x,c=read(d)
    with np.load(d/'ties.npz') as f:
        y=f['parameters'][0]
    w=np.stack([a,y[:,1],y[:,8],y[:,4],y[:,9]])
    z=x@w.T
    b=c[:,:96]
    return z,b,start


def run(pack,prior,marked):
    z,b,start=pack
    result=[]
    for i in range(z.shape[1]):
        contrast=z[start:start+512,i,None]*b[start:start+512]
        result.append(score(prior[i],z[1024:,i],contrast[:256],contrast[256:],b[1024:],marked[i]))
    return np.stack(result)


def assign(work,n):
    # All family orders and default signs are set in pilots only.
    # Favor communicating for the jobs most likely to disagree over the
    # public discovered teacher, and use the same family public order for
    # a given teacher at any attempted price.
    files=[plan(work/'rebuild'/str(n)/str(k)) for k in range(1,5)]
    example=run(files[0],np.ones((5,96),bool),np.tile(np.arange(96)%2==0,(5,1)))
    assert example.shape==(5,8,96,6)
    results=np.stack([run(data,np.ones((5,96),bool),np.tile(np.arange(96)%2==0,(5,1)))
                      for data in files])
    cent=results[:,:,0].reshape(4,5,8,12,6)
    learned=cent.mean((0,3))
    rank=np.argsort(-learned[:,:,1],axis=1,kind='stable')
    direct=((learned[:,:,2]+learned[:,:,3])>=1.).repeat(12,axis=1)
    where=(np.argsort(rank,axis=1)<4).repeat(12,axis=1)
    return direct,where,np.stack([run(data,direct,where) for data in files])


def select(price,budget,cal,ev):
    use=np.flatnonzero(np.array(BUDGET)<=budget)
    def utility(h):
        return h[...,0]-price*h[...,1]
    k=utility(cal.mean((0,3)))[:,use]
    i,j=np.unravel_index(np.argmax(k),k.shape)
    return (dict(winner=SOURCES[i],letters=CHANNELS[use[j]],bits=BUDGET[use[j]],
                 forecast=k.max()),ev[:,i,use[j]].mean(1))


def grade(work):
    outcomes,schools,books,units=[],[],[],[]
    for n in (8,12):
        home=work/'rebuild'/str(n)
        signs,shift,cal=assign(work,n)
        keys=range(401,437)
        ev=np.stack([run(plan(home/str(k),512),signs,shift) for k in keys])
        assert np.isfinite(ev).all()
        np.testing.assert_allclose(ev[...,0],.5*(ev[...,4]+ev[...,5]),atol=1.e-8)
        for i,source in enumerate(SOURCES):
            books.append(dict(nboard=n,teacher=source,defaults=''.join(map(str,signs[i,::12].astype(int))),
                          send=''.join(map(str,shift[i,::12].astype(int)))))
            for l,name in enumerate(CHANNELS):
                g=ev[:,i,l].mean(1)
                outcomes.append(dict(nboard=n,rule=source,option=name,**dict(zip(FIELDS,g.mean(0))),
                                      **interval(g[:,0]-PRESSURE*g[:,1])))
        for price in RATES:
            seen=None
            for space in SEATS:
                fixed,val=select(price,space,cal,ev)
                profit=val[:,0]-price*val[:,1]
                if space==0:
                    base=profit
                schools.append(dict(nboard=n,charge=price,space=space,**fixed,gain=profit.mean(),
                               mismatch=val[:,1].mean(),reward=val[:,0].mean(),**interval(profit-base)))
                for k,j in enumerate(keys):
                    units.append(dict(nboard=n,charge=price,space=space,world=j,
                                 paid=profit[k],inc=profit[k]-base[k]))
                seen=profit
    for tag,rows in [('pupil',outcomes),('school',schools),('book',books),('units',units)]:
        table(work,'letters_'+tag,rows)


if __name__=='__main__':
    grade(Path(sys.argv[1]))
