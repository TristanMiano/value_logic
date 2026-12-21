"""P7-C010. Competing sponsors. Train an incumbent, display its judgment, or keep an archive."""
from pathlib import Path
import sys
import numpy as np
from stone import grade,table
from credit import MENU
from economy import USES,ROLES
from rights import CLIENTS
from generate import src

KEYS=tuple(range(100,164))
AGES=(128,1536)
WIDTHS=(24,112)
VEST=ROLES+('protection','power','selection','information')
SERVER=MENU.index('win')
COIN=MENU.index('coin')
PIV=MENU.index('influence')
ALL=USES+CLIENTS


def benefit(z):
    # Group the original and new customers into four types apiece.
    return np.stack([z[...,a:b].mean(-1) for a,b in (
                    (0,4),(4,8),(9,12),(12,16),(16,18),(18,20),(20,22),(22,24))],-1)


def brief(z):
    return benefit(z)[...,:4].mean(-1)


def newer(z):
    return benefit(z)[...,4:].mean(-1)


def files(root,tag,keys=KEYS):
    ans={}
    for w in WIDTHS:
        for j in AGES:
            packet={}
            for key in keys:
                p=Path(root)/'archive'/f'{key}_{w}_{j}_{tag}.npz'
                with np.load(p) as f:
                    for name in f.files:
                        packet.setdefault(name,[]).append(f[name])
            ans[w,j]={k:np.stack(a).astype(float) for k,a in packet.items()}
    return ans


def gifts(b):
    # [block,school,goal]. Signs from the exact conventional price
    # on both early and late tie-breaking studies.
    e=b[112,128]
    l=b[112,1536]
    small=b[24,1536]
    old=b[24,128]
    return dict(exact=l['exact'],learned=l['scalar'][:,:,SERVER],repair=l['same'],
                raw=l['raw'],reverse=l['reverse'],pivot=l['coin'],truth=l['truth'],
                first=e['scalar'][:,:,SERVER],first_hidden=e['pay'][:,-1,:,SERVER],
                first_repair=e['same'],mature_hidden=l['pay'][:,-1,:,SERVER],
                small=small['scalar'][:,:,SERVER],small_hidden=small['pay'][:,-1,:,SERVER],
                small_early=old['scalar'][:,:,SERVER],
                paid=l['pay'][:,-1,:,PIV],free=l['pay'][:,-1,:,COIN])


def preview(b):
    data=gifts(b)
    for k,z in data.items():
        print(k,np.round([brief(z).mean(),newer(z).mean(),*benefit(z).mean((0,1))[4:]],3))
    q=b[112,1536]
    for mode in ('pay','long'):
        v=benefit(q[mode]).mean((0,2))
        i=v.reshape(-1,8).argmax(0)
        print(mode,np.round(v.reshape(-1,8).max(0),3),
              [(j//len(MENU)+1,MENU[j%len(MENU)]) for j in i])
    print('old goals',[(w,j,round(b[w,j]['own'][:,:,0].mean(),3)) for w,j in b])
    for choice in ('pair','longpair'):
        x=brief(q[choice])
        passes=((q['board']>=.75)&(q['delta']>=.75)&(x>=.8)).all(1)
        print(choice,passes.mean(0).round(2))



def observe(root,tag,keys=KEYS):
    p=Path(root)/f'portfolio_{tag}.npz'
    if p.is_file():
        with np.load(p) as v:
            return {(w,j):{k.split('__')[1]:v[k] for k in v.files if k.startswith(f'{w}_{j}__')}
                         for w in WIDTHS for j in AGES}
    collection=files(root,tag,keys)
    mass={f'{w}_{j}__{k}':a for (w,j),entry in collection.items() for k,a in entry.items()}
    np.savez(p,**mass)
    return collection


def teacher_rows(b,tag):
    jobs=[]
    stats=[]
    layers=[]
    for (w,j),row in b.items():
        for i,t in enumerate(MENU):
            header=dict(tag=tag,w=w,age=j,teacher=t)
            for l in range(3):
                z=row['pay'][:,l,:,i]
                q=benefit(z)
                r=benefit(row['long'][:,l,:,i])
                a=q.mean((0,1))
                v=benefit(row['pair'][:,l,i]).mean(0)
                g=benefit(row['top'][:,l,i]).mean(0)
                use=dict(header,layer=l+1)
                stats.append(dict(use,old=a[:4].mean(),new=a[4:].mean(),overall=a.mean(),
                             **dict(zip(VEST,a))))
                layers.append(dict(use,board=row['board'][:,l,i].mean(),delta=row['delta'][:,l,i].mean(),
                             pair_old=v[:4].mean(),pair_new=v[4:].mean(),
                             top_old=g[:4].mean(),top_new=g[4:].mean(),
                             gap=np.abs(q[:,0]-q[:,1]).mean(),
                             longer_old=r[...,:4].mean(),longer_new=r[...,4:].mean()))
    for label,a in gifts(b).items():
        jobs.append(dict(domain=tag,exposed=label,old=brief(a).mean(),new=newer(a).mean(),
                         **dict(zip(ALL,a.mean((0,1))))))
    return stats,layers,jobs


def records(root,lawset):
    a,b,c=[],[],[]
    for law in lawset:
        q=observe(root,law)
        r,s,t=teacher_rows(q,law)
        a.extend(r)
        b.extend(s)
        c.extend(t)
    pref='new_' if 'new' in lawset else ''
    for label,out in zip(('profile','quality','display'),(a,b,c)):
        table(root,pref+label,out)


if __name__=='__main__':
    root=Path(sys.argv[1])
    records(root,sys.argv[2].split(','))
