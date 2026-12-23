"""P7-C011 gift comparison on uninspected populations. Never discard an empty world."""
from census import *


def criteria(by):
    x,y=totals(by)
    q=x+y
    proposals=256
    n=8*proposals
    peer=by[by.source=='peer'].groupby('key').sum(numeric_only=True)
    a=by[by.source=='adjust'].groupby('key').sum(numeric_only=True)
    # Positive entries are per-world margins above the stated criterion.
    flags={
        'income':(x.qualifying>0)-np.float64(.08),
        'office':(y.qualifying>0)-np.float64(.06),
        'ordering':(q.reverse>0)-np.float64(.06),
        'replicated_order':(q.valid_order>0)-np.float64(.04),
        'rare':.005-q.qualifying/n,
        'source':(peer.qualifying-a.qualifying)/(n/2)-.0001,
        'invalidate':(q.wrong4-.30*q.all4)/n,
        'improve':(q.wrong4+q.missed4-q.wrong32-q.missed32)/n-.00015,
        'larger':(q.valid-.15*q.qualifying)/n,
        'recover':(q.measured-.70*q.at_risk)/proposals,
        'retain':(q.forecast_retains-.34*q.at_risk)/proposals,
        'adapt':(.85*q.at_risk-q.forecast_retains)/proposals,
    }
    count=len(q)
    critical=student.ppf(1-.025/len(flags),count-1)
    rows=[]
    for name,data in flags.items():
        half=critical*np.std(data,ddof=1)/np.sqrt(count)
        avg=np.mean(data)
        rows.append(dict(test=name,worlds=count,mean=avg,low=avg-half,high=avg+half,
                         clear=int(avg-half>0)))
    return pd.DataFrame(rows)


def examples(records):
    if not len(records):
        return []
    ans=[]
    for name in SCORE:
        choose=records[(records.office==name)&(records['diff']==1)&(records.early>EPS)]
        if len(choose):
            ans.append(choose.sort_values(['margin','key','slot','role'],
                                          ascending=[False,True,True,True]).iloc[0])
    return ans


def main(root, stage):
    source=root/'founders'
    if stage=='all':
        handle(KEYS[0],len(KEYS),source,{'flex':CHALLENGE['flex']})
    with np.load(source/'flex.npz') as f:
        assert np.array_equal(f['keys'],KEYS)
        pop=f['cov']
    saved=root/'catalog.npz'
    if stage in ('all','replay'):
        z,b=samples(KEYS,pop,saved)
    else:
        with np.load(saved) as f:
            z,b=f['val'],f['bids']
    by,records=summarize(KEYS,pop,z,b)
    tests=criteria(by)
    display(by,records)
    print(tests.round(6).to_string(index=False))
    for case in examples(records):
        print('Selected',case.office,case.key,case.slot,case.role,
              'new margin',round(case.validation,5))
    destination=HERE/'tables'
    destination.mkdir(exist_ok=True)
    total=by.groupby(['source','office'],as_index=False).sum(numeric_only=True).drop(columns='key')
    for target,frame in [('worlds',by),('events',records),('criteria',tests),('totals',total)]:
        frame.to_csv(destination/(target+'.csv'),index=False,lineterminator='\n',
                     float_format='%.10g')


if __name__=='__main__':
    assert os.environ.get('NUMBA_CACHE_DIR')
    main(Path(sys.argv[1]), sys.argv[2] if len(sys.argv)>2 else 'all')
