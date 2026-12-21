"""Fresh pairs of markets. Even keys first, odd keys only for cross-market offers."""
from fund import *


def paper(out,g,b,keys):
    rows=[]
    events={}
    accounts=[]
    values={}
    for code,val in [('conflict',OLD),('income',0.)]:
        v=SIGNS*val
        z,pair,one=study(keys,g,b,val,[8,64],False)
        for label,size,bits in [('coarse',64,14),('many',512,7),('fine',512,14)]:
            angle,tax=posted(keys[::2],g[::2],b[::2],v,size,GRANT,bits)
            events[code,label]=bill(g[::2],b[::2],v,angle,tax,GRANT)
        for name,d in z.items():
            events[code,name]={k:x[::2] for k,x in d.items()}
        values[code]=pair[::2]
        for i,key in enumerate(keys[::2]):
            accounts.append(dict(key=key,owner=code,pair=pair[2*i],single=one[2*i],
                            same_level=(pair[2*i]>=FEE),benefit=one[2*i]-2*pair[2*i]))
    for (kind,name),v in events.items():
        rows.append(dict(owner=kind,rule=name,**{k:z.mean() for k,z in v.items()}))
    table(out,'offers',rows)
    table(out,'possible',accounts)
    x,y=quote(g[::2],b[::2],np.cos(np.arange(2048)*np.pi/2048),
                                  np.sin(np.arange(2048)*np.pi/2048))
    gross=gain(x,y,b[::2],SIGNS*OLD).min(1)
    label=(y.prod(1)>0)
    diag=[]
    for name,a in [('sign',label),('strong',label&(np.abs(y)>.08).all(1)),
             ('closer',effect(y)<effect(b[::2,:,1])[:,None])]:
        yes=np.where(a,gross,-1.).max(1)
        no=np.where(a,-1.,gross).max(1)
        ok=(np.minimum(yes,no)>=FEE)
        margin=np.abs(yes-no)
        for tol in (1.e-5,5.e-5,.0002,.001):
            close=ok&(margin<tol)
            diag.append(dict(rule=name,tolerance=tol,eligible=ok.mean(),close=close.mean(),
               prefer=(yes>no).mean(),med=np.median(margin[ok])))
            if name=='sign' and tol==.0002:
                primary=close
    table(out,'separation',diag)
    def f(which,metric='switch',world='conflict'):
        return events[world,which][metric].astype(float)
    tests=[
        ('coverage_conflict',values['conflict']>=FEE,'>',.90,True),
        ('coverage_income',values['income']>=FEE,'<',.25,True),
        ('guarantee',f('floor'),'>',.40,True),
        ('opposed',f('grant')-f('grant',world='income'),'>',.35),
        ('private',f('buyer'),'<',.05,True),
        ('common_price',f('grant')-f('discriminate'),'>',.30),
        ('enrollment',f('learn64_grant','both')-f('learn64_own','both'),'>',.70),
        ('resolution',f('fine')-f('learn64_grant'),'>',.15),
        ('receipts',f('fine','seller')-f('learn64_grant','seller'),'<',.0008),
        ('both_signs',primary,'>',.5,True),
        ('renewal',f('learn64_grant','both')-f('next','both'),'>',.40),
        ('discount',f('next_half','both')-f('next','both'),'>',.25)]
    grade(out,'sponsor',tests,keys[::2])
    params=[]
    for i,k in enumerate(keys):
        for j in range(2):
            params.append(dict(key=k,side=j,xx=g[i,j,0,0],xy=g[i,j,0,1],yy=g[i,j,1,1],
                               x=b[i,j,0],y=b[i,j,1]))
    table(out,'market',params)


if __name__=='__main__':
    out=Path(sys.argv[1])
    seeds=np.arange(86200,86712)
    if 'score' in sys.argv:
        data=np.load(out/'banks/v_64_0.npz')
        assert np.array_equal(seeds,data['keys'])
        G,bids=data['G'],data['b']
    else:
        G,bids=train(out,seeds)
    paper(out,G,bids,seeds)
