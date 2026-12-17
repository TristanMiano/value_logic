"""Licensed public aggregations for the fixed-attempt replays. See sources.md."""
import hashlib
from pathlib import Path
import subprocess
import sys

import numpy as np
import pandas as pd
from numba import njit

from book import table

CITIES=('oslo','bergen','trondheim')
DURATIONS=(.5,1,2,4,8)
RESERVES=(0,1,2,3,5)
BASE={2025:pd.Timestamp('2025-05-05 04:00:00',tz='UTC'),
      2026:pd.Timestamp('2026-05-04 04:00:00',tz='UTC')}  # 06 local
HOUR=3600*10**9
DAYS=140


def source(work,city,m):
    where=city.removesuffix('26')
    year=2026 if city.endswith('26') else 2025
    assert where in CITIES and 5<=m<=9
    url=f'https://data.urbansharing.com/{where}bysykkel.no/trips/v1/{year}/{m:02}.csv'
    path=work/f'{where}_{year}{m:02}.csv'
    if not path.exists():
        partial=path.with_suffix('.part')
        subprocess.run(['curl','-fsSL','--retry','2',url,'-o',str(partial)],check=True)
        partial.replace(path)
    sha=hashlib.sha256(path.read_bytes()).hexdigest()
    locked=Path(__file__).parent/f'{city}_sources.csv'
    if locked.exists():
        ids=pd.read_csv(locked).set_index('url')['sha256']
        if ids[url]!=sha:
            raise ValueError(f'public data revision {url} {sha}')
    frame=pd.read_csv(path,usecols=['started_at','ended_at','start_station_id','end_station_id'])
    assert not frame.isna().any().any()
    records=[]
    for col,station,q in (('started_at','start_station_id',-1),('ended_at','end_station_id',1)):
        stamp=pd.to_datetime(frame[col],format='ISO8601',utc=True)
        ns=stamp.to_numpy('datetime64[ns]').astype('i8')-BASE[year].value
        ids=frame[station].to_numpy()
        assert np.issubdtype(ids.dtype,np.integer)
        records.append(np.column_stack([ns,ids,np.full_like(ids,q)]))
    assert np.all(records[0][:,0] <= records[1][:,0])
    return np.concatenate(records),dict(url=url,sha256=sha,rows=len(frame),stations=np.unique(
        np.concatenate([z[:,1] for z in records])).size)


@njit(cache=True)
def pool(day,slot,offset,station,step,n,cutoffs,a):
    # +1 return, -1 pickup. Each station starts in the middle, holds 2b+1 units.
    # The lower copy has stock b. Absorption at either boundary is final.
    side=(DAYS,2,n)
    y=np.zeros(side+(len(cutoffs),len(a)),np.int8)
    totals=np.zeros(side+(len(cutoffs),2),np.int32)
    net=np.zeros(side,np.int32)
    for i in range(len(day)):
        d,s,j,t,q=day[i],slot[i],station[i],offset[i],step[i]
        net[d,s,j]+=q
        z=net[d,s,j]
        for h,cut in enumerate(cutoffs):
            if t<cut:
                totals[d,s,j,h,int(q>0)]+=1
                for k in range(len(a)):
                    if y[d,s,j,h,k]==0 and abs(z)>a[k]:
                        y[d,s,j,h,k]=q
    return y,totals


def prepare(work,city):
    raw,manifest=zip(*(source(work,city,m) for m in range(5,10)))
    table(work,city+'_sources',manifest)
    x=np.concatenate(raw)
    t=x[:,0]
    x=x[(t>=0)&(t<DAYS*24*HOUR)&(t%(24*HOUR)<16*HOUR)]
    x=x[np.lexsort((-x[:,2],x[:,1],x[:,0]))]
    ties=(x[1:,:2]==x[:-1,:2]).all(1)
    conflicts=(x[1:,2]!=x[:-1,2])&ties
    t,ids,q=x.T.copy()
    day=t//(24*HOUR)
    slot=t//(8*HOUR)%3
    stations,index=np.unique(ids,return_inverse=True)
    y,totals=pool(day,slot,t%(8*HOUR),index,q,len(stations),
                  (np.array(DURATIONS)*HOUR).astype('i8'),np.array(RESERVES))
    assert totals[:,:,:,-1].sum()==len(t)
    assert np.all((y[:,:,:,:,0]!=0)==(totals.sum(-1)>0))
    assert np.all((y[:,:,:,:-1]==0)|(y[:,:,:,:-1]==y[:,:,:,1:]))
    np.savez_compressed(work/f'{city}_river.npz',y=y,totals=totals)
    row=dict(city=city,trips=sum(m['rows'] for m in manifest),events=len(t),ties=ties.sum(),
             conflicts=conflicts.sum(),stations=len(stations))
    print(row,flush=True)
    return row


if __name__=='__main__':
    root=Path(sys.argv[1])
    for c in sys.argv[2:]:
        out=prepare(root,c)
        table(root,c+'_events',[out])
