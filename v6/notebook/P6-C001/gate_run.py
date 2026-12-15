"""Fresh comparison on one common scalar price per example."""
import os
for v in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS"):
    os.environ[v]="1"
from dataclasses import replace
from gate import Job, train
from gate_cases import measure
import argparse
import csv


def models(seed):
    for config,kinds,dim,sizes in [
        ("tight",["count","streak","tied"],4,(32,64,24)),
        ("wide",["count","streak"],12,(32,64,24)),
        ("matched",["count"],4,(72,168,56)),
        ("extra",["count"],5,(32,64,24))]:
        jobs=[Job(seed,kind,twin) for kind in kinds
              for twin in ([False] if kind=="tied" else [False,True])]
        a,b,c=sizes
        _,fits=next(train(jobs,dim=dim,encoder=[a],joiner=[b],reader=[c],
                          batch=96,steps=4096,activation="relu"))
        for f in fits:
            yield config,f
            if f.job.kind=="tied":
                yield config,replace(f,job=replace(f.job,twin=True))


def run(seed):
    rows=[]
    for label,f in models(seed):
        params=sum(x.size for t in f.params for x in t)
        r=measure(f)
        if f.job.kind!="tied":
            assert r["directrms"]<1.e-10
        else:
            assert abs(r["directloss"]-.5)<1.e-10
        rows.append(dict(seed=seed,kind=f.job.kind,version=label,twin=int(f.job.twin),params=params,
                         **{k:format(v,".12g") for k,v in r.items()}))
    assert len(rows)==14
    print("finished",seed,flush=True)
    return rows


def main():
    p=argparse.ArgumentParser()
    p.add_argument("out")
    p.add_argument("--start",type=int,default=87001)
    p.add_argument("--n",type=int,default=24)
    p.add_argument("--workers",type=int,default=1)
    a=p.parse_args()
    from multiprocessing import Pool
    with Pool(a.workers) as pool,open(a.out,"x",newline="") as f:
        writer=None
        for batch in pool.imap(run,range(a.start,a.start+a.n)):
            if writer is None:
                writer=csv.DictWriter(f,fieldnames=list(batch[0]),lineterminator="\n")
                writer.writeheader()
            writer.writerows(batch)
            f.flush()


if __name__=="__main__":
    main()
