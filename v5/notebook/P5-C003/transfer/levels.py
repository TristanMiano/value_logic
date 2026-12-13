"""Independent transfer interventions specified in ../levels_plan.md."""
import os
for key in ("OMP_NUM_THREADS","MKL_NUM_THREADS","OPENBLAS_NUM_THREADS"):
    os.environ[key]="1"
from pathlib import Path
from time import perf_counter
import argparse
import csv
from run import submit,problem,write
from panel import CHOICES,C
from trial import Exam,features,fitnet,teachers,argbest,CONTROLS
from prizes import NAMES,EXAM,signed,unit
import numpy as np

MODES=("first128","first32","first512","strong128","last128")
START,STOP=200,232
VARIANTS=("WW","WP","PW","PP","Wperm","Pperm","Wzero","Pzero","meanW","meanP")
POSITION={"lines":4,"connect":4,"count":4,"gravity":12}


def selected(g):
    pay,labels=teachers(g)
    with CHOICES.open(encoding="utf-8",newline="") as f:
        row,=[r for r in csv.DictReader(f) if r["game"]==g.name and r["test"]=="seven"]
    j=int(row["id"])-C
    assert labels[j]==row["name"] and j>=0
    return pay[:,[0,j]]


def shifts(g,block):
    # Means in current decision maker's units. No hidden exam goals.
    q=g.solve(selected(g))[0]
    rows=g.offset[:-1]
    m=np.add.reduceat(q,rows,axis=0)/g.num[:,None]
    d=q-m[g.S]
    pp=m.copy()
    rng=np.random.default_rng([53173,block,NAMES.index(g.name)])
    train,test=g.parts(block)
    for part in (train,test):
        keep=np.intersect1d(g.nonempty,part)
        for sign in np.unique(g.side):
            ids=keep[g.side[keep]==sign]
            pp[ids]=m[rng.permutation(ids)]
    source=np.array([0,0,1,1,0,1,0,1,0,1])
    mean=np.column_stack((m,m,pp,np.zeros_like(m),m))
    mean[g.initial]=m[g.initial][:,source]
    target=d[:,source]+mean[g.S]
    target[:,-2:]=m[g.S]
    # Potential in first-seat units for all eight replacements.
    potential=(mean[:,:8]-m[:,source[:8]])*g.side[:,None]
    assert np.allclose(target[:,:8],q[:,source[:8]]+g.mult*potential[g.S],atol=1e-13,rtol=0)
    assert np.allclose(target[:,[0,3]],q,atol=1e-13,rtol=0)
    assert np.all(potential[g.initial]==0)
    return selected(g)[:,source],target,potential


def target_data(g,block):
    pay,labels,_=shifts(g,block)
    tags=list(VARIANTS)
    if g.name in POSITION:
        arr=g.cells
        if g.name=="gravity":
            arr=np.column_stack((arr,g.cells[:,5]+g.cells[:,6]))
        values=signed(np.tanh(unit(arr)))
        # Check agreement with the center axis in the original competition.
        old,names=teachers(g)
        assert np.allclose(values[:,2*POSITION[g.name]],old[:,names.index("center+")])
        terminal=values
        labels=np.column_stack((labels,g.solve(terminal)[0]))
        pay=np.column_stack((pay,terminal))
        tags.extend(f"s{i}{a}" for i in range(arr.shape[1]) for a in "+-")
    return np.repeat(pay,2,axis=1),np.repeat(labels,2,axis=1),tags


def confirm(g,b):
    # Verify those shaped Q values against an independent, physical-turn recursion.
    pay,target,phi=shifts(g,b)
    spec=g.spec
    pots={s:phi[i] for i,s in enumerate(g.states)}
    pots.update({s:np.zeros(8) for s in g.end})
    worst=0.
    for sign in np.unique(g.side):
        values=dict(zip(g.end,pay[:,:8]))
        for s in reversed(g.states):
            qs=[]
            for a,opts in spec.moves(s):
                v=sum(p*(values[u]+pots[s]-pots[u]) for u,p in opts)
                qs.append(v)
                if spec.side(s)==sign:
                    ix=g.row[g.index[s],a]
                    worst=max(worst,np.max(np.abs(target[ix,:8]-sign*v)))
            if spec.side(s)==sign:
                values[s]=sign*np.max(sign*np.array(qs),axis=0)
            else:
                values[s]=np.mean(qs,axis=0)
    assert worst<1.e-12
    return worst


def measure(exam,Z,last=None):
    out=[]
    for z,n,reg in [(Z,128,.01),(Z,32,.01),(Z,512,.01),(Z,128,.1)]:
        cash=exam.run(z,n,reg)[0]
        out.append(cash.reshape(len(EXAM),-1).mean(1))
    if last is None:
        out.append(out[0])
    else:
        cash=exam.run(last)[0]
        out.append(cash.reshape(len(EXAM),-1).mean(1))
    return out


def location(folder,name,b):
    return Path(folder)/(f"i{b:03d}.{name}.npz")


def compute(folder,name,b):
    start=perf_counter()
    g=problem(name)
    exam=Exam(g,b,k=12)
    assert len(exam.train)>=512
    paid,targets,tags=target_data(g,b)
    assert len(tags)==len(VARIANTS) or g.name in POSITION
    grades=[]
    angles=[]
    for z in features(g,b):
        grades.append(measure(exam,z))
        angles.append(exam.forecast(z)[1])
    actual=[]
    for sl,F,L,net,_ in fitnet(g.raw,g.scatter(targets),g.legal,exam.train,b,chunk=16):
        pred=net.transpose(1,2,0)[g.legal]
        achieved=g.evaluate(paid[:,sl],argbest(pred,g.offset),exam.test)
        actual.extend(achieved)
        for z,v in zip(F,L):
            grades.append(measure(exam,z,v))
            angles.append(exam.forecast(z)[1])
    # Grade own play against each original prize, never counting the potential.
    # Mean-only controls are graded descriptively on the corresponding original.
    maximum=g.evaluate(paid,argbest(g.solve(paid)[0],g.offset),exam.test)
    base=(exam.test_w*g.side)@g.solve(paid,True)[1]
    own=(np.array(actual)-base)/(maximum-base)
    assert np.all(np.isfinite(own)) and np.max(own)<=1+1.e-9
    data=dict(grades=np.array(grades),angles=np.array(angles),own=own,
              cash=np.array(actual),best=maximum,random=base,tags=np.array(tags))
    write(location(folder,name,b),data)
    return round(perf_counter()-start,2)


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("folder",type=Path)
    p.add_argument("--workers",type=int,default=1)
    p.add_argument("--verify",action="store_true")
    args=p.parse_args()
    if args.verify:
        for name in NAMES:
            g=problem(name)
            print(name,min(len(g.parts(b)[0]) for b in range(START,STOP)),
                  confirm(g,201),target_data(g,201)[1].shape)
    else:
        jobs=[(g,b) for b in range(START,STOP) for g in NAMES]
        submit(compute,args.folder,args.workers,jobs,location)
