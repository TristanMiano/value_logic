"""Readout cost of storing a learned diagnostic at limited precision."""
import argparse
from pathlib import Path
from diagnostic_run import save
from diagnostic import *


SCALES=[0.,1.e-4,1.e-3,1.e-2,.03]
START,END=224101,224141


def project(H,h,truth,white):
    # SVD coordinate rotation. In white format change scale before storage.
    U,s,V=np.linalg.svd(H,full_matrices=False)
    scale=s/np.sqrt(len(H))
    target=(U.T@truth)/np.sqrt(len(H))
    test=h@V.T
    if white:
        test/=scale
        scale=np.ones_like(scale)
    return scale,target,test


def unit(seed):
    rng=np.random.default_rng(seed)
    dev=Device.random(rng)
    U,Z=data(rng,16384,'train')
    Q=dev.truth(U,Z)
    facts=from_prices(Q)
    n=2048
    u,z=data(rng,n,'twins')
    q=dev.truth(u,z)
    fee=np.tile(rng.permutation(np.tile([.008,.024,.060,.105],n//8)),2)
    noise=rng.normal(size=(n,10))
    torch.manual_seed(seed)
    row=dict(seed=seed)
    nets={'init':Net('wide').eval(),'trained':train('wide',U,Z,Q,seed,steps=1400)}
    for label,net in nets.items():
        H=features(net,U,Z)
        h=features(net,u,z)
        rms=np.sqrt((H*H).mean())
        for i,level in enumerate(SCALES):
            native=downstream(net,h+level*rms*noise)
            row[f'{label}_native{i}']=risk(q,native,fee)['net']
        for white in (False,True):
            scale,target,test=project(H,h,facts,white)
            prefix=label+('_white' if white else '_raw')
            sd=np.linalg.norm(scale)/np.sqrt(len(scale))
            row[prefix+'_gain']=sd*np.linalg.norm(target/scale[:,None])
            row[prefix+'_cond']=scale.max()/scale.min()
            for i,level in enumerate(SCALES):
                # Independent zero-mean Gaussian disturbance in stored coordinates,
                # same draw in singular-vector order for paired conditions.
                amount=level*sd
                beta=target*(scale/(scale**2+amount**2))[:,None]
                pred=combine((test+amount*noise)@beta)
                row[f'{prefix}{i}']=risk(q,pred,fee)['net']
    # Fixed cubic memory with the same relative disturbance and ridge repair.
    base=lambda u,z: np.c_[u.sum(1),z[:,0]*(u**3).sum(1)]
    scale,target,test=project(base(U,Z),base(u,z),facts,False)
    for i,level in enumerate(SCALES):
        amount=level*np.linalg.norm(scale)/np.sqrt(len(scale))
        beta=target*(scale/(scale**2+amount**2))[:,None]
        pred=combine((test+amount*noise[:,:2])@beta)
        row[f'cubic{i}']=risk(q,pred,fee)['net']
    return row


TESTS=[('trained_raw3','init_raw3',.002),
       ('init_white3','init_raw3',.002),
       ('trained_native3','init_native3',.015),
       ('trained_raw3','trained_raw0',-.005)]


def summarize(rows):
    from diagnostic_summary import interval
    a=lambda k:np.array([r[k] for r in rows])
    for j in ['init','trained']:
        print(j,'median condition, amplification',*[np.median(a(j+'_raw_'+s)) for s in ['cond','gain']])
    for label in ('init_raw','trained_raw','init_white','trained_white',
                  'init_native','trained_native','cubic'):
        print(label,*(round(a(f'{label}{i}').mean()*100,5) for i in range(len(SCALES))))
    for left,right,limit in TESTS:
        delta=interval(a(left)-a(right),len(TESTS))
        print(left,right,*(round(x*100,5) for x in delta),'PASS' if delta[1]>limit else 'MISS')


if __name__=='__main__':
    from diagnostic_summary import read
    p=argparse.ArgumentParser()
    p.add_argument('folder',type=Path)
    p.add_argument('--start',type=int,default=START)
    p.add_argument('--end',type=int,default=END)
    p.add_argument('--save',action='store_true')
    args=p.parse_args()
    args.folder.mkdir(exist_ok=True,parents=True)
    trials=[]
    for j in range(args.start,args.end):
        name=args.folder/f'{j}_precision.csv'
        if not name.exists():
            save(name,[unit(j)])
        r=read(name)[0]
        assert int(r['seed'])==j
        r['seed']=j
        trials.append(r)
        print(j,flush=True)
    if args.save:
        assert (args.start,args.end)==(START,END)
        save(Path('precision.csv'),trials)
    summarize(trials)
