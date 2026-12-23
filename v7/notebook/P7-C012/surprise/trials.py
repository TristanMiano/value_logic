"""Matched bonuses and outcomes. P7-C012 / Codex GPT-6."""
from measure import *
import json,csv,argparse
from scipy.stats import t as student


HERE=Path(__file__).resolve().parent
SEED=662311
K=32
M=24


def collect(seed):
    out={}
    for width in [12,32,64]:
        f=Fit(width=width,layers=2,steps=480,pre=240,tickets=1.,tune=.1)
        z=prepare(seed,M,f)
        for mode in (['lastq','fullq','adam','adamq','last'] if width==32 else ['lastq','adamq']):
            data=panel(z,mode,clipping=True)
            for (role,grid),methods in data.items():
                for name,v in methods.items():
                    item=f'{width}_{mode}_{role}_{grid}_{name}'
                    out[item]={k:float(x) for k,x in v.items()}
                    assert np.all(np.isfinite(list(v.values())))
            if mode=='lastq':
                assert all(data[role,'mills']['bounded']['bad']==0. for role in ('lamp','cargo'))
    return out


def calc(data):
    def a(name,metric='right',grid='mills',fit='lastq',width=32):
        return np.mean([data[f'{width}_{fit}_{r}_{grid}_{name}'][metric] for r in ('lamp','cargo')])
    return dict(
        discriminate=(a('line'),.96),
        drift=(a('line')-a('stale'),.20),
        far=(a('far'),.85),
        value=(a('stale','loss')-a('line','loss'),.018),
        certain=(a('bounded','decisive'),.55),
        tighter=(a('bounded','decisive')-a('line','certain'),.10),
        readable=(a('bounded','decisive')-a('bounded','decisive','cents'),.46),
        rejection=(a('bounded','empty','mills','adamq'),.90),
        false_guidance=(a('bounded','bad','cents','adamq'),.060),
        wrong_method=(a('grid','right','cents','adamq')-a('line','right','cents','adamq'),.24),
        improve=(a('grid','close','mills','adamq')-a('line','close','mills','adamq'),.61),
        common=(a('repaired','close','mills','adamq')-a('hidden','close','mills','adamq'),.83),
        simple=(a('two','right','cents','adamq'),.93),
        orientation=(a('four','right','cents','lastq'),.89),
        weak=(a('two','right','cents','adamq')-a('units','right','cents','adamq'),.40),
        width=(a('bounded','decisive','mills','lastq',64)-a('bounded','decisive','mills','lastq',12),.24),
    )


def write(path,rows):
    keys=list(dict.fromkeys(k for row in rows for k in row))
    with path.open('w',encoding='utf8',newline='') as f:
        w=csv.DictWriter(f,keys,lineterminator='\n')
        w.writeheader()
        w.writerows({k:'%.9g'%v if isinstance(v,(float,np.floating)) else v for k,v in row.items()}
                    for row in rows)


def aggregate(root):
    data=[json.loads((root/f'surprise{k}.json').read_text(encoding='utf8')) for k in range(K)]
    pairs=[calc(t) for t in data]
    write(HERE/'blocks.csv',[dict(seed=SEED+k,**{a:v for a,(v,z) in y.items()})
                           for k,y in enumerate(pairs)])
    tests=[]
    for name,(_,c) in pairs[0].items():
        x=np.array([y[name][0] for y in pairs])
        h=student.ppf(1-.025/len(pairs[0]),K-1)*x.std(ddof=1)/np.sqrt(K)
        tests.append(dict(test=name,value=x.mean(),lower=x.mean()-h,upper=x.mean()+h,
                          required=c,clear=int(x.mean()-h>c)))
    write(HERE/'tests.csv',tests)
    table=[]
    for name,row in data[0].items():
        width,mode,role,grid,rule=name.split('_',4)
        t=dict(width=width,mode=mode,role=role,grid=grid,rule=rule)
        t.update((key,np.mean([z[name][key] for z in data])) for key in row)
        table.append(t)
    write(HERE/'prices.csv',table)


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('job',choices=['run','assemble','dev'])
    parser.add_argument('root',type=Path)
    parser.add_argument('--blocks',type=int,nargs=2,default=[0,K])
    a=parser.parse_args()
    if a.job=='dev':
        x=collect(286617)
        print({k:round(v[0],4) for k,v in calc(x).items()})
    elif a.job=='run':
        a.root.mkdir(exist_ok=True,parents=True)
        for k in range(*a.blocks):
            z=collect(SEED+k)
            (a.root/f'surprise{k}.json').write_text(json.dumps(z,allow_nan=False),encoding='utf8')
            print(k,flush=True)
    else:
        aggregate(a.root)
