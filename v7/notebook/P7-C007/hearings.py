"""Selection over one and two school rules, with unordered jobs."""
import argparse
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import time
import numpy as np
from inquire import (school_data,expectations,pick,law,benchmark,solve,LAWS)
from support import save_means,stamp

WIDTHS = [1,4,16,64,256,1024]


def pilot_or_fresh(src,n,i,key,pilot,kind,skill):
    data=school_data(src,n,i,key,pilot,kind,skill=skill)
    menus,t,z,pred,rules=data
    widths=WIDTHS if kind=='old' and skill=='lead' else [64]
    # Extra engineered rules never enter the search.
    start=0 if skill=='lead' else 2
    direct=rules[start:start+2].copy()
    crafted=np.stack([direct.sum(0),direct[0]-direct[1]])
    rules=np.vstack([rules,crafted])
    panels=[expectations(rules,g,widths) for g in (menus[:2] if pilot else menus)]
    rows=[]
    for j,width in enumerate(widths):
        a = panels[0][j]
        for tag in (LAWS if width==64 else ['both']):
            p=law(tag)
            one,two=pick(a[:-2],p,t)
            options=dict(one=one,two=two)
            if tag=='both':
                options.update(twice=np.repeat(one,2),
                               game=np.array([start,start+1]),chance=np.array([12,13]),
                               school=pick(a,p,t,limit=12)[1])
                if kind=='old':
                    options['designed']=np.array([len(a)-2,len(a)-1])
                options['separate']=np.concatenate(
                    [pick(a[:-2],law(axis),t)[0] for axis in ('power','goal')])
            targets = [tag]
            if width==64 and tag!='both':
                targets.append('both')
                if tag in ('aligned','together'):
                    targets.append('clash')
                if tag in ('apart','clash'):
                    targets.append('aligned')
            for target in targets:
                q=law(target)
                gaps=benchmark(z,q)
                for action,ids in options.items():
                    for pool in range(1,len(panels)):
                        b=panels[pool][j]
                        result=solve(a,b,ids,t,z,pred,p,q)
                        rows.append(dict(size=n,seed=i,kind=kind,skill=skill,width=width,
                                         history=tag,target=target,action=action,pool=pool,
                                         **result,**gaps))
    return rows


def trial(job):
    src,n,i,key,pilot=job
    results=[]
    for kind,skill in [('old','lead'),('now','lead'),('old','border')]:
        results+=pilot_or_fresh(src,n,i,key,pilot,kind,skill)
    return results


def collect(src,dest,jobs=4,pilot=False,key=11917):
    name='hearings0' if pilot else 'hearings'
    sizes,indices=([12,16],range(6)) if pilot else ([8,24],range(700,764))
    tasks=[(src,n,i,key,pilot) for i in indices for n in sizes]
    pay=[]
    t=time.perf_counter()
    with ProcessPoolExecutor(max_workers=jobs) as pool:
        for k,rows in enumerate(pool.map(trial,tasks)):
            pay+=rows
            if k%8==0 or k+1==len(tasks):
                print(k+1,len(tasks),round(time.perf_counter()-t,2),flush=True)
    stamp(dest,name,**{k:[r[k] for r in pay] for k in pay[0]})
    save_means(dest,name,pay,('size','kind','skill','width','history','target','action','pool'))


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('src',type=Path)
    p.add_argument('dest',type=Path)
    p.add_argument('--jobs',default=5,type=int)
    p.add_argument('--pilot',action='store_true')
    a=p.parse_args()
    collect(a.src,a.dest,a.jobs,a.pilot)
