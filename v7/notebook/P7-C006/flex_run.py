"""Train matched cohorts of nonlinear buyers with no predefined internal slots."""
from flex_eval import panels
from support import Path,table,grade,np
from concurrent.futures import ProcessPoolExecutor
import sys


CONDITIONS=[
    ('linear',3,0,False,.36,0.),
    ('smooth',3,48,False,.36,0.),
    ('shift',3,48,True,.36,0.),
    ('reverse',3,48,True,.64,0.),
    ('practice',3,48,True,.36,0.),
    ('tie',3,48,True,.50,0.),
    ('labels',3,48,True,.50,.55),
    ('broad',6,0,False,.36,0.)]


def develop(job):
    folder,seed,r,device=job
    path=folder/(str(seed)+'.csv')
    if not path.is_file():
        data=panels(seed,r,device,CONDITIONS)
        tmp=path.with_suffix('.tmp')
        import csv
        with tmp.open('w',newline='') as f:
            w=csv.DictWriter(f,list(data[0]),lineterminator='\n')
            w.writeheader()
            w.writerows(data)
        tmp.replace(path)
    return path


def main(out,start,n,workers,r,device):
    import pandas as pd
    assert r%2==0
    folder=Path(out)/'buyers'
    folder.mkdir(parents=True,exist_ok=True)
    jobs=[(folder,i,r,device) for i in range(start,start+n)]
    if workers==1:
        results=[develop(j) for j in jobs]
    else:
        assert device=='cpu'
        with ProcessPoolExecutor(max_workers=workers) as pool:
            results=list(pool.map(develop,jobs))
    df=pd.concat([pd.read_csv(j) for j in results])
    assert len(df)==len(CONDITIONS)*n*r*4
    label=['arm','p','rho','steps','sigma']
    paired=df.assign(pair=df.fit//2).drop(columns='fit').groupby(['cohort','pair']+label).mean().reset_index()
    avg=paired.drop(columns=['cohort','pair']).groupby(label,sort=False).mean().reset_index()
    table(out,'flex_runs',avg.to_dict('records'))
    assess(paired,out)


if __name__=='__main__':
    from flex_limits import assess
    main(sys.argv[1],*map(int,sys.argv[2:6]),sys.argv[6])
