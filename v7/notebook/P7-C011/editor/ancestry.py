"""Descriptive replays of existing worlds. No extra populations."""
from permit import streams, waiver
from island import bank, STARTS, TARGETS, G, M, D, WINDOW, TEMP
from court import *
import sys


@njit
def decoder(g):
    return (g&3)+4*((g>>10)&3)


@njit
def trial(mut,cut,start,arm):
    gen=np.full((G,M),start,np.int32)
    parent=np.empty((G,M),np.int32)
    score=np.empty((G,M))
    counts=np.zeros(G,np.int32)
    for t in range(G):
        total=0.
        probs=np.empty(M)
        for i in range(M):
            g=gen[t,i]
            if arm==1 and t<D:
                cost=finite(g,64,1)
            elif arm==2 and t<D:
                cost=waiver(g,.225,1,1)[0]
            else:
                cost=finite(g,64)
            score[t,i]=cost
            counts[t]+=g in TARGETS
            total+=np.exp(-TEMP*cost)
            probs[i]=total
        if t==G-1:
            break
        for i in range(M):
            v=cut[t,i]*total
            j=0
            while j+1<M and probs[j]<=v:
                j+=1
            parent[t+1,i]=j
            gen[t+1,i]=gen[t,j]^mut[t,i]
    return gen,parent,score,counts


@njit
def line(gen,parent,score,i):
    # Follow one exact optimum in generation 535 back to a founder.
    g=np.empty(G,np.int32)
    co=np.empty(G)
    for t in range(G-1,-1,-1):
        g[t]=gen[t,i]
        co[t]=score[t,i]
        if t:
            i=parent[t,i]
    t=1
    while g[t]==g[0]:
        t+=1
    first=t
    while decoder(g[t])==decoder(g[0]):
        t+=1
    cross=t
    prev,new=g[t-1],g[t]
    seat0=(prev^new)<1024
    a,d,p,q,v,z=rates(new)
    if not seat0:
        p,q=q,p
    use=.5
    if p+q:
        u=q/(p+q)
        r=1-(p+q)/8
        use=u+(.5-u)*(1-r**64)/(64*(1-r))
    price=max(finite(prev,64),finite(new,64))
    reset=max(finite(prev,1),finite(new,1))
    while decoder(g[t]) not in (6,9):
        t+=1
    parity=t
    while g[t] not in TARGETS:
        t+=1
    interim=decoder(g[D])
    return (float(first),float(cross),float(parity),float(t),
            int(cross<=D),int(parity<=D),int(interim in (6,9)),
            int(interim in (5,10)),int(interim in (3,12)),
            use,int(p>0 and q==0),price,reset,int(price<=.25+1/192+1e-10),
            int(co[first]<=.5000000001),int(co[first]>.5000000001),
            int(co[cross]<=.5000000001),int(co[cross]>.5000000001))


COLUMNS="first cross parity exact cross_early parity_early check24 worker24 editor24 use exile price reset low first_ok first_high cross_ok cross_high".split()


def study(src,out):
    names=['worker','suspend','first']
    observed={}
    for filename in ['worlds','buyers']:
        with (src/(filename+'.csv')).open(encoding='utf8') as f:
            for row in csv.DictReader(f):
                if row['arm'] in names:
                    observed[row['arm'],int(row['key'])]=row
    rows=[]
    means=[]
    for arm,name in enumerate(names):
        keys=np.arange(128)+(312000 if arm==2 else 311000)
        _,mut,cut=(streams(keys) if arm==2 else bank(keys))
        group=[]
        for j,key in enumerate(keys):
            gen,parent,score,counts=trial(mut[j],cut[j],STARTS[1 if arm==0 else 2],arm)
            frac=counts[-WINDOW:].mean()/M
            r=observed[name,key]
            if (abs(score.mean()-float(r['cost' if arm==2 else 'life']))>1e-9 or
                abs(frac-float(r['opt' if arm==2 else 'optimal']))>1e-9):
                raise ValueError((key,name))
            active=np.nonzero(np.isin(gen[-1],TARGETS))[0]
            row=dict(arm=name,key=int(key),majority=int(frac>.5),active=len(active))
            # Use the same final-window majority condition as in the study.
            # Retain all replays and mark absence of a target as missing.
            if len(active):
                x=np.mean([line(gen,parent,score,i) for i in active],axis=0)
                row.update(dict(zip(COLUMNS,x)))
                if frac>.5:
                    group.append(x)
            else:
                row.update({k:'' for k in COLUMNS})
            rows.append(row)
        avg=dict(arm=name,n=len(group),**dict(zip(COLUMNS,np.mean(group,axis=0))))
        print(avg)
        means.append(avg)
    table(out,'history',rows)
    table(out,'history_mean',means)


if __name__=="__main__":
    study(Path(sys.argv[1]),sys.argv[2])
