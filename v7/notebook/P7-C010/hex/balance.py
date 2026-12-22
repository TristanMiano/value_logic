"""P7-C010. All fresh schools, every probe. Summarize by independent block."""
import sys
from pathlib import Path
import numpy as np
from stone import table,grade
from economy import USES,ROLES
from teach import MENU,WIDTHS,AGES
from watch import LAWS,path

KEYS=tuple(range(100,164))
NI=MENU.index


def groups(x):
    return np.stack([x[...,:4].mean(-1),x[...,4:8].mean(-1),
                    x[...,9:12].mean(-1),x[...,12:].mean(-1)],-1)


def value(x):
    return groups(x).mean(-1)


def load(root,keys,w,j,law,tag='judges'):
    out={}
    for key in keys:
        file=path(root,key,w,j,law,tag)
        with np.load(file) as src:
            for k in src.files:
                out.setdefault(k,[]).append(src[k])
    return {k:np.stack(v).astype(float) for k,v in out.items()}


def joint(z):
    return ((z['board']>=.75)&(z['delta']>=.75)&(value(z['pair'])>=.8))


def family(root,keys,b):
    tests=[]
    def more(label,x,m):
        tests.append((label,x,'>',m))
    def equal(label,x,m):
        more(label+'_floor',x,-m)
        tests.append((label+'_ceiling',x,'<',m))
    def data(w=112,j=1536,law='test'):
        return b[w,j,law]
    def g(t,level=-1,k='score',group=None,**kw):
        z=data(**kw)
        x=z[k][:,level,:,NI(t)]
        return (value(x) if group is None else groups(x)[...,group]).mean(1)
    def scalar(t,k='scalar'):
        return value(data()[k][:,:,NI(t)]).mean(1)
    def playing(t,**kw):
        return data(**kw)['own_skill'][:,:,NI(t)].mean(1)
    wi=g('win')
    coin=g('coin')
    f=g('influence')
    more('wins',playing('win'),.94)
    more('training',wi-g('win',j=0),.045)
    more('earlier',g('win',0)-wi,.02)
    more('turns',coin-wi,.025)
    more('spread',g('spread')-wi,.015)
    more('influence',f-coin,.015)
    more('subtract_coin',g('coin_gap')-coin,.015)
    more('territory',g('influence',group=3)-g('coin',group=3),.05)
    more('subtract_win',wi-g('win_gap'),.005)
    for k in ('oracle','scalar'):
        equal(k,scalar('influence',k)-scalar('coin',k),.005)
    more('representation',f-scalar('influence','oracle'),.06)
    more('messages',f-value(data()['message']),.08)
    more('discovery',f-g('learned'),.02)
    more('chance',f-g('blind'),.02)
    more('larger',g('influence',law='bigger')-g('win',law='bigger'),.05)
    more('larger_turns',g('influence',law='bigger')-g('coin',law='bigger'),.01)
    wide=g('influence',law='scattered')
    more('scattered',wide-g('coin',law='scattered'),.03)
    more('raw',f-value(data()['input'])-wide+value(data(law='scattered')['input']),.05)
    more('width',f-g('influence',w=24),.03)
    more('early',g('influence',j=128)-f,-.04)
    more('training_win',playing('win')-playing('win',j=128),.02)
    more('extra',g('influence',k='n1024')-g('influence',k='n32'),.03)
    equal('pupils',value(data()['fresh'][:,-1,NI('influence')])-
          value(data()['score'][:,-1,1,NI('influence')]),.01)
    grade(root,'transfer',tests,keys)
    checks=[]
    for w in WIDTHS:
        for j in AGES:
            stable=joint(data(w,j)).all(1)
            checks.extend((f'{w}_{j}_{t}',stable[:,i].astype(int),'>',.80,True)
                          for i,t in enumerate(MENU))
    grade(root,'reliability',checks,keys)



def record(stats,**indicators):
    return dict(stats,**{k:v.mean() for k,v in indicators.items()})


def books(root,b,prefix=''):
    layers=[]
    players=[]
    byjob=[]
    money=[]
    for (w,j,law),z in b.items():
        hdr=dict(domain=law,width=w,age=j)
        seg=joint(z)
        if (w,j)==(112,1536):
            for h,job in enumerate(USES):
                money.append(record(dict(domain=law,job=job),active=z['active'][:,h],
                      stake=z['stakes'][:,h],raw=z['input'][:,h],message=z['message'][:,h]))
        for i,t in enumerate(MENU):
            base=dict(hdr,teacher=t)
            vals={k[4:]:v[...,i] for k,v in z.items() if k.startswith('own_')}
            players.append(record(base,**vals,scalar=value(z['scalar'][:,:,i]),
                      exact=value(z['oracle'][:,:,i]),all_layers=seg[:,:,i].all(1)))
            for l in range(3):
                tag=dict(base,layer=l+1)
                pay=z['score'][:,l,:,i]
                goals=groups(pay)
                same=value(pay)
                x={k:z[k][:,l,i] for k in ('board','delta','other_board','other_delta')}
                x.update({k:value(z[k][:,l,i]) for k in (
                         'pair','top','resampled','top2','priced','other','fresh')})
                x.update({k:value(z[k][:,l,:,i]) for k in ('n32','n1024')})
                layers.append(record(tag,**x,gain=same,between=np.abs(same[:,0]-same[:,1]),
                        repeat=seg[:,l,i],**{r:goals[...,a] for a,r in enumerate(ROLES)}))
                if j==1536:
                    for h,job in enumerate(USES):
                        byjob.append(record(dict(tag,job=job),gain=pay[...,h],
                              regret=z['cost'][:,l,:,i,h],pair=z['pair'][:,l,i,h],
                              top=z['top'][:,l,i,h],priced=z['priced'][:,l,i,h],
                              scalar=z['scalar'][:,:,i,h],exact=z['oracle'][:,:,i,h]))
    for k,v in zip(('layers','players','jobs','problems'),(layers,players,byjob,money)):
        table(root,prefix+k,v)


def discoveries(root,keys):
    from generate import src
    from economy import SCALE
    dp=[]
    for key in keys:
        for school in (0,1):
            with np.load(src(root,key,school)) as z:
                dp.append(dict(key=key,school=school,explained=float(z['value']),
                          gap=float(z['gap']),**{f'd{int(k)}':v for k,v in zip(SCALE,z['genome'])}))
    table(root,'found',dp)


if __name__=='__main__':
    root=Path(sys.argv[1])
    keys=KEYS
    b={(w,j,s):load(root,keys,w,j,s) for s in LAWS for j in AGES for w in WIDTHS}
    discoveries(root,keys)
    books(root,b)
    family(root,keys,b)
