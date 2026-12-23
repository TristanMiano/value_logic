"""Scoring the change in the same cohort. World is the unit."""
from change import *
from scipy.stats import t as student

KEYS=tuple(range(917010,917202))
TESTS=[
    ('immediate',-1,-.12), ('future',1,.58),
    ('flip',1,.65),('origin',1,.65),('alone',1,.55),('small',-1,.17),
    ('willing',1,.60),('conflict',1,.70),('annual',1,.00060),
    ('drift',1,.60),('novice',1,.12),('capture',-1,.65),
]


def contrast(w):
    keep,fresh,drift,lone,one=[w[k] for k in MODES]
    last=lambda x,k:x[k][-20:].mean()
    return dict(
        immediate=fresh['q'][0]-keep['q'][0],
        future=last(fresh,'q')-last(keep,'q'),
        flip=last(fresh,'back')-fresh['back'][0],
        origin=last(fresh,'origin'),
        alone=last(lone,'back'),
        small=last(lone,'q'),
        willing=last(fresh,'back')-last(drift,'back'),
        conflict=last(fresh,'split'),
        annual=last(fresh,'renewal'),
        drift=last(drift,'q'),
        novice=last(one,'origin'),capture=last(one,'origin'))


def run():
    hist=[]
    units=[]
    counts={}
    for k in KEYS:
        w=history(k)
        units.append(dict(seed=k,**contrast(w)))
        for name,series in w.items():
            cols=list(series)
            means=np.stack([series[j] for j in cols],axis=1)
            assert np.isfinite(means).all()
            counts.setdefault(name,[]).append(np.vstack([means[list(SAMPLE)],means[-20:].mean(0)]))
    for mode,lines in counts.items():
        for step,y in zip((*SAMPLE,'late'),np.mean(lines,0)):
            hist.append(dict(mode=mode,step=step,**dict(zip(cols,y))))
    n=len(units)
    lim=student.ppf(1-.025/len(TESTS),n-1)
    rows=[]
    for name,s,t in TESTS:
        z=np.array([x[name] for x in units])
        half=z.std(ddof=1)*lim/np.sqrt(n)
        rows.append(dict(test=name,n=n,mean=z.mean(),low=z.mean()-half,high=z.mean()+half,
                    direction='>' if s>0 else '<',target=t,hit=int(s*(z.mean()-t)>half)))
    out=ROOT/'tables'
    out.mkdir(exist_ok=True)
    table(out,'switch_tests',rows)
    table(out,'switch_units',units)
    table(out,'switch_worlds',hist)
    print(sum(z['hit'] for z in rows),len(rows))


if __name__=='__main__':
    run()
