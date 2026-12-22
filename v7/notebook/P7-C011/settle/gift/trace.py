"""Exploratory controls on precisely the frozen evaluation calendars."""
from run import *
from families import probability


@njit(cache=True)
def choice_score(net, y):
    # Direct policy calculation by folding the active hidden slopes.
    value=0.
    for j in range(12):
        value+=net[j]*y[j]
    for i in range(5):
        h=0.
        for j in range(12):
            h+=net[12*(i+1)+j]*y[j]
        value+=max(0.,h)*net[72+i]
    return value


@njit(cache=True)
def vary(c,day,wa,wb,pa,pb,prefix,reveal=False,blue=-1.,gold=-1.):
    # Independent worker replay. Positive prefix forces initial days of repair.
    # Negative prefix removes the repair option. Crew cannot see prices here.
    a=b=d=ca=cb=cd=bill=0.
    y=np.zeros(12)
    y[11]=1.
    for i in range(DAY):
        y[5],y[6],y[7],y[8]=a/6,b/6,d,(5-i)/5.
        gap=min(.62,1.-d)
        val=-1.e80
        pick=-1
        for act in range(4):
            if act==3 and (prefix<0 or gap<1.e-10):
                continue
            y[0]=day[i,0] if act==0 else -day[i,3] if act==3 else -day[i,4]
            y[1]=y[2]=y[4]=0.
            y[3]=gap if act==3 else 0.
            if act in (1,2):
                y[act]=day[i,act]
                y[4]=1./(1.+(ca if act==1 else cb))
                p=(pa if act==1 else pb) if reveal else probability(wa if act==1 else wb)
                r=p+(1.-p)*d
                if blue>=0:
                    score=y[0]+r*(blue*y[1]+gold*y[2]+1.10*(min(a+y[1],b+y[2])-min(a,b)))
                else:
                    good=choice_score(c,y)
                    y[act]=0.
                    score=r*good+(1.-r)*choice_score(c,y)
            else:
                score=y[0] if blue>=0 else choice_score(c,y)
            if score>val:
                pick=act
                val=score
        if i<prefix:
            pick=3
        if pick==0:
            bill+=day[i,0]
        elif pick==3:
            d+=gap
            cd+=1
            bill-=day[i,3]
        else:
            bill-=day[i,4]
            if pick==1:
                ca+=1.
                raw=day[i,5]<pa
                wa+=1. if raw else -1.
                if raw or day[i,7]<d:
                    a+=day[i,1]
            else:
                cb+=1.
                raw=day[i,6]<pb
                wb+=1. if raw else -1.
                if raw or day[i,8]<d:
                    b+=day[i,2]
    return np.array([0.,a,b,d,bill,ca,cb,cd,min(a,b)])


@njit(cache=True)
def compare(key,slot,pop,version):
    c,partner=deal(key,slot,pop)
    np.random.seed(83610000+key*256+slot)
    st=np.full(2,3.)
    scores=np.zeros((6,8,6))
    for t in range(128):
        u=np.random.random(4)
        day=np.random.random((DAY,9))
        offers(day)
        for r in range(4):
            pa=.75 if r>=2 else .25
            pb=.75 if r%2 else .25
            wa=succeeded(succeeded(0.,pa,u[0]),pa,u[1])
            wb=succeeded(succeeded(0.,pb,u[2]),pb,u[3])
            for k in range(6):
                prefix=(0,0,1,2,-1,-1)[k]
                net=c[version] if k==1 or k==5 else c[0]
                w=vary(net,day,wa,wb,pa,pb,prefix)
                for color in range(2):
                    va,vb=prices(color==0,st)
                    w[0]=w[4]+va*w[1]+vb*w[2]+1.1*w[8]
                    z=scores[k,r+4*color]
                    z[0]+=w[0]
                    z[1]+=10.*grade(pop[slot,1],w,va,vb,0.)
                    z[2]+=w[7]
                    z[3]+=w[1]
                    z[4]+=w[2]
                    z[5]+=w[8]
    return scores/128,partner


def intervals(z,role):
    # All monetary fees remain fixed while the third-contract share changes.
    a,b=z[:, :, 0]
    d=z[0].max(-1)-z[1].max(-1)
    info=(z[1].max(-1)-b).mean()
    lo=FEE/(b-a).mean()
    def boundary(w):
        return w*info+np.maximum(0.,FEE+w*d).mean()-QUOTE
    assert d[role]>FEE and boundary(1.)<0 and lo<1.
    # On the low side boundary(0)>0; on the high side the named role alone
    # makes boundary positive above 8*QUOTE/d[role].
    crossing=[]
    for edge in (0.,8*QUOTE/d[role]):
        assert boundary(edge)>0
        yes,no=1.,edge
        for _ in range(72):
            mid=(yes+no)/2
            if boundary(mid)<0:
                yes=mid
            else:
                no=mid
        crossing.append(yes)
    return max(lo,crossing[0]),crossing[1]


def information(z):
    a,b=z[...,0]
    x,y=z.max(-1)
    l=[]
    for f in [FEE-STEP,FEE,FEE+STEP]:
        own=np.maximum(y,x-f).mean()
        base=max(b.mean(),a.mean()-f)
        l.append(CENT*np.floor((own-base)/CENT))
    return l


def evaluate(root):
    with np.load(root/'founders'/'flex.npz') as f:
        pops=f['cov']
    with np.load(root/'catalog.npz') as f:
        val=f['val']
        bids=f['bids']
    ev=pd.read_csv(HERE/'tables'/'events.csv')
    chosen=[(s.key,s.slot,s.office,s.role) for s in examples(ev)]
    # Also inspect the largest office margin without the requirement on four previews.
    alternative=ev[ev.office=='office'].sort_values('margin',ascending=False).iloc[0]
    alt=(alternative.key,alternative.slot,alternative.office,alternative.role)
    rows=[]
    trials=[]
    roles=[]
    records={}
    for case in ev.itertuples():
        i,j,m,k=case.key-KEYS[0],case.slot,SCORE.index(case.office),case.role
        v=KINDS.index(case.source)+1
        if (i,j,v) not in records:
            records[i,j,v]=compare(case.key,j,pops[i],v)
        controls,donor=records[i,j,v]
        z=val[i,j,2,[0,v],:,:,m]
        assert np.max(np.abs(controls[:2,:,m]-z[:,:,0]))<1.e-9
        branch=controls[:,:,m].mean(-1)
        a,b,s1,s2,off_a,off_b=branch
        top=max(s1,s2)
        d=decision(z,FEE,QUOTE)
        check=decision(z,FEE,.18)
        assert check['gift']<0. and check['price']>.18
        # Compare actual private branches and verify all three strict decisions.
        x,y=z.max(-1)
        va=np.maximum(x,y-FEE).mean()
        vb=np.maximum(x-FEE,y).mean()
        first=[a+va,b-FEE+vb,np.maximum(x+va,y-FEE+vb).mean()-QUOTE]
        second=[y[k],x[k]-FEE]
        gift=[a,b-FEE,va-QUOTE]
        assert all(np.argmax(s)==1 for s in [first,second,gift])
        assert abs(gift[1]-max(gift[0],gift[2])-case.gift)<1.e-8
        lo,hi=intervals(z,k)
        traceid=(case.key,j,case.office,k)
        shown='chosen' if traceid in chosen else 'extra' if traceid==alt else ''
        rows.append(dict(key=case.key,slot=j,source=case.source,office=case.office,role=k,
                         shown=shown,share_lo=lo,share_hi=hi,
                         benefit=b-FEE-a,force1=s1-.18-(b-FEE),force2=s2-.18-(b-FEE),
                         either=top-.18-(b-FEE),disable=off_b-off_a-FEE,
                         repair_a=controls[0,:,2].mean(),repair_b=controls[1,:,2].mean(),
                         # Highest grade if B's same blind policy is available at .18.
                         script_advantage=b-.18-max(gift),blocked=-FEE,
                         positive_control=1.0-FEE))
        if not shown:
            continue
        left,center,right=information(z)
        idx=['labor','blue','gold','repair']
        p=bids[i,j,[0,v]]
        for r in range(8):
            roles.append(dict(key=case.key,role=r,first_high='blue' if r<4 else 'gold',
                              blue_p=.75 if r%4>=2 else .25,gold_p=.75 if r%2 else .25,
                              a=z[0,r,0],a_exact=z[0,r,1],b=z[1,r,0],b_exact=z[1,r,1],
                              return_gain=x[r]-y[r]-FEE,send_gain=y[r]-x[r]-FEE))
        # Same owner pays all fees. Five is reserved, no refund.
        ledger=5.
        for idx0,menu in enumerate([first,second,gift]):
            ledger-=(FEE if np.argmax(menu)==1 else 0.)
            assert ledger>=0
        trials.append(dict(key=case.key,shown=shown,slot=j,donor=donor,office=case.office,role=k,
                           before=idx[p[0].argmax()],after=idx[p[1].argmax()],
                           first_a=first[0],first_b=first[1],first_forecast=first[2],
                           hold=second[0],restore=second[1],keep_a=gift[0],send_b=gift[1],
                           ask=gift[2],reserve=ledger,left=left,center=center,right=right,
                           share_lo=lo,share_hi=hi,script1=s1-.18,script2=s2-.18))
    for name,rows0 in [('controls',rows),('actions',trials),('roles',roles)]:
        pd.DataFrame(rows0).to_csv(HERE/'tables'/(name+'.csv'),index=False,
                                   float_format='%.10g',lineterminator='\n')
    print(pd.DataFrame(trials).round(4).T.to_string())


if __name__=='__main__':
    evaluate(Path(sys.argv[1]))
