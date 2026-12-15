"""Fresh test on the older buyer facing two previously assembled states."""
from ask_again import (np,Model,NAMES,fit,and_test,retest,shadow)
import csv,argparse,os
from multiprocessing import Pool

def run(seed):
    rows=[]
    for name,w in zip(NAMES,fit(seed,width=4)):
        model=Model(w,name,seed)
        result={}
        for k in (1,2,3):
            for key,v in and_test(model,k).items():
                result[key+str(k)]=v
        if name!="add":
            a=retest(model)
            assert abs(result["pair2"]-a["native"])<1.e-14
            result.update({"b_"+key:v for key,v in a.items()})
            result.update({"w_"+key:v for key,v in shadow(model).items()})
        rows.append(dict(seed=seed,name=name,**{k:format(v,".12g") for k,v in result.items()}))
    print(seed,flush=True)
    return rows

if __name__=="__main__":
    q=argparse.ArgumentParser()
    q.add_argument("output")
    q.add_argument("--start",type=int,default=173301)
    q.add_argument("--n",type=int,default=64)
    q.add_argument("--workers",type=int,default=6)
    a=q.parse_args()
    with open(a.output,"x",newline="") as f,Pool(a.workers) as pool:
        writer=None
        for rows in pool.imap(run,range(a.start,a.start+a.n)):
            if writer is None:
                writer=csv.DictWriter(f,fieldnames=rows[0].keys(),lineterminator="\n")
                writer.writeheader()
            writer.writerows(rows)
            f.flush()
