"""Exploratory lower bounds over longer prefixes after seeing order.csv."""
from order import *
DEPTH=8
N=512
U=200
CUT=.00101

def prefix(mask):
    # Extend the same dynamic calculation with one row per compulsory index
    # and one unrestricted tail row. Limit memory by solving one prefix at a time.
    s=np.arange(-int(BOUND*U),int(BOUND*U)+1)/U
    opts={k:advice(k,U,s) for k in 'AM'}
    x=np.zeros((len(mask)+1,len(s)))
    loss=(W/2)*np.exp(-abs(s))
    fee=FEE*np.cosh(s)
    for t in range(N,0,-1):
        tilt,_,_=normal(t,U)
        a=fftconvolve(x,tilt[None,::-1],mode='same',axes=-1)
        for k,contrib in opts.items():
            idx=np.array([i for i,c in enumerate(mask+'?') if c in (k,'?')])
            future=x[np.minimum(idx+1,len(mask))]
            lo=np.broadcast_to(fee,future.shape).copy()
            for _,i,j,l,r,_ in contrib:
                lo+=np.take(future,i,axis=-1)*l+np.take(future,j,axis=-1)*r
            a[idx]=np.minimum(a[idx],lo)
        x=a+loss
    return x[0,len(s)//2]

def extend(dest):
    with (dest/'order.csv').open() as f:
        p=next(x for x in csv.DictReader(f) if x['n']=='512' and x['fee']=='fixed')
    upper=float(p['free_actual'])
    rows=[]
    parents={'AA':float(p['AA']),'AM':float(p['AM'])}
    with ProcessPoolExecutor(max_workers=4) as pool:
        while True:
            frontier=[key for key,v in parents.items() if v<=upper+CUT and len(key)<DEPTH]
            if not frontier or len(frontier)>8:
                break
            want=[p+c for p in frontier for c in 'AM']
            for key in frontier:
                del parents[key]
            current=dict(zip(want,pool.map(prefix,want)))
            for key,v in current.items():
                rows.append([key,v,v-upper,int(v>upper+CUT)])
            print(current,flush=True)
            parents.update(current)
    dump(dest/'later.csv',['prefix','lower','min_gap','clear'],rows)
    print('Lower envelope',min(parents.values()),'gap',min(parents.values())-upper)
if __name__=='__main__':
    extend(Path(sys.argv[1]))
