"""Which externally usable information needs training? Exploratory on old units."""
import argparse
from pathlib import Path
from diagnostic_run import START,END,save,SETS
from diagnostic import *


def featurize(net,U,Z):
    h=features(net,U,Z)
    q=forecast(net,U,Z)
    return h,from_prices(q),q


def pairs(seed):
    # Maintain the original NumPy draw order including the intervention cases.
    rng=np.random.default_rng(seed)
    device=Device.random(rng)
    U,Z=data(rng,16384,'train')
    Q=device.truth(U,Z)
    old=from_prices(Q)
    transplant(rng,device,1024)
    for case in SETS[:3]:
        u,z=data(rng,1024,case)
        fee=rng.permutation(np.tile([.008,.024,.060,.105],256))
    fee=np.tile(rng.permutation(np.tile([.008,.024,.060,.105],128)),2)
    q=device.truth(u,z)
    def write_metrics(row,prefix,est):
        stats=risk(q,est,fee)
        row[prefix]=stats['net']
        row[prefix+'_mse']=stats['mse']
    row={'seed':seed}
    write_metrics(row,'oracle',q)
    base=lambda a,b:np.c_[a.sum(1),b[:,0]*(a**3).sum(1)]
    for m in [32,256,len(U)]:
        fit=extract(base(U[:m],Z[:m]),old[:m])
        write_metrics(row,f'cubic{m}',combine(base(u,z)@fit))
    for kind in ['price','wide']:
        torch.manual_seed(seed)
        models=[('init',Net(kind).eval()),('fit',train(kind,U,Z,Q,seed,steps=1400))]
        for stage,net in models:
            name=kind+'_'+stage
            H,rates,orig=featurize(net,U,Z)
            h,d,ans=featurize(net,u,z)
            write_metrics(row,name+'_head',ans)
            for m in [32,256,len(U)]:
                mapping=extract(H[:m],old[:m])
                write_metrics(row,name+str(m),combine(h@mapping))
                cal=extract(rates[:m],old[:m])
                write_metrics(row,name+'_adjust'+str(m),combine(d@cal))
    return row


def main():
    p=argparse.ArgumentParser()
    p.add_argument('folder',type=Path)
    p.add_argument('--start',type=int,default=START)
    p.add_argument('--end',type=int,default=END)
    p.add_argument('--save',action='store_true')
    args=p.parse_args()
    args.folder.mkdir(exist_ok=True,parents=True)
    trials=[]
    for j in range(args.start,args.end):
        dest=args.folder/f'{j}_features.csv'
        if not dest.exists():
            r=pairs(j)
            save(dest,[r])
        with dest.open(encoding='utf-8') as stream:
            import csv
            d=next(csv.DictReader(stream))
            trials.append({k:(int(v) if k=='seed' else float(v)) for k,v in d.items()})
        print(j,flush=True)
    if args.save:
        from diagnostic_summary import read,interval
        prior=read(Path('diagnostic_trials.csv'))
        assert [int(t['seed']) for t in prior]==[t['seed'] for t in trials]
        for old,new in zip(prior,trials):
            assert abs(old['optimal']-new['oracle'])<1.e-8
            assert abs(old['payoff']-new['price_fit_head'])<1.e-8
            assert abs(old['payoff']+old['shift']-new['price_fit16384'])<1.e-8
        save(Path('feature_controls.csv'),trials)
        for name in trials[0]:
            if name=='seed' or name.endswith('_mse'):
                continue
            v=np.array([trial[name] for trial in trials])
            print(name,*(round(100*x,5) for x in interval(v)))
        for arm in ['price','wide']:
            for m in [32,256,16384]:
                v=np.array([r[arm+'_fit'+str(m)]-r[arm+'_init'+str(m)] for r in trials])
                print('trained less random',arm,m,*(round(x*100,5) for x in interval(v)))


if __name__=='__main__':
    main()
