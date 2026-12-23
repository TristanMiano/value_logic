"""Lower bound for all blind orders via the first two reports. Codex (GPT-6)."""
from market import *
import csv

def early(n,unit,scale,mask):
    # For a flat fee, rows for the first two purchases, then permanent row 2.
    count=3 if scale==1. else int(np.ceil(np.log(.1*n/FEE)/np.log(scale)))
    rows=count+int(scale>1.)
    m=int(BOUND*unit)
    s=np.arange(-m,m+1)/unit
    opts={k:advice(k,unit,s) for k in 'AM'}
    x=np.zeros((rows,len(s)))
    loss=(W/2)*np.exp(-abs(s))
    cash=(FEE*scale**np.arange(count))[:,None]*np.cosh(s)
    nxt=np.minimum(np.arange(count)+1,rows-1)
    for t in range(n,0,-1):
        tilt,_,_=normal(t,unit)
        a=fftconvolve(x,tilt[None,::-1],mode='same',axes=-1)
        following=x[nxt]
        for k,contrib in opts.items():
            lo=cash.copy()
            for _,i,j,l,r,_ in contrib:
                lo+=np.take(following,i,axis=-1)*l+np.take(following,j,axis=-1)*r
            for idx,letter in enumerate(mask):
                if letter!='?' and k!=letter:
                    lo[idx]=np.inf
            np.minimum(a[:count],lo,out=a[:count])
        x=a+loss
    return x[0,m]

def trial(args):
    n,fee,mask=args
    return n,fee,mask,early(n,200,1 if fee=='fixed' else 1/.49,mask)

def run(dest):
    sizes=(8,128,512)
    fees=('fixed','rising')
    masks=('??','A?','?A','AA','AM')
    bench={}
    with (dest/'careers.csv').open() as f:
        for row in csv.DictReader(f):
            if row['per_unit']=='200' and row['menu']=='AM':
                bench[(int(row['N']),row['fee'])]=float(row['lower']),float(row['actual'])
    jobs=[(n,f,m) for n in sizes for f in fees for m in masks]
    values={}
    with ProcessPoolExecutor(max_workers=5) as q:
        for n,f,m,v in q.map(trial,jobs):
            values.setdefault((n,f),{})[m]=v
    rows=[]
    for (n,f),v in values.items():
        low,hi=bench[(n,f)]
        assert abs(low-v['??'])<1e-8
        best=min(v['AM'],v['AA'])
        assert best+1e-8>=max(v['A?'],v['?A']) and min(v.values())>=low-1e-8
        rows.append([n,f,low,hi,v['A?'],v['?A'],v['AA'],v['AM'],best-hi,
                     int(best-hi>.00101),int(v['?A']-hi>.00101)])
    file=dest/'order.csv'
    dump(file,['n','fee','free_lower','free_actual','Afirst','Asecond','AA','AM',
               'min_gap','test','second_only'],rows)
    print(file.read_text())

if __name__=='__main__':
    run(Path(sys.argv[1]))
