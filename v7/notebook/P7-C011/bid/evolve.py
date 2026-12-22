"""Population transmission of a reviewer's standard across alternating public appointments."""
from pairs import *

N=128
GEN=192
COLS='birth sd pos neg neutral retire disp absdisp higher first_retire_up pcost cash help bought temporary lineage transmission alive'.split()
END=['g','beta','lambda_','inherit','mode','days','key']
def lut(s,days):
    n=len(A)
    out=np.empty((n,n,2,5))
    for k in range(2):
        # first, second side are already oriented by the random pairing
        out[:,:,k,0]=s.cash[k]/days
        out[:,:,k,1]=s.aid[k]/days
        out[:,:,k,2]=s.final[k]
        out[:,:,k,3]=s.edits[k]/days
        out[:,:,k,4]=s.temp[k]/days
    return out


@njit(cache=True,parallel=True)
def passage(table,rngkeys,lam,inherit,kind,gen,n,strength,mutation):
    """Unrelated contest excludes current partner. Partner contests recur in fresh markets."""
    out=np.zeros((len(rngkeys),gen,18))
    last=np.empty((len(rngkeys),n),np.int16)
    for u in prange(len(rngkeys)):
        np.random.seed(rngkeys[u])
        birth=np.empty(n,np.int16)
        parent=np.empty(n,np.int16)
        chosen=np.empty(n,np.int16)
        money=np.empty(n)
        copies=np.empty(n,np.int16)
        keys=np.arange(n,dtype=np.int64)
        for i in range(n):
            k=np.random.randint(21,80)
            birth[i]=50 if kind==0 else k if kind==1 else kind
        for t in range(gen):
            np.random.shuffle(keys)
            sums=out[u,t]
            for j in range(n//2):
                x=birth[keys[2*j]]
                y=birth[keys[2*j+1]]
                for side in range(2):
                    i=2*j+side
                    a=x if side==0 else y
                    val=table[x,y,side]
                    b=int(val[2])
                    money[i]=val[0]
                    chosen[i]=b if inherit else a
                    copies[i]=0
                    v=.01*(a-50)
                    sums[0]+=v
                    sums[1]+=v*v
                    sums[2]+=a>=55
                    sums[3]+=a<=45
                    sums[4]+=a==50
                    sums[5]+=.01*(b-50)
                    sums[6]+=.01*(b-a)
                    sums[7]+=.01*abs(b-a)
                    sums[8]+=b>a
                    sums[9]+=side==0 and b>a
                    # WTP to exercise vs neutral on a signed block: one
                    # positive-cost and one subsidized act, uniform size each.
                    # The relevant half has gain v^2/2.
                    sums[10]+=.00005*(b-50)*(b-50)
                    sums[11]+=val[0]
                    sums[12]+=val[1]
                    sums[13]+=val[3]
                    sums[14]+=val[4]
            # Always draw all shocks. Future differences in pairing are endogenous.
            for j in range(n):
                first=np.random.randint(n)
                partner=first^1
                unrelated=np.random.randint(n-2)
                if unrelated>=(first//2)*2:
                    unrelated+=2
                second=partner if np.random.random()<lam else unrelated
                win=np.random.random()<1./(1.+np.exp(strength*(money[second]-money[first])))
                p=first if win else second
                if lam<0.:p=j
                copies[p]+=1
                # small changes in either direction, rare jumps, boundaries clip
                move=np.random.randint(1,4)*(1 if np.random.random()>.5 else -1)
                leap=np.random.randint(-20,21)
                if np.random.random()<.025:
                    move=leap
                diff=move if np.random.random()<mutation else 0
                parent[j]=min(100,max(0,chosen[p]+diff))
                sums[15]+=.01*(birth[keys[p]]-50)
                sums[16]+=.01*(parent[j]-50)
            for i in range(n):
                sums[17]+=copies[i]>0
                birth[i]=parent[i]
            for j in range(18):
                sums[j]/=n
            sums[1]=np.sqrt(max(0.,sums[1]-sums[0]**2))
        last[u]=birth
    return out,last


def branches(w,days,variants,keys,fee=.0005,cheap=.0002,kind=0,gen=GEN,n=N,strength=200.,mutation=.14,tail=40,full=False):
    o=auction(w)
    charts={}
    starts={}
    frames=[]
    numba.set_num_threads(min(5,numba.config.NUMBA_NUM_THREADS))
    for mode,inherit,lam in variants:
        if mode not in charts:
            s=play(o,days,mode=mode,fee=fee,cheap=cheap)
            charts[mode]=lut(s,days)
            starts[mode]=(s.active[Z,Z],s.first[Z,Z])
        v,last=passage(charts[mode],np.asarray(keys,np.int64),float(lam),int(inherit),kind,gen,n,strength,mutation)
        d=pd.DataFrame(v[:,-tail:].mean(axis=1),columns=COLS)
        d['key']=keys
        d['mode']=mode
        d['inherit']=int(inherit)
        d['lambda_']=lam
        d['g']=w.g
        d['beta']=w.beta
        d['days']=days
        d['first_generation_end_up_in_first_seat']=v[:,0,9]
        d['first_judge']=A[starts[mode][0]]
        d['first_work']=A[starts[mode][1]]
        d['first_shift']=v[:,0,6]
        d['first_cash']=v[:,0,11]
        d['first_aid']=v[:,0,12]
        d['select']=d.lineage-d.birth
        d['after']=d.transmission-d.lineage
        if full:
            d['paths']=list(v)
            d['last']=list(last)
        frames.append(d)
    return pd.concat(frames,ignore_index=True)


def panel(lambdas=(-1.,0.,1.),modes=('none','brief','rush','smart','choice')):
    return [(mode,inherit,lam) for mode in modes for inherit in ([0,1] if mode in ('smart','choice','rush') else [0]) for lam in lambdas]


def present(d):
    return d.groupby(['mode','inherit','lambda_'])[['birth','sd','retire','higher','select','cash','help','bought','temporary','pcost']].mean().round(4)


if __name__=='__main__':
    d=branches(Market(.4,6.),6,panel(),np.arange(32))
    print(present(d).to_string())
