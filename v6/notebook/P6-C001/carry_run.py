"""Second independent game study. Reader labels come only from older prices."""
import os
for var in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS"):
    os.environ[var]="1"
import argparse,csv
import numpy as np
from game_train import train_cases,outputs,partition,game,LEFT,ROOT,CHILD,CHANGES
from legal import compare
from horizon import price_map
from game_prices import pick,early
from game_run import ROT


def old_fit(h,s,training,a,b):
    design=h[training]-h[training].mean(0)
    t=s[training]-s[training].mean()
    weight=np.linalg.lstsq(design,t,rcond=1.e-9)[0]
    fit=(h[CHILD]-h[training].mean(0))@weight+s[training].mean()
    delta=h[b]-h[a]
    # Estimate the part orthogonal to all earlier differences.
    residual=delta-delta@np.linalg.pinv(design,rcond=1.e-9)@design
    return dict(rmse=np.mean((t-design@weight)**2)**.5,rank=np.linalg.matrix_rank(design,1.e-8),
                outside=np.linalg.norm(residual)/np.maximum(np.linalg.norm(delta),1.e-9),
                ols=fit)


def study(seed):
    train,held=partition(seed)
    old=train&game.continuing&(LEFT==2)
    use=held&CHANGES
    answers=[]
    for n in [8,64]:
        names=["cells","score"] if n==8 else ["cells"]
        _,nets=next(train_cases(seed,names,width=n))
        for name,model in zip(names,nets):
            x,y,z=outputs(model,name)
            s=z[:,0]
            value=compare(seed,model,name)
            value["rotate"]=pick(s[ROT].mean(2))[use].mean()
            value["small"]=pick(price_map(early(x,old,8),s,old,.01)[0][CHILD])[use].mean()
            a,b=CHILD[use].T
            for key,h in [("first",x),("last",y)]:
                out=old_fit(h,s,old,a,b)
                out["ols"]=pick(out["ols"])[use].mean()
                value.update({key+"_"+k:v for k,v in out.items()})
            answers.append(dict(seed=seed,name=name+str(n),
                                **{k:format(x,".12g") for k,x in value.items()}))
    print(seed,flush=True)
    return answers


if __name__=="__main__":
    from multiprocessing import Pool
    p=argparse.ArgumentParser()
    p.add_argument("out")
    p.add_argument("--workers",type=int,default=1)
    p.add_argument("--start",type=int,default=82101)
    p.add_argument("--n",type=int,default=80)
    a=p.parse_args()
    writer=None
    with Pool(a.workers) as pool,open(a.out,"x",newline="") as f:
        for rows in pool.imap(study,range(a.start,a.start+a.n)):
            if writer is None:
                writer=csv.DictWriter(f,fieldnames=rows[0].keys(),lineterminator="\n")
                writer.writeheader()
            writer.writerows(rows)
            f.flush()
