"""P7-C012 · Codex GPT-6. Forecast the value of reviewing practice.
Continuous stakes and roles, unseen price offers, competing estimators.
"""
from paid import *
from pathlib import Path
import csv
import argparse
from scipy.stats import t as student

B,M=32,48
SEED=606820
LEVELS=np.arange(1.,2.,.25)
COST=.00030
N_REVIEW=32768


def performance(menu,weights):
    price=menu
    return np.sum(weights[:,None,POS]*price-
                  (weights[:,None,POS]+weights[:,None,NEG])*price**2/2.,2)/4.


def cash(rng,u,g,archive,menu,n=N_REVIEW):
    # The same posted prices, cases and actual pay across alternative rules.
    # Offices judging through archival matches count that site's earnings by
    # the share of archive records available to match them.
    ii=np.arange(len(u))[:,None]
    state=np.stack([rng.choice(N,n,p=a) for a in u])
    high=state%2==0
    other=rng.integers(4,size=(len(u),n))
    pair=np.where(high,state//2*4+other,other*4+state//2)
    cost=rng.random(pair.shape)
    w=g[ii,state]
    ha=(high-cost)
    weighted=w*archive[ii,state]
    raw=[]
    for j in range(menu.shape[1]):
        raw.append(ha*(cost<menu[ii,j,pair]))
    def account(v):
        return np.stack([(v*r).sum(1)/v.sum(1) for r in raw],1)
    return account(w),account(weighted)


def compare(v,fee=COST):
    # Signed gains in units of money (zero for retaining current practice).
    return v-v[:,0:1]-np.array([0.]+[fee]*(v.shape[1]-1))


def response(y0,yc,ya):
    z=ratio(y0,yc)
    w=ratio(y0,ya)
    return (2*(w*z).sum(1)/np.maximum((z*z).sum(1),1.e-9)-1.).clip(0.,1.)


def conclude(contracts,anticipated,pred,weight):
    # pred is the inferred fraction of the extra incidence effect due
    # to actual stakes. The expected work response is fixed across pred.
    w=norm(weight[1]*weight[0]**(1.+pred[:,None]))
    z=contracts.copy()
    z[:,0]=anticipated
    return performance(z,w)


def loss(x,y,lo=-.007,hi=.007):
    # Physical price uniform on [lo,hi]. If x and y are bids, this is the
    # exact probability of taking different actions at a shared price.
    return abs(x.clip(lo,hi)-y.clip(lo,hi))/(hi-lo)


def test(seed,m=M,n=16384,review=N_REVIEW):
    r=np.random.default_rng(seed)
    p,g,k,perm=cases(r,m)
    a=r.random(m)
    # All use degrees share the same total prevalence power on joint
    # changes. The archive-only distinction appears in split exposure.
    trial=mix(p,k)
    u=mix(p,SPLIT)
    school=counts(r,u,n)
    recent=counts(r,u,n)
    held=counts(r,p,n)
    split=g*school*recent**a[:,None]*held**(1-a[:,None])
    data=np.concatenate([office(r,p,g,k0,'pair',n) for k0 in (U,TURN,SPLIT,k)]+[split])
    # Split training data and network draws into separate arms. Changing
    # held-out work cannot affect the observer's reported bid surfaces.
    y,_=learn(seed+9000,data,12)
    old,turn,both,new,partial=np.split(y,5)
    ahat=response(old,both,partial)
    ph,gh,_=invert(old,turn,2.)
    after=mix(ph,k)
    vendor=np.stack([pairbid(norm(gh*after**z)) for z in LEVELS],1)
    menu=np.concatenate([new[:,None,:],vendor],axis=1)
    expected=pairbid(norm(gh*after**2))
    gross=g*trial**a[:,None]
    archive=trial**(1.-a[:,None])
    official=performance(menu,norm(gross*trial))
    books=performance(menu,norm(gross*trial*archive))
    actual,journal=cash(r,trial,gross,archive,menu,review)
    opts=lambda x:np.argmax(compare(x),1)
    who=opts(actual)
    reported=opts(journal)
    winner=opts(official)
    cover=np.arange(m)
    baseline=actual[:,1]-actual[:,0]
    objective=official[:,1]-official[:,0]
    price=r.uniform(-.007,.007,len(u))
    sale=baseline>price
    center=(a>=.25)&(a<=.75)
    direct=np.where(ahat>=.5,1.,0.)
    out=dict(share=a,estimated=ahat,mae=abs(a-ahat),center=center,
             signed=baseline,truth=objective,always=~sale,buy=sale,paid=price,
             pure=who==1,partial=(who>1),changer=who!=0,current=who==0,
             ideal_partial=winner>1,ideal_change=winner!=0,paid_archive=reported!=0,
             eval_archive=opts(books)!=0,
             value_menu=compare(official)[cover,who],
             through_archive=compare(official)[cover,reported],
             upper=compare(official)[cover,winner],
             pay_cash=baseline>0.,shortfall=abs(baseline-objective),
             best_binary=np.maximum(compare(official)[:,1],0.),
             audit_chance=loss(baseline,objective))
    for label,z in [
       ('read',ahat),('polar',direct),('half',np.full_like(a,.5)),
       ('oracle',a),('category',np.where(a<.5,.25,.75)),
       ('donor',(power(old,partial)-1.).clip(0.,1.)),
       ('naive',np.ones_like(a))]:
        forecast=conclude(menu,expected,z,(after,gh))
        pick=opts(forecast)
        price_hat=forecast[:,1]-forecast[:,0]
        for key,value in dict(offer=price_hat,mae_bid=abs(price_hat-objective),
                    sampled=abs(price_hat-baseline),random=(price_hat>price)!=sale,
                    err=loss(price_hat,baseline),regret=loss(price_hat,objective),
                    positive=loss(price_hat,baseline,0.,.007),
                    menu=compare(official)[cover,pick],
                    recover=pick==winner,match=pick==who).items():
            out[label+'_'+key]=value
    return out

TESTS=[
 ('mae','',-1,.048),
 ('read_mae_bid','',-1,.00050),
 ('read_err','',-1,.065),
 ('polar_err','read_err',1,.055),
 ('half_err','read_err',1,.085),
 ('category_err','read_err',1,.022),
 ('category_positive','read_positive',1,.018),
 ('category_random','read_random',1,.012),
 ('read_err','oracle_err',-1,.010),
 ('donor_err','read_err',1,.003),
 ('partial','',1,.34),
 ('read_recover','category_recover',1,.14),
 ('read_menu','category_menu',1,.000035),
 ('read_menu','best_binary',1,.000110),
 ('upper','read_menu',-1,.000045),
 ('changer','paid_archive',1,.40),
 ('value_menu','through_archive',1,.00070),
 ('upper','value_menu',-1,.00012),
]


def write(file,rows):
    with file.open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,list(rows[0]),lineterminator='\n')
        w.writeheader()
        for row in rows:w.writerow({k:'%.10g'%v if isinstance(v,(float,np.floating)) else v
                                    for k,v in row.items()})


def run(root,start,end):
    root.mkdir(parents=True,exist_ok=True)
    for j in range(start,end):
        np.savez_compressed(root/('mix%02d.npz'%j),**test(SEED+j))
        print(j,flush=True)


def score(root,dest):
    dest.mkdir(parents=True,exist_ok=True)
    data={}
    for j in range(B):
        with np.load(root/('mix%02d.npz'%j)) as z:
            for k in z.files:data.setdefault(k,[]).append(z[k].astype(float))
    a={k:np.stack(v) for k,v in data.items()}
    rows=[dict(measure=k,mean=x.mean(),q10=np.quantile(x,.1),median=np.median(x),
               q90=np.quantile(x,.9)) for k,x in a.items()]
    write(dest/'mix.csv',rows)
    tests=[]
    critical=student.ppf(1-.05/(2*len(TESTS)),B-1)
    for left,right,s,m in TESTS:
        x=(a[left]-a.get(right,0.)).mean(1)
        d=critical*x.std(ddof=1)/np.sqrt(B)
        h=x.mean()
        tests.append(dict(first=left,second=right or '-',side='>' if s==1 else '<',target=m,
                          mean=h,low=h-d,high=h+d,passed=int(s*h-d>s*m)))
    print(sum(x['passed'] for x in tests),'of',len(TESTS))
    write(dest/'mix_tests.csv',tests)
    write(dest/'mix_blocks.csv',[dict(block=j,**{k:v[j].mean() for k,v in a.items()})
                                 for j in range(B)])


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('task',choices=['run','score'])
    parser.add_argument('root',type=Path)
    parser.add_argument('--blocks',type=int,nargs=2,default=[0,B])
    parser.add_argument('--dest',type=Path,default=Path(__file__).parent)
    args=parser.parse_args()
    if args.task=='run':run(args.root,*args.blocks)
    else:score(args.root,args.dest)
