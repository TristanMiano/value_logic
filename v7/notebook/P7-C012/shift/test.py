"""P7-C012 · Codex GPT-6. Test assignment changes against real fitted bids.
Counterfactual means use exact cell probabilities. Actual review pays for
each realized shipment, including the observed charge.
"""
import argparse
import csv
from scipy.stats import t as student
from paid import *

M=32
BLOCKS=32
SEED=3951431
FEE=.001
TRIALS=32768


def skill(price,w):
    # Realized site determines one of four partners of opposite quality,
    # sampled uniformly. Total scaled cash is in equivalent ex ante dollars.
    return ((w[:,POS]*price-(w[:,POS]+w[:,NEG])*price**2*.5).sum(1)/4.)


def rent(rng,u,g,old,new,n):
    # Paired trials on the same environment. All sites pay their own
    # multiplier times net money. Rental fee applies in either outcome.
    ii=np.arange(len(old))[:,None]
    state=np.stack([rng.choice(N,size=n,p=v) for v in u])
    other=rng.integers(0,4,size=state.shape)
    good=state%2==0
    index=np.where(good,(state//2)*4+other,4*other+state//2)
    amount=g[ii,state]
    cost=rng.random(size=state.shape)
    shift=(new[ii,index]>cost).astype(float)-(old[ii,index]>cost)
    delta=(good-cost)*shift
    def quote(x):
        return (amount[:,:x]*delta[:,:x]).sum(1)/amount[:,:x].sum(1)
    return quote(n),quote(n//32)


def acquire(rng,p,g,kinds,settings,n):
    # Pair and taste share all random physical jobs. Their reference
    # counts differ only in the archive intervention, by construction.
    parts=[]
    for kind in kinds:
        if kind!='taste':seeds=rng.integers(0,2**62,size=len(settings))
        parts.append(np.concatenate([office(np.random.default_rng(seeds[i]),p,g,k,
                                             kind,n,i==3)
                                     for i,k in enumerate(settings)]))
    return np.concatenate(parts)


def trained(seed,mass,w,depth,steps):
    # Identical random starting weights for observational twins. Every arm
    # has its own gradients and optimizer state. Clip no observed network.
    all_models=[]
    for data in np.split(mass,3):
        y,layers=learn(seed,data,w,depth,steps)
        all_models.append((np.array(np.split(y,6)),
                           np.array([np.split(z,6)[0] for z in layers])))
    return all_models


def examine(p,g,experiment,k2,kind,prices,rng,contrast,tick=.002):
    y,y1,ys,ya,yp,ym=prices
    joint=power(y,ys,tick)
    private=power(y,ya,tick)
    h=np.where(joint>1.5,2.,1.)
    guess=np.where(h==1,'constant',np.where(private>1.5,'taste','pair'))
    true_h=1. if kind=='constant' else 2.
    ph,gh,wh=invert(y,y1,h,tick)
    pf,gf,wf=invert(y,y1,1.,tick)
    physical=norm(p*p) if kind=='constant' else p
    post=mix(physical,experiment)
    stable=pairbid(transfer(y,y1,1.,experiment,tick))
    current=pairbid(transfer(y,y1,h,experiment,tick))
    prediction=pairbid(transfer(y,y1,h,k2,tick))
    shifted=pairbid(transfer(y,y1,1.,k2,tick))
    passive=pairbid(norm(wh*mix(np.full_like(ph,1./N),experiment)))
    factual=pairbid(mix(wh,experiment))
    service=pairbid(norm(gh*mix(ph,experiment)))
    # A freshly trained worker is the target for behavior; the old work
    # calibration and either installed rule may do better on original pay.
    multiplier=g*post if kind=='taste' else g
    assessment=norm(multiplier*post)
    benchmark=pairbid(assessment)
    license_gain=skill(service,assessment)-skill(ym,assessment)
    behavior=mae(current,ym)
    utility=skill(current,assessment)
    annual=skill(ym,assessment)
    fresh=skill(benchmark,assessment)
    out=dict(classified=guess==kind,estimate=joint,local=private,
             exponent_error=abs(joint-true_h),fixed_bias=tv(pf,physical),
             recovered=tv(ph,physical),weight_error=tv(gh,norm(g)),
             structural=read(y,tick)[1],turn_worst=np.max(abs(prediction-shifted),1),
             same_test=mae(prediction,yp),novel=behavior,static=mae(stable,ym),
             factual=mae(factual,ym),value=mae(passive,ym),stay=mae(y,ym),
             rescale=mae(service,ym),oracle_gap=fresh-annual,
             estimated_gap=fresh-utility,service_gap=fresh-skill(service,assessment),
             license=license_gain,pays=license_gain>FEE)
    if contrast:
        bid,small=rent(rng,post,multiplier,ym,service,TRIALS)
        take=bid>FEE
        predicted=(guess=='pair')&(
            skill(service,norm(gh*mix(ph,experiment)))-
            skill(current,norm(gh*mix(ph,experiment)))>FEE)
        out.update(rent_bid=bid,small_bid=small,accept=take,short_accept=small>FEE,
                   net=take*(license_gain-FEE),mistake=take!=(license_gain>FEE),
                   miss_early=(small>FEE)!=(license_gain>FEE),prospective=predicted,
                   forecast=predicted==take,estimate_mae=abs(bid-license_gain))
    return out


def study(seed,m=M):
    rng=np.random.default_rng(seed)
    p,g,trial,perm=cases(rng,m)
    kinds=['constant','pair','taste']
    settings=[U,TURN,SPLIT,SPLIT,perm,trial]
    mass=acquire(rng,p,g,kinds,settings,16384)
    thin=acquire(rng,p,g,kinds,settings,256)
    medium=trained(seed+10000,mass,12,1,320)
    short=trained(seed+10000,thin,12,1,320)
    modest=trained(seed+10000,mass,1,1,320)
    double=trained(seed+10000,mass,8,2,320)
    fresh=acquire(rng,p,g,kinds,settings,16384)
    new=trained(seed+20000,fresh,12,1,320)
    deep_copy=trained(seed+20000,fresh,8,2,320)
    a={}
    def add(prefix,d):
        for key,v in d.items():a[prefix+'_'+key]=v
    for j,kind in enumerate(kinds):
        for label,group in [('main',medium),('few',short),('slim',modest),
                            ('deep',double),('repeat',new)]:
            prices,rep=group[j]
            # Audit all joint changes including both held-out ones.
            if kind=='pair':
                other=group[2][0]
                assert np.array_equal(prices[[0,1,2,4,5]],other[[0,1,2,4,5]])
            result=examine(p,g,trial,perm,kind,prices,rng,label=='main')
            if label in ('main','deep'):
                compare=new if label=='main' else deep_copy
                for i,k in enumerate(rep):
                    result['cka'+str(i+1)]=(k*compare[j][1][i]).sum((1,2))
            add(label+'_'+kind,result)
        y,rep=medium[j]
        z,alt=new[j]
        add('paired_'+kind,dict(new_geometry=(rep[0]*alt[0]).sum((1,2)),
                                price_stability=mae(z[0],y[0])))
        add('rough_'+kind,examine(p,g,trial,perm,kind,y,rng,False,.05))
        add('table_'+kind,examine(p,g,trial,perm,kind,
            np.array(np.split(pairbid(np.split(mass,3)[j]),6)),rng,False))
    return a

# Absolute margins or paired contrasts on averages across independent
# eight-site worlds. Independent validation of the licensed rule.
TESTS=[
('main_constant_classified','',1,.96),
('main_pair_classified','',1,.96),
('main_taste_classified','',1,.96),
('main_pair_recovered','',-1,.014),
('main_pair_fixed_bias','main_pair_recovered',1,.12),
('main_pair_weight_error','',-1,.032),
('main_pair_same_test','',-1,.021),
('main_pair_novel','',-1,.020),
('main_pair_static','main_pair_novel',1,.048),
('main_pair_factual','main_pair_novel',1,.08),
('main_pair_value','main_pair_novel',1,.13),
('main_pair_rescale','main_pair_novel',1,.05),
('main_pair_license','',1,.0030),
('main_taste_license','',-1,-.0030),
('main_pair_accept','',1,.86),
('main_taste_accept','',-1,.04),
('main_pair_net','',1,.0020),
('main_pair_forecast','',1,.89),
('main_pair_miss_early','main_pair_mistake',1,.15),
('main_taste_miss_early','main_taste_mistake',1,.06),
('main_constant_miss_early','main_constant_mistake',1,.20),
('main_pair_classified','few_pair_classified',1,.28),
('main_pair_classified','slim_pair_classified',1,.06),
('slim_pair_structural','main_pair_structural',1,.075),
('deep_pair_novel','',-1,.022),
('main_pair_novel','table_pair_novel',-1,.004),
('rough_pair_novel','main_pair_novel',1,.009),
('paired_pair_price_stability','',-1,.025),
('main_pair_cka1','',1,.72),
('deep_pair_cka1','',1,.60),
('deep_pair_cka2','',1,.60),
]


def run(out,lo,hi):
    out.mkdir(parents=True,exist_ok=True)
    for j in range(lo,hi):
        a=study(SEED+j)
        np.savez_compressed(out/('shift%02d.npz'%j),**a)
        print(j,flush=True)


def write(file,rows):
    with file.open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,list(rows[0]),lineterminator='\n')
        w.writeheader()
        for row in rows:w.writerow({k:'%.10g'%v if isinstance(v,(float,np.floating)) else v
                                    for k,v in row.items()})


def score(out,dest):
    dest.mkdir(parents=True,exist_ok=True)
    data={}
    for j in range(BLOCKS):
        with np.load(out/('shift%02d.npz'%j)) as z:
            for k in z.files:data.setdefault(k,[]).append(z[k].astype(float))
    a={k:np.stack(v) for k,v in data.items()}
    assert max(v.max() for k,v in a.items() if k.endswith('_turn_worst'))<1e-8
    rows=[dict(measure=k,mean=x.mean(),q10=np.quantile(x,.1),median=np.median(x),
               q90=np.quantile(x,.9)) for k,x in a.items()]
    write(dest/'summary.csv',rows)
    net1=a['main_pair_accept']
    net2=a['main_taste_accept']
    print('paired decisions',int((net1!=net2).sum()),'reversed',
          int(((net1==0)&(net2==1)).sum()))
    tests=[]
    critical=student.ppf(1-.05/(2*len(TESTS)),BLOCKS-1)
    for l,r,s,m in TESTS:
        x=(a[l]-a.get(r,0)).mean(1)
        h=x.mean()
        d=critical*x.std(ddof=1)/np.sqrt(BLOCKS)
        tests.append(dict(first=l,second=r or '-',side='>' if s==1 else '<',margin=m,
                          mean=h,low=h-d,high=h+d,passed=int(s*h-d>s*m)))
    print(sum(x['passed'] for x in tests),'of',len(TESTS))
    write(dest/'tests.csv',tests)
    items=sorted({k for row in TESTS for k in row[:2] if k})
    write(dest/'blocks.csv',[dict(block=j,disagree=(net1[j]!=net2[j]).sum(),
        **{k:a[k][j].mean() for k in items}) for j in range(BLOCKS)])


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('task',choices=['run','score'])
    parser.add_argument('root',type=Path)
    parser.add_argument('--blocks',type=int,nargs=2,default=[0,BLOCKS])
    parser.add_argument('--dest',type=Path,default=Path(__file__).parent)
    args=parser.parse_args()
    if args.task=='run':run(args.root,*args.blocks)
    else:score(args.root,args.dest)
