"""Paired, independently restartable units. See diagnostic_freeze.md."""
from pathlib import Path
import argparse,csv
from diagnostic import *


START,END=220701,220749
KINDS=['price','direct','wide','raw','flat']
SETS=['short','ordinary','twins','cancel']
JOBS={'uniform':'uniform','middle':(.39,.50,.61),'edges':(.06,.94)}


def unit(seed,steps=1400,n=1024,verbose=False):
    rng=np.random.default_rng(seed)
    device=Device.random(rng)
    device.check()
    if verbose:
        print(seed,device)
    U,Z=data(rng,16384,'train')
    Q=device.truth(U,Z)
    old=from_prices(Q)
    ordinary=extract(basis(U,Z),old)
    nets={k:train(k,U,Z,Q,seed,steps) for k in KINDS}
    transfer=['price','direct','wide']
    maps={k:extract(features(nets[k],U,Z),old) for k in transfer}
    rows=[]
    effects=[]
    # For every paired trial a separate sample of counterfactual inputs.
    gains,paths=transplant(rng,device,n)
    for k in transfer:
        H=features(nets[k],U,Z)
        left=np.linalg.lstsq(H@maps[k],H,rcond=None)[0]
        h=intervention(nets[k],maps[k],device,gains,paths,left)
        effects.append(dict(seed=seed,arm=k,**h))
        if verbose:
            print('causal',k,*(key+'=%.5f'%h[key] for key in
                  ['oracle','natural','y','x','repair','y_native','x_native','y_miss','sign_rate']))
    for case in SETS:
        u,z=data(rng,n,case)
        q=device.truth(u,z)
        costs=np.array([.008,.024,.060,.105])
        fee=rng.permutation(np.tile(costs,n//4))
        if case=='twins':
            fee=np.tile(rng.permutation(np.tile(costs,n//8)),2)
        ests={'oracle':q,'prior':posterior_average(u,z),
              'spline':combine(basis(u,z)@ordinary)}
        for k,net in nets.items():
            ests[k]=forecast(net,u,z)
        for k in transfer:
            ests[k+'_read']=combine(features(nets[k],u,z)@maps[k])
        ests['price_repeat']=reuse(nets['price'],u,z)
        for name,est in ests.items():
            for job,dist in JOBS.items():
                # Acquisition before seeing the offer. Scores integrate future offers.
                measures=risk(q,est,fee,dist)
                rows.append(dict(seed=seed,case=case,arm=name,job=job,**measures))
                if verbose and job=='uniform' and name in ['price','oracle','direct','prior','spline','price_read','wide']:
                    print(case,name,*(round(100*measures[x],4)
                              for x in ['old','net','acquisition','use','mixgain','strong','weak']))
    return rows,effects


def save(path,rows):
    temp=path.with_suffix('.out')
    with temp.open('w',encoding='utf-8',newline='') as f:
        writer=csv.DictWriter(f,list(rows[0]),lineterminator='\n')
        writer.writeheader()
        for row in rows:
            writer.writerow({k:v if isinstance(v,(int,str)) else '%.10g'%v for k,v in row.items()})
    temp.replace(path)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('folder',type=Path)
    p.add_argument('--start',type=int,default=START)
    p.add_argument('--end',type=int,default=END)
    p.add_argument('--verbose',action='store_true')
    p.add_argument('--steps',type=int,default=1400)
    args=p.parse_args()
    args.folder.mkdir(exist_ok=True,parents=True)
    for seed in range(args.start,args.end):
        output=args.folder/f'{seed}_task.csv'
        patch=args.folder/f'{seed}_effect.csv'
        if output.is_file() and patch.is_file():
            continue
        a,b=unit(seed,args.steps,verbose=args.verbose)
        save(output,a)
        save(patch,b)
        print('finished',seed,flush=True)
