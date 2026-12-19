"""Successor menus built from measured Othello gains. P7-C006."""
from support import np, rms, center, Path, table, grade
from syllabus import MAIN
import sys


def reports(root,size,start,n):
    x=[]
    for i in range(start,start+n):
        with np.load(Path(root)/'court'/str(size)/str(i)/'pawn_b.npz') as d:
            z=d['usual_repeat'].astype(float)[:,:,:,MAIN,:].mean(2)
            assert z.shape==(2,3,3,26)
            x.append(z.swapaxes(-1,-2))
    return center(np.stack(x))


def menu(x,norm):
    # Center in the common inventory language. Avoid clipping a promised bid.
    if norm=='money':
        return x*2.0
    if norm=='unit':
        return x/np.maximum(1.e-12,rms(x)[...,None])
    if norm=='floor':
        return x/np.maximum(.04,rms(x)[...,None])
    if norm=='common':
        return x/np.max(rms(x),axis=-1)[...,None,None]
    if norm=='strength':
        u=menu(x,'unit')
        return np.concatenate((u,u*.50,u*.25,u*.125,u[...,:1,:]*0),axis=-2)
    raise KeyError(norm)


def receipt(x,p,rev=0.):
    return (1-p-rev)*x+p*np.roll(x,-1,-1)+rev*np.roll(x,1,-1)


def gain(x,p,rev=0.):
    # Uniform order pairs, fees uniform on +/-4, return in bid units.
    assert np.max(np.ptp(x,axis=-1))<4+1e-10
    y=receipt(x,p,rev)
    d=(y[...,None,:]-x[...,None,:,:])
    err=(d*d).mean(-1)/8
    return np.diagonal(err,axis1=-2,axis2=-1)[...,None]-err


def graph(g,cost=.004,limit=10):
    # Entire successor graph of profitable takeovers.
    near=g>cost
    z=near
    shortest=np.zeros(len(near),int)
    for i in range(2,limit+1):
        z=z@near
        has=np.diagonal(z,axis1=-2,axis2=-1).any(-1)
        shortest[(shortest==0)&has]=i
    return shortest


def elections(g,cost=.004):
    n=g.shape[-1]
    ids=np.arange(n)
    leader=g.argmax(-1)
    return np.where(g.max(-1)>cost,leader,ids)


def obtain(d,j):
    return np.take_along_axis(d,j,axis=-1)


def paths(x,g,k,cost=.004):
    # Every start. Optimal single-term votes over all options, same list forever.
    champ=elections(g,cost)
    x2=rms(x)
    ix=np.broadcast_to(np.arange(k),champ.shape[:-1]+(k,))
    j=ix.copy()
    count=np.zeros_like(ix)
    for _ in range(g.shape[-1]):
        nxt=obtain(champ,j)
        if np.array_equal(nxt,j):
            break
        count+=nxt!=j
        j=nxt
    loop=obtain(champ,j)!=j
    return dict(stationary=(champ[...,:k]==ix).mean(-1),
                infinite=loop.mean(-1),tired=(obtain(x2,j)<.25-1e-6).mean(-1),
                magnitude=obtain(x2,j).mean(-1),steps=count.mean(-1))


def repeat(x,copy,g,p,rev,cost):
    # The original bids are fixed. Would the current judge still gain given
    # new estimates of the same ultimate teaching benefits?
    r=receipt(copy,p,rev)
    alt=(((r[...,None,:]-x[...,None,:,:])**2).mean(-1)/8)
    h=np.diagonal(alt,axis1=-2,axis2=-1)[...,None]-alt
    nextone=elections(g,cost)
    new=elections(gain(copy,p,rev),cost)
    m=x.shape[-2]
    own=np.arange(m)
    buy=nextone[:,:26]!=own[:26]
    tested=np.take_along_axis(h,nextone[...,None],axis=-1)[...,0]
    ok=(tested>cost)&(nextone!=own)
    nextrow=np.broadcast_to(own,nextone.shape).copy()
    for i in range(m):
        nextrow=obtain(nextone,nextrow)
    recurring=nextrow.copy()
    valid=obtain(nextone!=own,recurring)
    low=np.full(valid.shape,np.inf)
    length=np.zeros_like(recurring)
    order=np.zeros_like(tested)
    count=np.zeros_like(tested)
    for i in range(m):
        active=length==0
        low=np.minimum(low,obtain(tested,recurring)-cost)
        order+=np.where(active,obtain(tested,recurring)-cost,0)
        count+=active
        valid&=obtain(ok,recurring)
        recurring=obtain(nextone,recurring)
        length[(recurring==nextrow)&active]=i+1
        if length.min()>0:break
    assert length.min()>0
    def initially(a):return a[:,:26].mean(-1)
    return dict(changed=buy.mean(-1),sustained=initially(ok),
                repeat=initially(nextone==new),mutual=initially(valid),
                duration=initially(length),floor=initially(low),
                recurrent=initially(np.where(length>1,order/count,0)),
                first=(tested[:,:26]-cost*buy).mean(-1))


def compare(raw,held,prob,mode,toll,back=0.):
    tag=menu(raw,mode)
    new=menu(held,mode)
    g=gain(tag,prob,back)
    # Trace from each of the 26 initial prices, including all strength variants
    # as successors only. Graph test is on 26 only.
    out=paths(tag,g,26,toll)
    plane=g[:,:26,:26]
    length=graph(plane,toll,limit=26)
    out.update(pair=1.*(length==2),three=1.*(length==3),long=1.*(length>=4),
               any=1.*(length>0),witness=length)
    out.update(repeat(tag,new,g,prob,back,toll))
    return out


def main(root,first=3600,count=384):
    tests=[]
    rows=[]
    keys=np.arange(first,first+count,4)
    for size in (8,12):
        raw=reports(root,size,first,count).mean(1)
        save={}
        def calc(mode,p,layer=3,k=2,toll=.004,b=0.):
            x=raw[:,layer-1].reshape(-1,2,k,26,3).mean(2)
            z=compare(x[:,0],x[:,1],p,mode,toll,b)
            rows.append(dict(size=size,layer=layer,k=k,mode=mode,p=p,reverse=b,toll=toll,
                             **{k:v.mean() for k,v in z.items()}))
            assert np.max(np.abs(z['stationary']+z['changed']-1))<1e-10
            return z
        for p in (.4,.5,.6,.65):
            for mode in ('unit','floor','money','common','strength'):
                save[mode,p]=calc(mode,p)
        for layer in (1,2):
            calc('unit',.6,layer)
        for k in (1,4,8,count//2):
            calc('unit',.6,k=k)
        for toll in (.001,.012):
            calc('unit',.6,toll=toll)
        sym=calc('unit',.30,b=.30)
        u=save['unit',.6]
        c=save['common',.6]
        f=save['strength',.6]
        def add(tag,x,*flags):
            tests.append((str(size)+'_'+tag,x,*flags))
        add('recur',u['infinite'],'>',.8)
        add('pair',u['pair'],'<',.075,True)
        add('direction',u['infinite']-sym['infinite'],'>',.80)
        add('first',u['sustained'],'>',.85)
        add('payoff',u['first'],'>',.055)
        add('names',u['repeat'],'<',.35)
        add('break',u['infinite']-u['mutual'],'>',.38)
        add('some',u['mutual'],'>',.15)
        add('common',u['infinite']-c['infinite'],'>',.75)
        add('scales',u['infinite']-f['infinite'],'>',.75)
        add('faint',f['magnitude'],'<',.175)
        add('first_more',f['first']-u['first'],'>',.025)
        add('long',save['unit',.5]['long'],'>',.18,True)
        add('few',save['unit',.4]['infinite'],'<',.32)
    table(root,'ring_paths',rows)
    grade(root,'ring_tests',tests,keys)


if __name__=='__main__':main(sys.argv[1],*map(int,sys.argv[2:]))
