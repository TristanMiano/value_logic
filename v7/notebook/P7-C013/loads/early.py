"""One early distinction on external simulated loads. P7-C013 · Codex (GPT-6).
Usage: python early.py PATH/TO/build.zip DEST
"""
import hashlib
import io
import zipfile
import sys
from pathlib import Path
import os
os.environ["OMP_NUM_THREADS"]="1"
os.environ["OPENBLAS_NUM_THREADS"]="1"
import numpy as np
from openpyxl import load_workbook
from sklearn.ensemble import ExtraTreesRegressor
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'ring'))
from first import dump

F=1.60
TARIFF=.00025
SHA='0089fcffc1415e41e2ff63730cca5280efe54fc43d722dfde1b0aaa808e35dc4'

def data(path):
    with zipfile.ZipFile(path) as archive:
        payload=archive.read('ENB2012_data.xlsx')
    assert hashlib.sha256(payload).hexdigest()==SHA
    rows=load_workbook(io.BytesIO(payload),read_only=True,data_only=True).active.values
    header=next(rows)
    print(header[:10])
    a=np.array([r[:10] for r in rows if r[0] is not None],dtype=float)
    assert a.shape==(768,10) and np.isfinite(a).all()
    x,y=a[:,:8],a[:,8:]/50
    print('clipped:',int(((y<0)|(y>F)).sum()))
    return x,np.clip(y,0,F)

def private(x,g=3):
    # A one-dimensional k-means optimum is ordered. Optimize its breaks.
    z=np.sort(x)
    count=np.arange(len(z)+1)
    total=np.r_[0.,np.cumsum(z)]
    square=np.r_[0.,np.cumsum(z**2)]
    size=count[None,:]-count[:,None]
    sse=square[None,:]-square[:,None]-(total[None,:]-total[:,None])**2/np.maximum(1,size)
    sse[size<=0]=np.inf
    best=sse[0]
    for _ in range(g-1):
        best=(best[:,None]+sse).min(0)
    return best[-1]/(2*F*len(z))

def read(pred,c):
    # Compare expected earnings at each supplied score under a uniform
    # offer price. Centers are already clipped to this price band.
    ix=(pred@c.T-(c*c).sum(1)/2).argmax(1)
    return c[ix]

def loss(actual,response,lo=0.,hi=F):
    # Interval-integrated loss divided by the full price range.
    best=np.clip(actual,lo,hi)
    z=np.clip(response,lo,hi)
    return ((actual*(best-z)-(best**2-z**2)/2).mean(0))/F

def learn(x,lo,hi,baseline=None):
    # A price interval reduces the optimization to constrained k-means
    # with centers between lo and hi. Different starts, same data.
    if hi<=lo:return np.full((3,2),lo),0.
    seeds=[]
    if baseline is not None:seeds.append(baseline)
    for direction in ([1,1],[1,0],[0,1],[1,-1]):
        for z in [x,np.clip(x,lo,hi)]:
            order=(z@direction).argsort(kind='stable')
            seeds.append(np.stack([x[a].mean(0) for a in np.array_split(order,3)]))
    seed=np.clip(np.stack(seeds),lo,hi)
    best=(None,np.inf)
    # A fixed seed order resolves equal losses. Compare the starting
    # centers too, so that the clipped common baseline is affordable.
    for c in seed:
        for _ in range(60):
            score=x@c.T-(c*c).sum(1)/2
            ix=score.argmax(1)
            risk=-score[np.arange(len(x)),ix].mean()
            if risk<best[1]-1.e-14:best=(c.copy(),risk)
            counts=np.bincount(ix,minlength=3)
            sums=np.stack([np.bincount(ix,weights=y,minlength=3) for y in x.T],1)
            nxt=np.clip(np.divide(sums,counts[:,None],out=c.copy(),
                                  where=counts[:,None]>0),lo,hi)
            if np.max(abs(nxt-c))<1.e-13:break
            c=nxt
    return best[0],loss(x,read(x,best[0]),lo,hi).sum()

def pair(y):
    base,_=learn(y,0,F)
    best=np.inf
    for cut in np.arange(41)*.04:
        a,low=learn(y,0,cut,base)
        b,high=learn(y,cut,F,base)
        if low+high<best-1.e-13:best=low+high; split=(cut,a,b)
    return base,split

def compare(a,pred,base,split):
    cut,c,d=split
    late=loss(a,read(pred,base))
    early=loss(a,read(pred,c),0,cut)+loss(a,read(pred,d),cut,F)
    return late,early

def assess(task):
    label,j,mask,x,y=task
    rng=138101+j
    model=ExtraTreesRegressor(n_estimators=128,random_state=rng,n_jobs=1)
    model.fit(x[~mask],y[~mask])
    f=model.predict(x[mask])
    train=y[~mask];test=y[mask]
    base,split=pair(train)
    l0,e0=compare(train,train,base,split)
    late,early=compare(test,f,base,split)
    gl,ge=compare(test,test,base,split)
    ideal=np.array([private(z) for z in test.T])
    raw=loss(test,f)
    null=loss(test,train.mean(0)[None])
    vote=l0-e0>TARIFF
    gain=late-early
    agree=vote.all()
    selected=np.where(agree,early+TARIFF,late)
    result=dict(n=mask.sum(),cut=split[0],corr=np.corrcoef(test.T)[0,1])
    for name,v in dict(silent=null,late=late,early=early,private=ideal,
                       forecast=l0-e0,gain=gain,margin=gain-TARIFF,raw=raw,
                       late_full=gl,early_full=ge,after=selected).items():
        for which,a in zip(('heat','cool'),v):result[name+'_'+which]=a
    result.update(vote=int(agree),both=int((gain>TARIFF).all()),
                  harm=int(agree and (gain<TARIFF).any()))
    return [label,j,*x[mask][0,:5],x[mask][0,5]],result

def run(path,dest,workers):
    dest.mkdir(parents=True,exist_ok=True)
    x,y=data(path)
    jobs=[]
    for name,z,n in [('orientation',x[:,5:6],4),('shape',x[:,:5],12)]:
        groups,ix=np.unique(z,axis=0,return_inverse=True)
        assert len(groups)==n
        ix=ix.ravel()
        jobs.extend([(name,len(jobs)+i,ix==i,x,y) for i in range(n)])
    with ProcessPoolExecutor(max_workers=workers) as pool:
        result=list(pool.map(assess,jobs))
    # For shape, first orientation is incidental; vice versa for orientation.
    header=['group','fold','first_x1','first_x2','first_x3','first_x4','first_x5','first_x6']
    dump(dest/'groups.csv',header+list(result[0][1]),[k+list(d.values()) for k,d in result])
    vals=lambda a,k:np.array([(e[k+'_heat']+e[k+'_cool'])/2 for m,e in result if m[0]==a])
    o='orientation';s='shape'
    def combine(name,k):
        selected=[e for m,e in result if m[0]==name]
        return np.average(vals(name,k),weights=[e['n'] for e in selected])
    num=lambda name,k:sum(e[k] for m,e in result if m[0]==name)
    tests=[('fall',1-combine(o,'early')/combine(o,'late'),.2),
           ('bound',combine(o,'private')-combine(o,'early'),0),
           ('pay',num(o,'both'),3),('vote',num(o,'vote'),3),
           ('win',int((vals(s,'gain')>0).sum()),7),
           ('reverse',combine(s,'early')-combine(s,'private'),.00025),
           ('loss',num(s,'harm'),3),
           ('raw',combine(o,'early')-combine(o,'raw'),.00010)]
    dump(dest/'tests.csv',['test','value','minimum','pass'],
         [[k,z,m,int(z>m if k=='bound' else z>=m)] for k,z,m in tests])
    for name in (o,s):
        print(name,[(k,round(combine(name,k),8)) for k in ('silent','late','early','private','raw','early_full','after')])
    print((dest/'tests.csv').read_text())

if __name__=='__main__':
    run(Path(sys.argv[1]),Path(sys.argv[2]),int(sys.argv[3]) if len(sys.argv)>3 else 5)
