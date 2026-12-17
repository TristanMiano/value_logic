"""Decomposition, willingness to pay and residual disagreement."""
from federation import *
from summary import table, interval
from summary import contrasts as compare

def collect(work,n,keys):
    for k in keys:
        d=work/'rebuild'/str(n)/str(k)
        with np.load(d/'seats.npz') as f:
            s,y,r,t,u,b,w=[f[h] for h in ('signal','benefits','cross','ties','alone','indicators','directions')]
        with np.load(d/'invent.npz') as f:
            p=f['w']
        # Independently derived from freshly rotated coordinates.
        def check(a,b):
            np.testing.assert_allclose(abs(np.sum(a*b,1))/np.linalg.norm(a,axis=1),1.,atol=1.e-9)
        check(w[:,-1,:,0],p[:,0])
        check(w[:,0,:,0],p[:,1])
        np.testing.assert_allclose(t[:,:,0].sum(1),1.)
        np.testing.assert_allclose(t[:,:,2].sum(1),1.)
        np.testing.assert_allclose(t[:,:,5].sum(1),1.)
        np.testing.assert_allclose(t[:,:,6].sum(1),y[-1,:,0])
        assert np.isfinite(b).all() and np.isfinite(y).all()
        assert (y[:,1,8]<=y[:,1,11]).all()
        yield s,y,r,t,u,b


def report(work,keys=range(301,341)):
    lines,users,silent,tests,refs,actions,shifts=[],[],[],[],[],[],[]
    center=PROPORTION.index(.50)
    for n in (8,12):
        a,b,z,t,r,raw=[np.stack(q) for q in zip(*collect(work,n,keys))]
        v=raw[:,:,:,0]
        fits=raw[:,:,:,3]
        err=abs(v-fits)
        unscaled=abs(v-raw[:,:,:,2])
        prior=abs(v-fits[:,::-1])
        local=lambda q:q[:,:,1:-1].mean((1,2))
        def effect(j,field,p=.50):
            return b[:,PROPORTION.index(p),SEATS.index(j),BENEFIT.index(field)]
        def add(label,x,h,u=None,op='>'):
            tests.append((f'{label}{n}',x,op,h if n==8 or u is None else u))
        add('error',local(err),.018,op='<')
        add('foreign',local(prior)-local(err),.005)
        add('tilt',a[:,PROPORTION.index(.55),0]-a[:,PROPORTION.index(.45),0],.24,.42)
        add('span',a[:,center,1],.90)
        add('improve',effect(2,'balanced')-effect(1,'balanced'),.001,.0008)
        add('finance',effect(2,'second'),.70)
        drop=lambda cap:effect(cap,'least')-effect(cap,'least',.25)
        add('floor',drop(1)-drop(2),.004,.002)
        add('where',t[:,0,0,2],.92)
        add('agree',t[:,0,1,1],.92)
        add('extra',t[:,0,0,6],.0006,.0001)
        for i,q in enumerate(('domestic','pair','foreign')):
            refs.append(dict(nboard=n,which=q,**interval(r[:,i])))
        for j,p in enumerate(PROPORTION):
            q=a[:,j]
            lines.append(dict(nboard=n,shareA=p,**dict(zip(SIGNS,q.mean(0))),
                              simple_error=unscaled[:,:,j].mean(),corrected=err[:,:,j].mean(),
                              transfer=prior[:,:,j].mean(),**interval(q[:,0])))
            for i,h in enumerate(SEATS):
                y=b[:,j,i]
                users.append(dict(nboard=n,shareA=p,lessons=h,**dict(zip(BENEFIT,y.mean(0))),
                                  repeat=z[:,j,i].mean(),**interval(y[:,2]-b[:,j,0,2])))
        for i,h in enumerate(SEATS):
            for j,state in enumerate(['equal','different']):
                s=t[:,i,j]
                silent.append(dict(nboard=n,lessons=h,counts=state,
                              **dict(zip(TIES,s.mean(0))),**interval(s[:,6])))
        for i,k in enumerate(keys):
            actions.append(dict(nboard=n,world=k,overlap=a[i,0,-1],error=local(err)[i],
                  naive=local(unscaled)[i],other=local(prior)[i],**dict(zip(BENEFIT,b[i,center,1])),
                  solo=r[i,0],merged=r[i,1],away=r[i,2]))
            for j,p in enumerate(PROPORTION):
                shifts.append(dict(nboard=n,world=k,shareA=p,alignment=a[i,j,0],angle=a[i,j,4],
                                   left=b[i,j,0,0],right=b[i,j,0,1],both=b[i,j,1,8],
                                   second=b[i,j,1,11],refuse=b[i,j,1,13],other=b[i,j,1,2]))
    assert len(tests)==20
    ok=compare(work,'seats',tests,True)
    for name,rows in [('lines',lines),('users',users),('ties',silent),('reference',refs),
                      ('check',actions),('shifts',shifts)]:
        table(work,'seats_'+name,rows)
    print(sum(row['cleared'] for row in ok),20)


if __name__=='__main__':
    report(Path(sys.argv[1]))
