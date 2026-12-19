"""Assessment across teacher forks, sign aggregation, samples and menu prices."""
import sys
from pathlib import Path
from itertools import combinations
from lessons import (np,worlds,mix,Task,rms,center,cos,LABELS,start,
                     receipts,evolve,CHECKS,record,money)
from support import grade, table, cka, meanrow
from ferry import disagree

NAMES=['individual','aggregate','squared']


def sources(w,keys,p):
    a,b=np.array(list(combinations(range(3),2))).T
    out={}
    for j,y in enumerate([w.u,mix(keys,w)]):
        z=p['v'][:,j].astype(float)
        t=Task(w,.34,'end')
        row=dict(err=rms(z-y[:,None]).mean(1),
                 pair=disagree(z[:,a],z[:,b],w.idx[:,None]).mean(1),
                 control=np.mean([t.score(v) for v in z.swapaxes(0,1)],0))
        for k in ['a','b']:
            x=p[k][:,j]
            xx=p[k][:,1-j]
            row[k]=cka(x[:,a],x[:,b]).mean(1)
            row[k+'_other']=cka(x,xx).mean(1)
            dx=x[...,32:,:]-x[...,:32,:]
            row[k+'_d']=cka(dx[:,a],dx[:,b]).mean(1)
        out['parent','fitted',34,'true' if not j else 'shuffle',0]=row
    return out


def block(work,j):
    with np.load(work/f'parent{j}.npz') as file:
        parent=dict(file)
    keys=parent['keys']
    w=worlds(keys)
    out=sources(w,keys,parent)
    t0=start(keys,w,(parent['v'][:,0,0].astype(float),parent['v'][:,1,0].astype(float)))
    for rate in (34,45):
        h=rate/100
        t=Task(w,h,'end')
        with np.load(work/f'lesson{rate}_{j}.npz') as file:
            d=dict(file)
        assert np.array_equal(keys,d['keys'])
        assert np.max(abs(t0[:,:5]-d['z0'][0]))<1e-5
        for st in (0,64,512,3072):
            for q,loss in enumerate(NAMES):
                for b,name in enumerate(LABELS[:5]):
                    v=d['z'+str(st)][q,:,b].astype(float)
                    row=record(t,v,w.u)
                    out['neural',loss,rate,name,st]=dict(**row,**money(t,v))
        for n in (0,9,51,201):
            events=receipts(keys,h,n)
            for rule in ([1,0] if n in (0,9,201) else [1]):
                z=evolve(t0,w.idx,w.u,events,CHECKS,rule)
                kind=('median' if rule else 'mean')+str(n)
                for ck in (1,3,5):
                    for b,name in enumerate(LABELS):
                        v=z[:,ck,b]
                        row=record(t,v,w.u)
                        out['tab',kind,rate,name,CHECKS[ck]]=row
    return keys,out


def summarize(work,n=144,batch=24):
    parts=[]
    keys=[]
    for j in range(0,n,batch):
        k,p=block(work,j)
        keys.extend(k)
        parts.append(p)
        print(j,flush=True)
    assert n==len(keys)==len(set(keys))
    rows={}
    tables={}
    for tag in parts[0]:
        panel,kind,h,src,st=tag
        r={field:np.concatenate([p[tag][field] for p in parts]) for field in parts[0][tag]}
        rows[tag]=r
        tables.setdefault(panel,[]).append(meanrow(r,rule=kind,rate=h,teacher=src,steps=st))
    for name,values in tables.items():
        table(work,'lesson_'+name,values)
    return keys,rows


def claims(work,keys,z):
    def fit(src,kind='median0',field='gain',h=34):
        return z['tab',kind,h,src,128][field]
    def net(src,kind='individual',field='gain',h=34,st=3072):
        return z['neural',kind,h,src,st][field]
    def every(kind,field='gain',h=34):
        return np.mean([net(x,kind,field,h) for x in LABELS[:5]],axis=0)
    tests=[
        ('opposite_at_origin',net('small',st=0)-net('opposed',st=0),'>',1.5),
        ('same_at_origin',abs(net('small',st=0)-net('broad',st=0)),'<',.01),
        ('population_inversion',fit('opposed')-fit('small'),'>',.20),
        ('shuffle_catches',fit('shuffle')-fit('small'),'>',.20),
        ('opposite_near',abs(fit('opposed')-fit('broad')),'<',.10),
        ('absolute_shrink',fit('broad','median0','span')-fit('small','median0','span'),'>',.08),
        ('stronger_gate',fit('small',h=45)-fit('small'),'>',.20),
        ('no_mean_inversion',abs(fit('opposed','mean0')-fit('small','mean0')),'<',.01),
        ('escape_zero',fit('zero','median9')-fit('zero','median201'),'>',.25),
        ('more_can_hurt',fit('broad','median9')-fit('broad','median51'),'>',.20),
        ('more_can_help',fit('broad','median201',h=45)-fit('broad','median9',h=45),'>',.05),
        ('no_neural_inversion',net('opposed')-net('small'),'<',.05),
        ('late_individual',every('individual'),'>',.50),
        ('late_individual_price',every('individual','net'),'<',.10),
        ('rescale',every('individual','priced')-every('individual','uncal'),'>',.30),
        ('aggregation_helps',every('aggregate')-every('individual'),'>',.25),
        ('aggregation_helps_prices',every('aggregate','priced')-every('individual','priced'),'>',.25),
        ('squared_rival',every('squared'),'>',.97),
        ('near_squared',abs(every('squared')-every('aggregate')),'<',.02),
        ('interaction',every('individual',h=45)-every('individual'),'>',.20)]
    grade(work,'lesson_tests',tests,keys)


if __name__=='__main__':
    work=Path(sys.argv[1])
    claims(work,*summarize(work))
