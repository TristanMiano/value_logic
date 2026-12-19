"""Predictions made by the observed benchmark choices and three readings of them."""
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import sys
from fleet import (np, test_inputs, best, merit, rollout, NAMES, REGIMES, B,
                   D, DIM, WIDTH, PRICE, masks, prices)
from support import grade, table, meanrow, rms

X=test_inputs()
C,E,H,S=X.T
M=masks(X)
IDEAL=best(H,E,S)
MARK=merit(IDEAL,H,E,S)
COUNT=merit(0.,H,E,S)
CHECK=(0,64,256,1024,2048)


def readouts(x):
    # x = genome x 390 probes. Shape the last dimension by
    # 2 labels, 3 exposures, 5 background conditions, 13 amplitudes.
    x=np.clip(x,-PRICE,PRICE)
    r={}
    achieved=merit(x,H,E,S)
    for name,sel in M.items():
        r['loss_'+name]=float((MARK-achieved)[:,sel].mean())
        if name!='split':
            r['skill_'+name]=float((achieved-COUNT)[:,sel].mean()/(MARK-COUNT)[sel].mean())
    # Amounts are censored to the support of observed prices.
    v=M['split']
    r['premium']=abs(x[:,v]).mean()
    r['costly']=(abs(x[:,v])>.05).mean()*.5
    c=(abs(H)==B)&M['all']
    for tag,z in [('badge',C),('asset',E),('relation',E*H/B)]:
        val=(x[:,c]*z[c]).mean(-1)
        r[tag]=val.mean()
        r[tag+'_size']=abs(val).mean()
    panel=x.reshape(len(x),2,3,5,13)
    # Old observations c=e and upper background. Intervene on
    # c versus e versus b. All three accounts fit old quotes exactly.
    plus,minus=panel[:,1,2,4],panel[:,0,0,4]
    target=panel[:, :, ::2, ::4]
    for name,axis in [('color',C),('physical',E),('role',E*H/B)]:
        estimates=np.where(axis[c].reshape(1,2,2,2,13)>0,
                           plus[:,None,None,None],minus[:,None,None,None])
        # Uniform price gives disagreement = absolute threshold difference / .72.
        r[name+'_miss']=(abs(estimates-target)/(2*PRICE)).mean()
    r['objective_miss']=(abs((x-IDEAL)[:,c])/(2*PRICE)).mean()
    r['within']=x.std(0).mean()
    return r


def trial(group):
    k,model,regime,mut,years,population,neutral=group
    g,s=rollout(k,model,regime,CHECK,years,population,mut,neutral)
    result=[]
    for j in range(len(CHECK)):
        x=prices(g[j],X,model)
        z=readouts(x)
        z['realized']=s[j]/max(1,(CHECK[j]-CHECK[j-1])*years)
        result.append(z)
    return result,g[-1]


def cubes():
    return [(mode,reg,.01,48,144,False)
            for mode in (0,1,2) for reg in ('same','varied','split')]+[
            (2,reg,.01,48,144,False) for reg in ('rare','color','load')]+[
            (2,'varied',.01,48,144,True),
            (2,'varied',.075,48,144,False),
            (2,'varied',.01,12,144,False),
            (2,'varied',.01,48,36,False),
            (3,'varied',.01,48,144,False)]


def run(work,first,n,jobs):
    path=Path(work)
    path.mkdir(exist_ok=True,parents=True)
    with ProcessPoolExecutor(max_workers=jobs) as pool:
        for config in cubes():
            tag='_'.join(map(str,config))
            dest=path/(tag+'.npz')
            if dest.exists():
                with np.load(dest) as a:
                    assert np.array_equal(a['keys'],np.arange(first,first+n))
                continue
            trials=list(pool.map(trial,[(k,*config) for k in range(first,first+n)]))
            names=list(trials[0][0][0])
            rows=np.array([[[z[k] for k in names] for z in sets] for sets,_ in trials])
            assert np.isfinite(rows).all()
            np.savez(dest,values=rows,keys=np.arange(first,first+n),fields=names,
                     pop=np.stack([g for _,g in trials]))
            print(tag,np.round(rows[:,-1,[names.index(k) for k in
               ['skill_old','skill_all','premium','relation','role_miss']]].mean(0),3),
               flush=True)


if __name__=='__main__':
    run(sys.argv[1],*map(int,sys.argv[2:]))
