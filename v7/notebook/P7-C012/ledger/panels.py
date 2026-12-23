"""Batches of opposed administrative labels on the same material consequences."""
import argparse
import csv
import json
from scipy.stats import t as student
from probe import *

ROOT=Path(__file__).resolve().parent
START=1792200
M=24
K=28


def linears():
    for center in ('zero','one','old'):
        for role in COLS:
            yield f'l{center}_{role}',Setup(center=center,role=role)
    for role in COLS:
        yield f'reveal_{role}',Setup(compare='both',role=role)
    yield 'transport',Setup(compare='transport')
    yield 'early',Setup(baseline=True)
    yield 'pole',Setup(basis='pole')


def networks():
    for depth in (1,2):
        d=str(depth)
        f=Fit(width=32,layers=depth,tickets=1.,tune=.08,
              steps=2700,pre=360,batch=64)
        yield 'practice'+d,Setup(),f
        yield 'short'+d,Setup(),replace(f,steps=960)
        yield 'wide'+d,Setup(),replace(f,width=96,steps=960)
        yield 'plain'+d,Setup(),replace(f,tickets=0.)
        yield 'headstart'+d,Setup(),replace(f,warm=True)
        yield 'advance'+d,Setup(),replace(f,advance=True)
        yield 'open'+d,Setup(compare='both'),f
        yield 'zero'+d,Setup(center='zero'),f
        yield 'raw'+d,Setup(basis='raw'),f
    for center in ('one','zero'):
        for comp in ('regular','both'):
            yield 'lamp'+center+comp,Setup(center=center,role='lamp',compare=comp),replace(f,layers=1)
    for role in ('added','cargo','promise','season','personal','lever','credit'):
        for comp in ('regular','both'):
            yield role+comp,Setup(role=role,compare=comp),replace(f,layers=1)


def save(root,k,what):
    w=World(START+k,M)
    out={}
    if what=='fit':
        for name,q in linears():
            b,z=one(w,q)
            out[name]=z
            if q.role=='added' and q.compare=='regular':
                twin=b.theta.copy()
            if q.role=='cargo' and q.compare=='regular':
                assert np.array_equal(b.theta,twin)
            if name=='lzero_none':
                base=b.theta.copy()
            if name=='transport':
                assert np.max(abs(base-b.theta))>.5
                coord=b.theta.copy()
                coord[:,1:N+1]-=b.theta[:,N+1:J]
                assert np.allclose(coord,base,atol=1e-10,rtol=0)
    else:
        for name,q,f in networks():
            b,z=evaluate(w,q,f)
            out[name]=z
            if name=='addedregular':
                twin=[p.detach().clone() for p in b.params]
            if name=='cargoregular':
                # Contrasts on fixed outcomes also agree bit for bit.
                for t1,t2 in zip(twin,b.params):
                    assert t.equal(t1,t2)
            print(k,name,flush=True)
    with (root/f'{what}{k}.json').open('w',encoding='utf8') as file:
        json.dump(out,file,allow_nan=False)


def write(path,rows):
    keys=list(dict.fromkeys(k for row in rows for k in row))
    with path.open('w',encoding='utf8',newline='') as f:
        w=csv.DictWriter(f,keys,lineterminator='\n')
        w.writeheader()
        w.writerows({k:'%.9g'%v if isinstance(v,(float,np.floating)) else v for k,v in row.items()}
                    for row in rows)


def contrasts(t):
    def pair(sig,key):
        return (t[sig+'1'][key]+t[sig+'2'][key])/2
    simple=['none','lamp','personal','credit','lever','promise','season','added','cargo']
    wide=np.mean([t[x+'both']['correct'] for x in simple[2:]])
    regular=np.mean([t[x+'regular']['correct'] for x in simple[2:]])
    return dict(
      one=(t['practice1']['strong'],.70),
      two=(t['practice2']['strong'],.46),
      depth=(t['practice1']['strong']-t['practice2']['strong'],.07),
      longer=(pair('practice','strong')-pair('short','strong'),.37),
      limited=(pair('short','pass_all')-pair('short','stable'),.38),
      wagers=(pair('practice','strong')-pair('plain','strong'),.56),
      physical=(pair('practice','high')-pair('open','high'),.62),
      early=(pair('practice','high')-pair('headstart','high'),.60),
      timing=(pair('practice','high')-pair('advance','high'),.50),
      center=(pair('practice','high')-pair('zero','high'),.64),
      common=(pair('practice','strong')-pair('practice','pay'),.46),
      raw=(pair('practice','act')-pair('raw','act'),.49),
      real=(t['lamponeboth']['classic'],.68),
      miss=(t['lampzeroregular']['refuse'],.60),
      paired=(t['lampzeroboth']['high']-t['lampzeroregular']['high'],.75),
      recover=(wide-regular,.31),
      shared=(t['addedregular']['high'],.86),
      different=(t['addedboth']['high']-t['cargoboth']['high'],.69))


def aggregate(root):
    data=[]
    for k in range(K):
        def item(name):
            return json.loads((root/f'{name}{k}.json').read_text(encoding='utf8'))
        data.append(item('fit')|item('net'))
    scores=[contrasts(t) for t in data]
    write(ROOT/'blocks.csv',[dict(seed=START+k,**{u:y for u,(y,s) in row.items()})
                          for k,row in enumerate(scores)])
    tests=[]
    for k,(_,c) in scores[0].items():
        x=np.array([s[k][0] for s in scores])
        h=student.ppf(1-.025/len(scores[0]),K-1)*x.std(ddof=1)/np.sqrt(K)
        tests.append(dict(name=k,value=x.mean(),lower=x.mean()-h,upper=x.mean()+h,
                          target=c,pass_test=int(x.mean()-h>c)))
    write(ROOT/'tests.csv',tests)
    def avg(name):
        return {k:np.mean([s[name][k] for s in data]) for k in data[0][name]}
    for typ,gen in [('linear',linears),('neural',networks)]:
        write(ROOT/f'{typ}.csv',[dict(name=name,**avg(name)) for name,*_ in gen()])


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('job',choices=['both','fit','net','assemble','debug'])
    parser.add_argument('root',type=Path)
    parser.add_argument('--blocks',type=int,nargs=2,default=[0,K])
    arg=parser.parse_args()
    if arg.job=='assemble':
        aggregate(arg.root)
    elif arg.job=='debug':
        w=World(15840,5)
        check={}
        for name,q in linears():
            if name=='lzero_none':
                expected=one(w,q)[0].theta.copy()
            if name=='transport':
                v=one(w,q)[0].theta.copy()
                v[:,1:N+1]-=v[:,N+1:J]
                assert np.allclose(v,expected,atol=1e-10,rtol=0)
        for name,q,f in networks():
            _,check[name]=evaluate(w,q,replace(f,pre=6,steps=10),verify=True)
        print(len(contrasts(check)),len(check))
    else:
        arg.root.mkdir(exist_ok=True,parents=True)
        for k in range(*arg.blocks):
            for job in (['fit','net'] if arg.job=='both' else [arg.job]):
                save(arg.root,k,job)
