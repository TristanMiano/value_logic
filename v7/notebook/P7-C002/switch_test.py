"""Per-pair decision consequences, transfer to an independent contract and frozen tests."""
from pathlib import Path
import sys
import numpy as np
from fresh_switch import NAME, PAIRS, RATES, METHODS, LENGTH, SIZE
from school import save


def assess(block,previous,rate):
    g,t,v,usage,choice,z,gap,sign,fav,full=block.transpose(1,0,2,3)
    s=2*sign-1
    q=1-2*rate
    best=(s*np.array([1,-1])[None,None,:]<0).astype(int)
    mz=lambda a:a.mean((0,2),dtype=float)
    common=lambda a:((a[...,0]==a[...,1])&(a[...,0]<2)).mean(0)
    score=lambda a:mz(2*s*a-a*a)
    clip=z.clip(-1,1)
    # Clip only after combining to test a noise-cancellation alternative.
    blend=np.repeat(z.mean(2,keepdims=True),2,axis=2).clip(-1,1)
    a=(z[...,0]*z[...,1]).mean(0,dtype=float)
    return dict(agree=common(g),actual=common(t),net=mz(v),wrong_offer=mz(choice),
            wrong_use=mz(usage),pref_opt=mz(g==best),active_opt=mz(t==best),
            buy=mz(t<2),both=mz((v>0).all(-1,keepdims=True)),loss=mz(v<0),
            target=score(q*previous),read=score(clip),raw=score(z),
            rates=score(full.clip(-1,1)),shared=score(blend),match=mz(z*s>0),
            rmse=np.sqrt(mz((z-q*previous)**2)),qmean=mz(z*previous),
            inside=mz(abs(z)<2/9),recovered=mz(abs(z)),gap=mz(abs(gap)),
            stay=mz(g==fav),product=a)


def assay(a):
    # Last observed question, orientation, output, rate, pair, goal.
    v=a.reshape(2,2,3,len(RATES),PAIRS,2)
    change=lambda k:(v[:,0,k]-v[:,1,k])/2
    z=change(0)
    return dict(half=z.mean((0,3)),positive=(z>0).mean((0,3)),
                by_rates=change(1).mean((0,3)),left=z[0].mean(-1),
                right=z[1].mean(-1),flip=(v[:,0,2]!=v[:,1,2]).mean((0,3)))


def read(work,out):
    wind={}
    changes={}
    experiment=[]
    phases=[]
    traces=[]
    expected=None
    for name in METHODS:
        with np.load(work/f'process_{NAME}_{name}.npz') as d:
            log=d['log']
            assert np.isfinite(log).all() and np.allclose(d['rates'],RATES)
            assert log.shape==(LENGTH,10,len(RATES),PAIRS,2)
            if expected is None:
                expected=log[:,7].copy()
            assert np.array_equal(expected,log[:,7])
            assert (expected[...,0]==expected[...,1]).all()
            if name.startswith('net-'):
                changes[name]=assay(d['assay'])
        for i,rate in enumerate(RATES):
            if name in changes:
                experiment.append(dict(name=name,rate=rate,
                   **{k:x[i].mean() for k,x in changes[name].items()}))
            for a,b in [(0,1),(0,64),(64,256),(256,768),(768,1280),(1280,1536),(0,1536)]:
                previous=2*log[max(0,a-1):b-1,7,i]-1
                if not a:
                    previous=np.concatenate([np.zeros((1,PAIRS,2)),previous],axis=0)
                vals=assess(log[a:b,:,i],previous,rate)
                if a==1280:
                    wind[name,rate]=vals
                if b==LENGTH:
                    row=dict(name=name,rate=rate,start=a+1,
                             **{k:v.mean() for k,v in vals.items()})
                    row.update(se=vals['net'].std(ddof=1)/np.sqrt(PAIRS),
                               se_read=vals['read'].std(ddof=1)/np.sqrt(PAIRS))
                    phases.append(row)
                traces.append(dict(name=name,rate=rate,start=a+1,end=b,
                       **{k:vals[k].mean() for k in ['net','agree','actual','buy','read','stay']}))
    save(out/'switch_rates.csv',phases)
    save(out/'switch_assay.csv',experiment)
    save(out/'switch_path.csv',traces)
    return wind,changes


def tests(w,a):
    strong=[.1,.9]
    center=[.4,.5,.6]
    net='net-8-full-square'
    small='net-1-full-square'
    pooled='net-8-pooled-square'
    income='net-8-full-income'
    log='net-8-full-log'
    def take(m,r=strong,k='net'):
        rates=r if type(r)==list else [r]
        return np.concatenate([w[m,x][k] for x in rates])
    def test(j,stat,x,t,op='>'):
        good={'>':np.greater,'<':np.less,'<=':np.less_equal,'>=':np.greater_equal}[op]
        value=x.mean()
        # Unequal rate means enter deliberately with equal design weights.
        by=x.reshape(-1,PAIRS)
        se=np.sqrt(by.var(1,ddof=1).sum()/PAIRS)/len(by)
        return dict(test=j,stat=stat,mean=value,margin=t,op=op,
                    met=int(good(value,t)),se=se,pairs=len(x))
    for m in ('known','grid'):
        yield test(1,m+'_center',take(m,center,'agree'),.95,'>=')
        yield test(1,m+'_strong',take(m,strong,'agree'),.05,'<')
    for name,r in [('center',center),('strong',strong)]:
        yield test(1,name+'_grid_loss',take('known',r)-take('grid',r),.0005,'<')
    for r,t,op in [(0,.01,'>='),(.5,0.,'<'),(1,0.,'<')]:
        yield test(2,'linked_'+str(r),take('linked',r)-take('separate',r),t,op)
    yield test(3,'net_center',take(net,center,'agree'),.5,'>=')
    yield test(3,'net_strong',take(net,strong,'agree'),.2,'<=')
    for r in strong:
        yield test(3,'net_'+str(r),take(net,r),.013)
        yield test(5,'small_'+str(r),take(small,r),.013)
    yield test(4,'full_strong',take(net)-take(pooled),.006,'>=')
    def absolute(j,stat,x,t):
        row=test(j,stat,x,t,'<')
        row['op']='abs<'
        row['met']=int(abs(row['mean'])<t)
        return row
    yield absolute(4,'full_center',take(net,center)-take(pooled,center),.001)
    yield absolute(5,'small_vs_8',take(small)-take(net),.002)
    yield test(6,'square_income',take(net)-take(income),.0005,'>=')
    yield absolute(6,'log_square',take(log)-take(net),.001)
    assert (a[pooled]['half']==0).all()
    for r,target,op in [(.1,.35,'>'),(.9,-.35,'<')]:
        yield test(7,'assay_'+str(r),a[net]['half'][RATES.index(r)],target,op)
    read=take(net,strong,'read')
    yield test(8,'read',read,.35)
    yield test(8,'pooled_read',read-take(pooled,strong,'read'),.25,'>=')
    yield test(9,'rate_increase',take(net,strong,'rates')-read,.02,'>=')
    yield test(9,'even',take(net,.5,'read'),-.02,'<=')
    yield test(10,'exploration',take(net)-take(net+'-fixed'),.001,'>=')


if __name__=='__main__':
    work,out=map(Path,sys.argv[1:])
    save(out/'switch_test.csv',tests(*read(work,out)))
