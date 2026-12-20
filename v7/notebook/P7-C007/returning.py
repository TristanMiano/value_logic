"""Disjoint enrollment, separate improvement histories, common testing."""
from grant import *

LOOK = ('pupil','leader','orphan','orphan_rival','rotate','jumbled','local','rich')


def work(src,dest,classes,ns,ids,key,jobs,tag,pilot):
    tasks = [(src,n,i,key,list(classes),pilot,LOOK) for i in ids for n in ns]
    records,readouts,agents=[],[],[]
    t=time.perf_counter()
    with ProcessPoolExecutor(max_workers=jobs) as pool:
        for i,(a,g,c) in enumerate(pool.map(run_one,tasks)):
            records.extend(a)
            readouts.extend(c)
            agents.append([g[k] for k in classes])
            if not i%6 or i+1==len(tasks):
                print(i+1,len(tasks),round(time.perf_counter()-t,2),flush=True)
    stamp(dest,tag,genes=agents,classes=list(classes),
          **{k:[a[k] for a in records] for k in records[0]})
    stamp(dest,tag+'_pairs',**{k:[a[k] for a in readouts] for k in readouts[0]})
    save_means(dest,tag,records,('size','task','at'))
    save_means(dest,tag+'_pairs',readouts,('size','task','at'))


if __name__=='__main__':
    p = argparse.ArgumentParser()
    p.add_argument('src',type=Path)
    p.add_argument('dest',type=Path)
    p.add_argument('--pilot',action='store_true')
    p.add_argument('--jobs',default=7,type=int)
    p.add_argument('--key',default=8113,type=int)
    a = p.parse_args()
    if a.pilot:
        work(a.src,a.dest,CASES,[12,16],range(6),a.key,a.jobs,'owners0',True)
    else:
        work(a.src,a.dest,CASES,[10,22],range(600,680),a.key,a.jobs,'owners',False)
