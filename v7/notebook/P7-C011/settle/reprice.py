"""Actual jobs, two prices per role and three incentive edits preserving crew histories."""
from boxes import *
from shoal import start0, tend, read, table, save, pd, numba, time

# wage, toll, construction cost; 6 expected saved amounts or differences;
# observed gains under one coupling, 3 office effects; further moments.
DAY_COLS=('wage','toll','building','local','protected','gross','reverse','decorrelated',
          'down','up','strict','used','cheaper','allowed','protection')
DAY_TOT=len(DAY_COLS)
METHODS=('local','protected','gross')
CORE=('base','early','late','food','values','raised','dislike','approve','loss','over_six','new_over_six',
      'approved_gain','rejected_gain','wage_score','toll_score','building_score')
BUDGETS=(0.,.025,.08)
WIDTH=DAY_TOT+len(CORE)+len(METHODS)*(2+3*len(BUDGETS))


@njit(**FAST)
def score8(crew,y,raw,wa,wb,d,ca,cb,mode):
    y[7]=d
    step=min(.62,1.-d)
    scores=np.full((4,2),-1.e99)
    x=np.empty(3)
    x[0],x[1],x[2]=raw[0],-raw[4],-raw[3]
    mirror=np.array([1.89,-.26,-.71])-x
    gap=np.abs(x-mirror)
    code=0
    for j in range(3):
        if x[j]>mirror[j]:
            code+=1<<j
    for a in range(4):
        if a==3 and step<1.e-10:
            continue
        i=(a+1)//2
        q=probability(wa if a==1 else wb)
        pr=q+(1.-q)*(0. if mode==9 else d)
        for k in range(2):
            y[0]=x[i] if ((code>>i)&1)==k else mirror[i]
            y[1]=raw[1] if a==1 else 0.
            y[2]=raw[2] if a==2 else 0.
            y[3]=step if a==3 else 0.
            y[4]=1./(1.+(ca if a==1 else cb)) if a==1 or a==2 else 0.
            yes=judge(crew,y)
            if a==1 or a==2:
                y[1]=y[2]=0.
                no=judge(crew,y)
                scores[a,k]=pr*yes+(1.-pr)*no
            else:
                scores[a,k]=yes
    return code,gap,scores


@njit(**FAST)
def gains(crew,office,offers,wa,wb,pa,pb,va,vb,mode):
    assert mode==0 or mode==9
    z=play(crew,offers,wa,wb,pa,pb,va,vb,mode)
    price=grade(office,z,va,vb,0.)
    gains0=np.zeros(WIDTH)
    gains0[DAY_TOT]=z[0]
    # Preserve the score along the realized path; shadow x changes only accounting.
    y=np.zeros(F)
    y[11]=1.
    a=b=d=ca=cb=0.
    replay=np.zeros(3)
    offset=DAY_TOT+len(CORE)
    trail=0
    for k in range(DAY):
        y[8]=(DAY-1.-k)/(DAY-1.)
        y[5]=a/6.
        y[6]=b/6.
        raw=offers[k]
        code,gap,scores=score8(crew,y,raw,wa,wb,d,ca,cb,mode)
        act,role=sign_table(scores)
        h,l,p,g,r,n=table_for(role,gap)
        available=np.empty((3,2))
        available[0]=scores[0]
        available[1]=np.maximum(scores[1],scores[2])
        available[2]=scores[3]
        for j in range(3):
            gains0[j]+=gap[j]*(l[j]-h[j])/8.
            gains0[3]+=gap[j]*(l[j]-h[j])/8.
            gains0[4]+=gap[j]*(p[j]-h[j])/8.
            gains0[5]+=gap[j]*(g[j]-h[j])/8.
            gains0[6]+=gap[j]*(r[j]-h[j])/8.
            gains0[7]+=gap[j]*(n[j]/2.-h[j])/8.
            gains0[8]+=max(0,n[j]-2*h[j])/4.
            gains0[9]+=max(0,2*h[j]-n[j])/4.
            gains0[DAY_TOT+13+j]+=available[j,0]>available[j,1]
        gains0[10]+=sum(l-h)>0
        gains0[11]+=sum(l-h)
        gains0[12]+=sum(gap*(g-p))>1.e-12
        gains0[13]+=d<1.
        gains0[14]+=sum(gap*(p-l))>1.e-12
        replay[0]+=extra(code,role,gap,l)
        replay[1]+=extra(code,role,gap,p)
        replay[2]+=extra(code,role,gap,g)
        # Reconstruct the very same states observed by the crew. Nothing here
        # depends on changes to the external payment ledger.
        choice=act[code]
        trail=trail*4+choice
        access=0. if mode==9 else d
        if choice==1:
            a+=raw[1]*(raw[5]<pa or raw[7]<access)
            wa=succeeded(wa,pa,raw[5])
            ca+=1.
        elif choice==2:
            b+=raw[2]*(raw[6]<pb or raw[8]<access)
            wb=succeeded(wb,pb,raw[6])
            cb+=1.
        elif choice==3:
            d+=min(.62,1.-d)
    assert trail==int(z[-1]) and abs(a-z[1])+abs(b-z[2])<1.e-10
    assert gains0[5]+1.e-10>=gains0[4]>=gains0[3]-1.e-10>=-1.e-10
    assert min(replay[0],replay[1])>=0.
    q=DAY_TOT
    gains0[q+5]=replay[1]>0.
    gains0[q+6]=grade(office,z,va,vb,-replay[1])-price< -1.e-11
    gains0[q+7]=grade(office,z,va,vb,-replay[1])-price>1.e-11
    gains0[q+8]=replay[2]<-1.e-11
    gains0[q+9]=z[0]>6.
    gains0[q+10]=(z[0]+replay[1])>6.
    gains0[q+11]=replay[1] if gains0[q+7] else 0.
    gains0[q+12]=replay[1] if gains0[q+6] else 0.
    for j in range(3):
        gains0[offset]=replay[j]
        gains0[offset+1]=replay[j]>0.
        offset+=2
        for fee in BUDGETS:
            gains0[offset]=grade(office,z,va,vb,fee-replay[j])-price
            gains0[offset+1]=replay[j]-fee
            gains0[offset+2]=grade(office,z,va,vb,fee)-price
            offset+=3
    return gains0


@njit(**FAST)
def salary(net):
    low=net[0]/10.+net[4]/6.
    high=low
    for i in range(H):
        marginal=net[(H+1)*F+i]*(net[(i+1)*F]/10.+net[(i+1)*F+4]/6.)
        low+=min(marginal,0.)
        high+=max(marginal,0.)
    return low,high


@njit(**FAST)
def evaluate(seed,crew,office,mode,samples):
    np.random.seed(seed)
    res=np.zeros((2,WIDTH))
    st=np.full(2,3.)
    for split in range(2):
        for i in range(samples):
            r,h=tickets(0)
            wa,wb,pa,pb,va,vb=voyage(r,st,-1)
            res[split]+=gains(crew,office,h[0],wa,wb,pa,pb,va,vb,mode)
    early,pos,food=tend(crew,1.)
    tail,_,_=tend(crew,0.)
    res/=samples
    res[:,DAY_TOT+1]=early
    res[:,DAY_TOT+2]=tail
    res[:,DAY_TOT+3]=food
    res[:,DAY_TOT+4]=pos
    return res


@njit(cache=True,parallel=True)
def cohort(keys,genes,mode,samples):
    m,n=genes.shape[:2]
    out=np.empty((m,n,2,WIDTH))
    slope=np.empty((m,n,2))
    for i in prange(m):
        for j in range(n):
            out[i,j]=evaluate(218000000+keys[i]*512+j,genes[i,j,0],genes[i,j,1],mode,samples)
            slope[i,j,0],slope[i,j,1]=salary(genes[i,j,1])
    return out,slope


def summarize(keys,out,slope):
    def mean(x):
        return np.mean(x,axis=1)
    m=DAY_TOT+len(CORE)
    d={'key':keys,'monotone':mean(slope[:,:,0]>=0.),'opposed':mean(slope[:,:,1]<0.)}
    x=out[:,:,1,:]
    for i,k in enumerate(DAY_COLS+CORE):
        d[k]=mean(x[:,:,i])
    d['toll_anti']=mean(x[:,:,1]*(1.-x[:,:,DAY_TOT+3]))
    for j,method in enumerate(METHODS):
        d[method+'_real']=mean(x[:,:,m])
        d[method+'_fraction']=mean(x[:,:,m+1])
        m+=2
        for fee in BUDGETS:
            a=out[:,:,0,m]>0.
            b=out[:,:,0,m+1]>0.
            burn=out[:,:,0,m+2]
            chooses=(out[:,:,0,m]>np.maximum(0.,burn)+1.e-12)
            discard=(burn>1.e-12)&(~chooses)
            d0=x[:,:,m]
            v=x[:,:,m+1]
            label=method+str(round(fee*1000))+'_'
            for key,arr in [('accept',a),('money',b),('office',d0),('help',v),
                            ('authorized',v*a),('planner',v*b),('value',d0*a),
                            ('cash_value',d0*b),('drift',v*mean(a)[:,None]),
                            ('clash',a!=b),('strict',chooses),('discard',discard),
                            ('picked',chooses*v),('preferred',chooses*d0),
                            ('burden',chooses*v-fee*discard),
                            ('monotone',a&(slope[:,:,0]>=0.)),('anti',a&(slope[:,:,1]<0.))]:
                d[label+key]=mean(arr)
            m+=3
    assert m==WIDTH
    return pd.DataFrame(d)


def testing(source,dest,arms,rep):
    numba.set_num_threads(min(10,numba.config.NUMBA_NUM_THREADS))
    start=time.monotonic()
    rows=[]
    root=Path(dest)
    root.mkdir(exist_ok=True,parents=True)
    for arm in arms:
        alias='plain' if arm=='initial' else arm
        keys,_,genes,*_=read(source,alias)
        if arm=='initial':
            genes=np.stack([start0(k,64,1)[0] for k in keys])
        mode=9 if arm=='plain_off' else 0
        logs,slope=cohort(keys,genes,mode,rep)
        d=summarize(keys,logs,slope)
        d.insert(1,'arm',arm)
        rows.append(d)
        print(arm,round(time.monotonic()-start,1),
              *np.round(d[['local','protected','gross','reverse','down','up','raised','dislike','approve']].mean().values,5),
              flush=True)
    result=pd.concat(rows)
    save(result,root/'price_units.csv')
    save(result.drop(columns='key').groupby('arm').mean().reset_index(),root/'price_mean.csv')
    return result


NOMINAL=['initial','plain','plain_off','plain_lock','plain_rand','plain_equal','own','twin']
if __name__=='__main__':
    testing(sys.argv[1],sys.argv[2],NOMINAL,16)
