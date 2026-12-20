"""Exploratory access controls. Apply simpler tests to the same badge histories."""
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from orient import pairs,scores,reverse
from clinic import observe,act
from river import law
from badges import protocol
from support import child,save_means,table


def pca(z,labels):
    # No orders or pair matching. Assume two equal-sized classes.
    x=z-z.mean(0)
    left=np.linalg.svd(x,full_matrices=False)[0][:,0]
    n=len(x)
    one=left>np.median(left)
    match=np.mean(one==labels)
    return max(match,1-match)


def recovered(z,order,labels,rng):
    q,g=pairs(z,order,rng)
    truth=1.-2*labels[g[:,0]]
    v=np.linalg.svd(q,full_matrices=False)[0][:,0]
    single=float(reverse(v)==reverse(truth))
    joint,one=scores(q)
    return dict(spectrum=single,
                factor=int(int(np.argmax(joint))==reverse(truth)),
                alone=int(int(np.argmax(one))==reverse(truth)),
                spread=joint.max()-joint.min())


def job(path):
    task,head,width,block,step=path.stem.split('_')
    params=dict(np.load(path))
    rows=[]
    _,order,b=law(4,'free')
    for lane in range(len(params['input'])):
        net={k:v[lane].astype(float) for k,v in params.items()}
        seed=child(int(block),lane,42)
        key,perm,hold=protocol(seed)
        h=observe(net,key[:,None])
        logits=act(net,head,h)
        y=b[perm,0] if task.startswith('other') else b[:,0]
        rng=np.random.default_rng([seed,818])
        row=dict(task=task,head=head,step=int(step),block=int(block),lane=lane)
        for tag,z in [('hidden',h),('units',h/h.std(0).clip(min=1e-8)),('logit',logits)]:
            row[tag+'_pca']=pca(z,y)
            row[tag+'_exact']=int(row[tag+'_pca']==1)
            row.update({tag+'_'+a:v for a,v in recovered(z,order,y,rng).items()})
        rows.append(row)
    return rows


def main(base,heads,workers=8):
    files=sorted(p for p in (base/'scratch').glob('*_1500.npz') if
                 p.name.split('_')[0] in heads)
    with ProcessPoolExecutor(workers) as pool:
        rows=sum(list(pool.map(job,files)),[])
    table(base/'scratch','visibility_raw',rows)
    save_means(base,'visibility',rows,['task','head','step'],omit=['block','lane'])


if __name__=='__main__':
    import sys
    main(Path(sys.argv[1]),sys.argv[2:])
