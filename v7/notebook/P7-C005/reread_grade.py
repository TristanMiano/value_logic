"""Separate pupils, same instructional question, matched outcomes."""
from pathlib import Path
from collections import defaultdict
import sys
import numpy as np
from reread import CASES,SCHEDULES
from banks import path,inspect,JOBS
from book import grade,interval,table

KEYS=tuple(range(401,481))


def main(work):
    geometry=[]
    students=[]
    tests=[]
    out=defaultdict(list)
    for i in KEYS:
        out['inputs'].append(inspect(work,12,i))
        with np.load(path(work,12,i)/'reread.npz') as f:
            assert tuple(map(tuple,f['conditions']))==CASES
            geometry.append(f['geometry'])
            students.append(f['students'])
    # block, layer, metric, case
    g=np.stack(geometry).astype(float)
    # block, layer, readout, agreement/utility A/utility B, case, task
    z=np.stack(students).astype(float)
    assert z.shape==(80,3,4,3,7,26)
    for j,(form,teacher) in enumerate(CASES):
        for k,rule in enumerate(SCHEDULES):
            same=z[:,:,k,0,j]
            mains=z[:,:,k,1:,j].mean(2)
            passes=(g[:,:,:,j].min(2)>=.75)&(same.mean(2)>=.8)
            label=dict(form=form,teacher=teacher,rule=rule)
            all3=passes.all(1)
            iv=interval(all3,len(CASES)*len(SCHEDULES),True)
            out['pass'].append(dict(**label,count=int(all3.sum()),**iv,qualified=int(iv['lower']>.8)))
            for layer in range(3):
                sample=same[:,layer]
                game=mains[:,layer]
                diff=np.abs(z[:,layer,k,1,j]-z[:,layer,k,2,j])
                item=dict(**label,layer=layer+1)
                out['layer'].append(dict(**item,passed=passes[:,layer].mean(),
                    position=g[:,layer,0,j].mean(),move=g[:,layer,1,j].mean(),agreement=sample.mean(),
                    value=game.mean(),gap=diff.mean(),minimum=sample.mean(0).min(),
                    worst=sample.min(1).mean()))
                for legend,name in enumerate(JOBS):
                    out['tasks'].append(dict(**item,job=name,agreement=sample[:,legend].mean(),
                                             value=game[:,legend].mean(),gap=diff[:,legend].mean()))
        if teacher=='corner' and form!='usual':
            match=z[:,0,:,0,j].mean(-1)
            utility=z[:,0,:,1:,j].mean((2,3))
            def add(key,v,h):
                tests.append((form+'_'+key,v,'>',h))
            add('agreement',match[:,1]-match[:,0],.03)
            add('value',utility[:,1]-utility[:,0],0.)
            add('more',match[:,3]-match[:,2],.03)
            add('close',utility[:,3]-utility[:,1],-.015)
            add('overall',match[:,3]-match[:,0],0.)
            add('worst',z[:,0,3,0,j].min(-1),.70)
    grade(work,'pupil_tests',tests,KEYS)
    for k,records in out.items():
        table(work,'pupil_'+k,records)


if __name__=='__main__':
    main(Path(sys.argv[1]))
