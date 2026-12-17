"""A unique last endpoint against a strategic opponent. Solve on all pressures."""
import sys,time
from pathlib import Path
from fractions import Fraction as F
import numpy as np
from numba import njit
from courts import (court,candidates,place,respond,shuffle,W,N,tally,F as DIM)
from gate import H

M=36
END=F(1)
START=F(0)
HALF=F(1,2)


@njit(cache=True)
def boards(count,seed,left,old=.5):
    # Repeated independent uniform prefixes. Previous rights use a fixed
    # known rate, so earlier outcomes give no signal of the new pressure.
    assert 2<=left<=7
    mask=np.empty(64,np.int32)
    offers=np.empty((count,100),np.int8)
    meta=np.empty((count,4),np.int64)
    slots=attempt=0
    np.random.seed(seed)
    while slots<count:
        attempt+=1
        b,dirs,idx=court(H)
        clock=48-left
        passes=0
        p=1
        while clock>0 and passes<2:
            j=candidates(b,p,dirs,mask)
            if j:
                s=mask[np.random.randint(j)]
                place(b,s,p,dirs)
                if idx[s]==H and np.random.rand()>=old:
                    b[s]=-p
                clock-=1
                passes=0
            else:
                passes+=1
            p=-p
        if clock:
            continue
        end=-1
        num=0
        for j in range(100):
            if b[j]==0 and idx[j]==H:
                end=j
                num+=1
        if num!=1:
            continue
        j=candidates(b,p,dirs,mask)
        if j==0:
            p=-p
            j=candidates(b,p,dirs,mask)
        if j<=1 or not (mask[:j]==end).any():
            continue
        offers[slots]=np.where(b==2,2,b*p)
        meta[slots]=np.array([attempt,end,j,p])
        slots+=1
    return offers,meta


@njit(cache=True)
def build(root,limit):
    scratch,dirs,idx=court(H)
    # cols: type (+1,-1,2=chance,0=terminal), first child, degree,
    # score if terminal, resolved flag, previous pass, special child
    nodes=np.zeros((limit,7),np.int32)
    track=np.empty((limit,100),np.int8)
    track[0]=root
    nodes[0,0]=1
    moves=np.empty(64,np.int32)
    used=1
    u=0
    while u<used:
        p=nodes[u,0]
        if p==2:
            u+=1
            continue
        b=track[u]
        j=candidates(b,p,dirs,moves)
        if used+3*j+1>limit:
            return nodes[:0]
        if j==0:
            if nodes[u,5]:
                s=0
                for a in range(22,78):
                    if idx[a]>=4:
                        s+=b[a]
                nodes[u,0]=0
                nodes[u,3]=s
            else:
                nodes[u,1]=used
                nodes[u,2]=1
                nodes[used,0]=-p
                nodes[used,4]=nodes[u,4]
                nodes[used,5]=1
                track[used]=b
                used+=1
        else:
            start=used
            nodes[u,1]=start
            nodes[u,2]=j
            used+=j
            for l in range(j):
                k=moves[l]
                v=start+l
                track[v]=b
                place(track[v],k,p,dirs)
                if idx[k]==H:
                    assert nodes[u,4]==0
                    nodes[u,6]=v
                    nodes[v,0]=2
                    nodes[v,1]=used
                    nodes[v,2]=2
                    for a in (0,1):
                        track[used+a]=track[v]
                        # child zero transfers the permanent right
                        track[used+a,k]=(2*a-1)*p
                        nodes[used+a,0]=-p
                        nodes[used+a,4]=1
                    used+=2
                else:
                    nodes[v,0]=-p
                    nodes[v,4]=nodes[u,4]
        u+=1
    assert nodes[0,6]>0
    return nodes[:used].copy()


@njit(cache=True)
def point(nodes,num,den):
    # Independent fixed-pressure integer backup. The denominator appears once.
    out=np.zeros((len(nodes),2),np.int64)
    leaves=0
    for u in range(len(nodes)-1,-1,-1):
        p,j,count,score,done,_,_=nodes[u]
        if p==0:
            leaves+=1
            s=score if done else score*den
            out[u,0]=s
            out[u,1]=-s
        else:
            for k in range(2):
                if p==2:
                    out[u,k]=(den-num)*out[j,k]+num*out[j+1,k]
                else:
                    best=-10000000000
                    for w in range(j,j+count):
                        best=max(best,p*out[w,k])
                    out[u,k]=p*best
    a=nodes[0,6]
    c=out[a].copy()
    refused=np.full(2,-10000000000,dtype=np.int64)
    for j in range(1,nodes[0,2]+1):
        if j!=a:
            for k in (0,1):
                refused[k]=max(refused[k],out[j,k])
    assert (np.maximum(c,refused)==out[0]).all()
    return c,refused,leaves


def model(root):
    for limit in (512,4096,32768,262144):
        nodes=build(root,limit)
        if len(nodes):
            return nodes
    raise RuntimeError('too many branches')


# Piecewise-affine functions as triples (left endpoint, constant, slope).
def put(out,x,b,m):
    if not out or out[-1][1:]!=(b,m):
        out.append((x,b,m))


def align(f,g):
    i=j=0
    a=START
    while a<END:
        u=f[i+1][0] if i+1<len(f) else END
        v=g[j+1][0] if j+1<len(g) else END
        b=min(u,v)
        yield a,b,f[i][1:],g[j][1:]
        i+=int(u==b)
        j+=int(v==b)
        a=b


def eval_at(line,x):
    b,m=line
    return b+m*x


def at(f,x):
    for t,b,m in reversed(f):
        if x>=t:
            return b+m*x
    raise ValueError(x)


def choose(f,g,p=1):
    if f==g:
        return f
    out=[]
    for x,y,l,r in align(f,g):
        c=p*(l[0]-r[0])
        m=p*(l[1]-r[1])
        # Compare from the right. Identical lines may be read either way.
        d=c*x.denominator+m*x.numerator
        row=l if (d>0 or (d==0 and m>=0)) else r
        put(out,x,*row)
        if m and (c*y.denominator+m*y.numerator)*d<0:
            put(out,F(-c,m),*(l if m>0 else r))
    return tuple(out)


def solve(nodes,details=False):
    # Collapse every post-resolution value at once. Supporting a separate
    # implementation of the point backup helps detect wrong orientation.
    collapsed=constants(nodes)
    pair=[[None,None] for _ in nodes]
    for u in range(len(nodes)-1,-1,-1):
        p,j,count,score,done,_,a=map(int,nodes[u])
        if done:
            continue
        for k in (0,1):
            if p==0:
                f=((START,score*(1-2*k),0),)
            elif p==2:
                left,right=int(collapsed[j,k]),int(collapsed[j+1,k])
                f=((START,left,right-left),)
            else:
                f=None
                for v in range(j,j+count):
                    if u==0 and v==a:
                        continue
                    g=pair[v][k]
                    f=g if f is None else choose(f,g,p)
            pair[u][k]=f
    bids=[]
    for line,refused in zip(pair[int(nodes[0,6])],pair[0]):
        (_,b,m),=line
        bids.append(tuple((x,b-c,m-u) for x,c,u in refused))
    if details:
        return tuple(bids),pair[1:int(nodes[0,2])+1]
    return tuple(bids)


@njit(cache=True)
def constants(nodes):
    out=np.zeros((len(nodes),2),np.int32)
    for u in range(len(nodes)-1,-1,-1):
        p,j,count,s,done,_,_=nodes[u]
        if not done:
            continue
        assert p!=2
        if p==0:
            out[u,0]=s
            out[u,1]=-s
        else:
            for k in (0,1):
                best=-100
                for v in range(j,j+count):
                    best=max(best,p*out[v,k])
                out[u,k]=p*best
    return out

def integral(f):
    out=START
    for i,(x,b,m) in enumerate(f):
        y=f[i+1][0] if i+1<len(f) else END
        out+=(y-x)*(2*b+m*(x+y))/2
    return out


def solution(fs,c):
    # Only rational operations. Split at joint support boundary and tidal roots.
    f,g=fs
    minimal=choose(f,g,-1)
    zero=((START,0,0),)
    avg=list(map(integral,fs))
    opt=[integral(choose(z,zero)) for z in fs]
    before=min(avg)
    permission=min(opt)
    tie=at(minimal,HALF)
    coords=sorted(set([END,*(x for z in (f,g,minimal) for x,_,_ in z)]))
    maximum=max(at(minimal,x) for x in coords)
    candidates=[(at(f,x),at(g,x)) for x in coords]
    best=maximum
    for a,b in candidates:
        if a<=b:
            continue
        for v,u in candidates:
            if u<=v:
                continue
            best=max(best,(a*u-b*v)/(a-b+u-v))
    d=max(START,max(s-at(z,HALF) for z,s in zip(fs,avg)))
    assert before<=best and maximum<=best and tie>=before-d and permission>=before
    # Set of pressures at which each of two votes is favorable.
    for h in fs:
        for i,(t,b,m) in enumerate(h):
            if i:
                assert eval_at(h[i-1][1:],t)==b+m*t and t.denominator<=4*M
            assert abs(m)<=4*M
    parts=set(coords)
    for h in fs:
        for x,b,m in h:
            if m:
                pivot=(c-b)/m
                if 0<pivot<1:
                    parts.add(pivot)
    split=sorted(parts)
    lengths=[START]*4
    components=0
    runs=[]
    agreeing=False
    for x,y in zip(split,split[1:]):
        mid=(x+y)/2
        mode=int(at(f,mid)>c)+2*int(at(g,mid)>c)
        lengths[mode]+=y-x
        if mode==3 and (not agreeing or at(minimal,x)<=c):
            components+=1
            runs.append([x,y])
        elif mode==3:
            runs[-1][1]=y
        agreeing=mode==3
    assert sum(lengths)==1 and (lengths[3]>0)==(maximum>c)
    fixed=lengths[3]
    # A uniform bound on the location of the common witness.
    slope=max(abs(m) for h in fs for _,_,m in h)
    if before>c+d:
        assert tie>c
        w=END if not slope else min(END,2*(before-c-d)/slope)
        assert fixed>=w
    return dict(ordinary=avg[0],opposed=avg[1],early=before,access=permission,
       point=maximum,mixed=best,coin=tie,plus=at(f,HALF),minus=at(g,HALF),
       gap=d,strict=int(before>c),never=int(before>c>=maximum),
       possible=int(best>c>=maximum),atcoin=int(tie>c),atlow=int(at(minimal,START)>c),
       athigh=int(at(minimal,END)>c),later=fixed,first=lengths[1],second=lengths[2],
       neither=lengths[0],both_always=int(fixed==END and min(at(minimal,x) for x in coords)>c),
       separated=int(components>1),hump=int(best>maximum),buy=int(permission>c),
       discretion=int(permission>c>=before),leverage=permission-before,
       many=sum(len(z)>1 for z in fs),pieces=sum(map(len,fs)),
       supported=int(before>c+d),without=int(before>c and tie<=c),
       switches=components),runs


def as_lines(f):
    return ' '.join(f'{t}:{b}:{m}' for t,b,m in f)


def export(work,i,left,count,old=.5):
    folder=work/'claim'
    folder.mkdir(exist_ok=True,parents=True)
    file=folder/f'{left}_{i}_{count}_{old}.csv'
    if file.exists():
        return
    import csv
    before=time.perf_counter()
    seed=int(np.random.SeedSequence([182280,left,i,int(100*old)]).generate_state(1)[0])
    q,r=boards(count,seed,left,old)
    with open(file.with_suffix('.part'),'w',encoding='utf8',newline='') as out:
        for j,root in enumerate(q):
            nodes=model(root)
            bids=solve(nodes)
            c,v,n=point(nodes,1,2)
            row,win=solution(bids,HALF)
            assert row['plus']*2==c[0]-v[0] and row['minus']*2==c[1]-v[1]
            a=r[j]
            record=dict(left=left,key=i,case=j,old=old,attempt=int(a[0]),end=int(a[1]),
                        degree=int(a[2]),nodes=len(nodes),leaves=n,
                        code=''.join('XO.#'[{-1:1,1:0,0:2,2:3}[int(v)]]
                           for v in root.reshape(10,10)[1:9,1:9].ravel()),
                        up=as_lines(bids[0]),down=as_lines(bids[1]),
                        zones=' '.join(str(x)+'~'+str(y) for x,y in win),**row)
            if j==0:
                writer=csv.DictWriter(out,list(record),lineterminator='\n')
                writer.writeheader()
            writer.writerow(record)
    file.with_suffix('.part').replace(file)
    print(left,i,count,round(time.perf_counter()-before,2),flush=True)


if __name__=='__main__':
    work=Path(sys.argv[1])
    for j in map(int,sys.argv[4:]):
        export(work,j%1000,j//1000,int(sys.argv[2]),float(sys.argv[3]))
