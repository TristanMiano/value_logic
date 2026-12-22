"""Prospective tests for the school, private design and the price of switching."""
from self import *


def reports(out,keys,w,m,mixed,chunk=32):
    stem=f'desk_{w}_{m}_{int(mixed)}'
    dest=Path(out)/'banks'
    dest.mkdir(parents=True,exist_ok=True)
    by={}
    for i in range(0,len(keys),chunk):
        for step,d,*parts in learn(keys[i:i+chunk],w,m,mixed,epochs=(256,1024)):
            by.setdefault((step,d),[]).append(tuple(parts))
    for (step,d),data in by.items():
        g,b,e,j=(np.concatenate(v) for v in zip(*data))
        np.savez(dest/f'{stem}_{step}_{d}.npz',G=g,b=b,e=e,j=j,keys=keys)


def load(out,w=64,m=48,mixed=False,step=1024,d=1):
    return np.load(Path(out)/'banks'/f'desk_{w}_{m}_{int(mixed)}_{step}_{d}.npz')


def meanstats(z):
    return {name:np.mean(v) for name,v in z.items()}


def evaluate(out,keys):
    deskrows=[]
    school=[]
    events={}
    full=None
    for w,m,mix in [(8,48,0),(64,48,0),(128,48,0),(64,4,0),(64,48,1)]:
        for step in [256,1024]:
            for d in [0,1]:
                data=load(out,w,m,mix,step,d)
                assert np.array_equal(keys,data['keys'])
                g,b=data['G'],data['b']
                an=normalize(g)
                corr=an[...,0,1]*np.array([1.,-1.])
                magn=(g[...,1,1]/g[...,0,0])**.5
                cfg=dict(w=w,m=m,mixed=mix,step=step,depth=d+1)
                deskrows.append(dict(**cfg,old_rms=data['e'].mean(),extra=data['j'].mean(),
                     startx=np.abs(b[...,0]-.90).mean(),starty=np.abs(b[...,1]).mean(),
                     startboth=(np.abs(b[...,1])<=.04).all(1).mean(),
                     xycorr=corr.mean(),weak=(corr<.5).mean(),low=np.quantile(corr,.1),
                     high=np.quantile(corr,.9),scale=magn.mean(),
                     extreme=((magn>1.3)|(magn<1/1.3)).mean()))
                anchor=np.broadcast_to(np.array([.9,0.]),b.shape)
                settings=[('raw',g,b)]
                if d==1 and step==1024 and m==48 and not mix:
                    settings.append(('exact',g,anchor))
                    if w==64:
                        settings.extend([('normal',an,b),('both',an,anchor)])
                        full=g,b
                for name,gram,initial in settings:
                    for row in observe(gram,initial,P):
                        z=stats(row)
                        acq=z['costly']&(np.abs(initial[:,:,1])<=.04).all(1)
                        z.update(acquire=acq,positive=acq&(row['y'][:,0]>.0),
                           negative=acq&(row['y'][:,0]<.0),
                           paid=z['minimum']>.0005,
                           rawsign=(row['y'][:,0]>0).astype(int)+(row['y'][:,1]>0).astype(int),
                           over=(np.maximum(np.abs(row['y']),np.abs(row['x']))>1).any(1))
                        events[w,m,mix,step,d,name,row['name']]=z
                        school.append(dict(**cfg,setup=name,rule=row['name'],**meanstats(z)))
    table(out,'desks',deskrows)
    table(out,'education',school)
    def read(field,rule='floor',w=64,m=48,mix=0,d=1,name='raw'):
        return events[w,m,mix,1024,d,name,rule][field].astype(float)
    def ac(*args,**kwargs):
        return read('acquire',*args,**kwargs)
    tests=[
        ('floor',ac(),'>',.65,True),
        ('mean',ac('mean'),'<',.06,True),
        ('open',ac('open'),'<',.06,True),
        ('mixed',ac(mix=1),'<',.06,True),
        ('both_gain',read('paid'),'>',.70,True),
        ('depth',ac()-ac(d=0),'>',.45),
        ('tasks',ac()-ac(m=4),'>',.45),
        ('capacity',ac(w=128)-ac(w=8),'>',.15),
        ('capacity_fixed',ac(w=128,name='exact')-ac(w=8,name='exact'),'>',.10),
        ('theory',ac(name='both'),'>',.65,True),
        ('cost_of_floor',read('net','open')-read('net'),'>',.002),
        ('direction_pos',read('positive'),'>',.20,True),
        ('direction_neg',read('negative'),'>',.20,True)]
    g,b=full
    resolution=[]
    for size in [512,2048,8192]:
        r=observe(g,b,P,size)[0]
        z=stats(r)
        event=z['costly']&(np.abs(b[:,:,1])<=.04).all(1)
        resolution.append(dict(grid=size,n=len(b),number=event.sum(),minimum=z['minimum'].mean(),
             compared=(event!=ac()).sum(),**{f'abs_{j}':np.abs(r['y'][:,j]).mean() for j in range(2)}))
        if size==2048:
            floor=r
    table(out,'resolution',resolution)
    detail=[]
    for i,k in enumerate(keys):
        for j in range(2):
            detail.append(dict(seed=k,side=j,xx=g[i,j,0,0],xy=g[i,j,0,1],yy=g[i,j,1,1],
                x=b[i,j,0],y=b[i,j,1],angle=floor['angle'][i],post_x=floor['x'][i,j],
                post_y=floor['y'][i,j],gain=floor['gain'][i,j]))
    table(out,'primary',detail)
    return tests,g,b,floor['angle'][:,None]


def pricing(out,keys,g,b,sch,tests):
    methods=[]
    controls={}
    log=[]
    def fixed(name,angle):
        h=ask(g,b,angle)
        loss=regret(h)
        controls[name]=loss
        methods.append(dict(name=name,loss=loss.mean(),x=np.abs(h[...,0]-.5).mean(),
           y=np.abs(h[...,1]).mean(),qualified=(np.abs(h-[.5,0.])<.04).all(-1).mean(),
           agrees=((np.abs(h[...,1])>.08).all(1)&(h[...,1].prod(1)>0)).mean()))
    fixed('public',sch)
    fixed('standard',np.arctan([[-.67,.67]]))
    fixed('cents',calibrate(g,b,.01))
    fixed('nickels',calibrate(g,b,.05))
    fixed('exact',calibrate(g,b,0))
    records={}
    searches=[]
    for n in (16,64,512):
        for mode,paired in [('local',True),('local',False),('independent',True),('sweep',True)]:
            tick=time.perf_counter()
            a,start,sample=choose(keys,g,b,sch,n,paired,mode)
            label=f'{mode}_{n}_'+('pairs' if paired else 'apart')
            fixed(label,a)
            if mode=='local' and paired and n==512:
                fixed('start',start)
                fixed('exchange',a[:,::-1])
                fixed('opposite',-a)
            for extra in (.002,.014):
                z=offers(g,b,sch,a,sample,extra)
                records[n,paired,mode,extra]=z
                searches.append(dict(n=n,views=n*72,mode=mode,paired=int(paired),extra=extra,
                       **meanstats({k:v for k,v in z.items() if k!='plan'})))
                if mode=='local' and paired and n==512:
                    for i,k in enumerate(keys):
                        for j in range(2):
                            log.append(dict(seed=k,side=j,extra=extra,question=a[i,j],
                                 pay0=sample[i,j,0],pay1=sample[i,j,1],pay2=sample[i,j,2],
                                 chosen=z['plan'][i,j],saving=z['saving'][i,j]))
            print(n,mode,paired,round(time.perf_counter()-tick,2),flush=True)
    table(out,'search',searches)
    table(out,'execution',methods)
    table(out,'personal',log)
    def val(name,n=512,paired=True,mode='local',extra=.002):
        z=records[n,paired,mode,extra][name].astype(float)
        return z.mean(1) if z.ndim==2 else z
    def cost(name):
        return controls[name].mean(1)
    tests.extend([
        ('take',val('abandon'),'>',.55),
        ('remain',val('agreed'),'<',.20,True),
        ('cash',val('saving'),'>',.003),
        ('matching',val('saving')-val('saving',paired=False),'>',.002),
        ('practice',val('cleared')-val('cleared',16),'>',.20),
        ('price',val('agreed',extra=.014)-val('agreed'),'>',.45),
        ('exchange',cost('exchange')-val('learned'),'>',.006),
        ('access',cost('cents'),'<',.00045),
        ('efficiency',val('learned')-cost('cents'),'>',.00075),
        ('coverage',val('learned')-val('learned',mode='sweep'),'>',.0005)])
    grade(out,'academy',tests,keys)


if __name__=='__main__':
    out=Path(sys.argv[1])
    keys=np.arange(83200,83200+int(sys.argv[2]))
    if 'pilot' in sys.argv:
        keys=keys-83200
    if 'score' not in sys.argv:
        for args in [(64,48,0),(8,48,0),(128,48,0),(64,4,0),(64,48,1)]:
            print('train',args,flush=True)
            reports(out,keys,*args)
    checks,g,b,sch=evaluate(out,keys)
    pricing(out,keys,g,b,sch,checks)
