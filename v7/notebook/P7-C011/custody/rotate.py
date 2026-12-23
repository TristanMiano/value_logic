"""Randomizing only variation invisible to the entire development environment."""
from hearing import *
from scipy.special import ndtr


def orient(w,s,rng):
    if s.hide>=0:
        result=w.copy()
        flip=rng.random(len(w))<.5
        a=s.hide
        result[flip,0]=w[flip,a]
        result[flip,a]=w[flip,0]
        return result
    u=scale(s)/np.linalg.norm(scale(s))
    h=(w@u)[:,None]*u
    noise=rng.normal(size=w.shape)
    noise-=(noise@u)[:,None]*u
    return h+noise*(np.linalg.norm(w-h,axis=1)/np.linalg.norm(noise,axis=1))[:,None]


def reassign(g,s,rng):
    r=g.copy()
    r[:,:5]=orient(g[:,:5],s,rng)
    for j in range(5,r.shape[1],7):
        r[:,j:j+5]=orient(g[:,j:j+5],s,rng)
    return r


def screen(g,s):
    v=values(g,s)
    b=stats(v,2)
    return v,np.stack([b[k] for k in ('want','undo','picky','bid')],axis=1)


def linear(g,s,variance):
    x=scale(s)
    if s.hide>=0:
        assert s.hide==2
        old=g[:,0]+g[:,2]
        return ndtr((.5*old-.2)/np.sqrt(.5*variance))
    S=g[:,:5]@x
    a=x[2]**2/np.dot(x,x)
    return ndtr((a*S-.2)/(x[2]*np.sqrt(variance*(1.-a))))


def run(f,out,reps=96):
    z=np.load(f)
    rng=np.random.default_rng(172495)
    rows=[]
    for j,(tag,s) in enumerate(arms().items()):
        if tag.split('_',1)[1] not in ('tied','extra','linked'):continue
        g=z['weights'][-1,j].astype(float)
        v,data=screen(g,s)
        keep=[0,31] if s.hide<0 else np.where(BINS[:,2]==BINS[:,0])[0]
        mc=[]
        for h in range(reps):
            q,y=screen(reassign(g,s,rng),s)
            assert np.max(abs(v[:,keep]-q[:,keep]))<1e-10
            mc.append(y)
        rot=np.mean(mc,axis=0)
        for k in range(B):
            sel=slice(k*SIZE,k*SIZE+SIZE)
            for i,name in enumerate(['want','undo','picky','bid']):
                rows.append((tag,name,k,data[sel,i].mean(),rot[sel,i].mean()))
        if not s.neural:
            variance=z['variance'][-1,j,:,0]
            assert np.min(variance)>0
            pr=linear(g,s,variance)
            for k in range(B):
                sel=slice(k*SIZE,k*SIZE+SIZE)
                rows.append((tag,'normal',k,data[sel,0].mean(),pr[sel].mean()))
    x=pd.DataFrame(rows,columns='arm target batch seen expected'.split())
    x['gap']=x.seen-x.expected
    y=x.groupby(['arm','target'])
    t=y.mean().drop(columns=['batch'])
    t['se']=y.gap.sem()
    print(t.round(4).to_string())
    for k,d in [('residuals',x),('rotations',t.reset_index())]:
        d.to_csv(out/(k+'.csv'),index=False,lineterminator='\n',float_format='%.10g')


if __name__=='__main__':
    out=Path(sys.argv[1])
    out.mkdir(exist_ok=True,parents=True)
    run((out if len(sys.argv)>2 else TAB)/'judges.npz',out)
