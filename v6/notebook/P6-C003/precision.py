"""Enclose a real rollout and certify noisy rounded deployments, same weights."""
from certify import Q,up,sigmoid,Path,json,deque,verify

if not __debug__:
    raise RuntimeError("Run with assertions on")

CASE=json.loads(Path(__file__).with_name("witness.json").read_text("ascii"))
assert CASE['scale']==Q and CASE['prefix']==[0,1] and CASE['opposed'] and CASE['customers']==2
W=CASE['coefficients']
START=[(0,0)]*16


def dot(row,v,b):
    assert len(row)==len(v)
    lo=hi=b*Q
    for a,(x,y) in zip(row,v):
        lo+=a*(x if a>0 else y)
        hi+=a*(y if a>0 else x)
    return lo//Q,up(hi,Q)


def advance(h,s):
    def args(i):
        b=W['gru.bias_hh_l0'][i]
        x,y=dot(W['gru.weight_hh_l0'][i],h,b)
        return W['gru.weight_ih_l0'][i][s]+W['gru.bias_ih_l0'][i],x,y

    def gate(i):
        c,x,y=args(i)
        return sigmoid(c+x)[0],sigmoid(c+y)[1]

    z=[]
    for i in range(16):
        c,x,y=args(i+32)
        g=gate(i)
        t=[a*b for a in g for b in (x,y)]
        u=c+min(t)//Q
        v=c+up(max(t),Q)
        proposal=(2*sigmoid(2*u)[0]-Q,2*sigmoid(2*v)[1]-Q)
        m=[a*b+(Q-a)*d for a in gate(i+16) for b in h[i] for d in proposal]
        z.append((min(m)//Q,up(max(m),Q)))
    return z


def check(h,tag):
    allcards=[]
    for j in range(16):
        p=(2*j-15)*Q//8
        units=[]
        for row,b in zip(W['read.0.weight'],W['read.0.bias']):
            l,r=dot(row,h+[(p,p)],b)
            units.append((max(0,l),max(0,r)))
        for head in range(2):
            l,r=dot(W['read.2.weight'][head],units,W['read.2.bias'][head])
            positive=(tag%2==0)^bool(head and tag>=2)
            if not positive:
                l,r=-r,-l
            assert l>0 or r<0
            allcards.append((l,r,head,j))
    return allcards


def real():
    h=START
    tag=1
    for s in [0,1,7]:
        h=advance(h,s)
    for i in range(12):
        v=check(h,tag)
        l,r,c,j=min(v)
        print(i,tag,'worst signed, head and card',l/Q,r/Q,c,j)
        if i==11:
            assert 10*r < -11*Q and c in (0,1)
            print('errors',[(k,b) for a,d,k,b in v if d<0])
            return
        assert l>0
        s=4 if i<5 else 5
        h=advance(h,s)
        tag^=int((tag<2)==(s==4))


def robust(k):
    assert Q%(2*k)==0
    slack=Q
    def step(h,s):
        nonlocal slack
        out=[]
        for a,b in advance(h,s):
            x=((a*k+Q//2)//Q)*(Q//k)
            assert -Q<=x<=Q
            slack=min(slack,Q//(2*k)-max(x-a,b-x))
            assert slack>0
            out.append((x,x))
        return out

    q=deque()
    seen={}
    for tag in range(4):
        h=START
        for s in [0,1,6+tag]:
            h=step(h,s)
        q.append((tag,h,str(tag)))
    margin=10**9*Q
    while q:
        tag,h,word=q.popleft()
        key=tag,tuple(h)
        if key in seen:
            continue
        seen[key]=word
        assert len(seen)<200
        margin=min(margin,min(check(h,tag))[0])
        assert margin>0
        for s,t in [(4,'F'),(5,'R')]:
            q.append((tag^int((tag<2)==(s==4)),step(h,s),word+t))
    for (tag,h),name in seen.items():
        h=list(h)
        print(name,tag,*[seen[tag^int((tag<2)==(s==4)),tuple(step(h,s))] for s in [4,5]])
    assert verify(dict(CASE,grid=k))[:2]==(True,len(seen))
    print(k,'pre-round distance over', (slack*10**9-1)//Q,'billionths',
          'logit over',(margin*1000-1)//Q,'thousandths')


if __name__=='__main__':
    real()
    for k in [1,4]:
        robust(k)
    for k in [2,8,16]:
        print(k,verify(dict(CASE,grid=k)))

def ternary():
    # No precision loss at prefix boundaries is tacitly assumed.
    slack=Q

    def step(h,s):
        nonlocal slack
        hh=[(x*Q,x*Q) for x in h]
        new=[]
        for a,b in advance(hh,s):
            x=(a+Q//2)//Q
            assert -1<=x<=1
            slack=min(slack,Q//2-max(x*Q-a,b-x*Q))
            assert slack>0
            new.append(x)
        return tuple(new)

    zero=(0,)*16
    files=[]
    for tag in range(4):
        x=[0]*16
        x[3],x[4],x[14]=-1,1,1
        x[1+tag//2]=1-2*(tag%2)
        assert tuple(x)==step(zero,tag+6)
        files.append(tuple(x))
    for i in range(6):
        assert step(zero,i)==zero
        for tag,h in enumerate(files):
            assert step(h,i)==files[tag^int(i==4+tag//2)]
    print('all ternary updates, gap over', (slack*10**9-1)//Q,'billionths')
    for tag,h in enumerate(files):
        margin=min(check([(v*Q,v*Q) for v in h],tag))[0]
        assert margin>0
        print(tag,'margin above',(margin*1000-1)//Q,'thousandths')
    for head in range(2):
        a=check(START,0)
        print(head,'zero accepts',[j for l,_,r,j in a if r==head and l>0])
    # Quarter-grid adverse case, mixed alphabet after proof of success.
    h=START
    tag=0
    for i in [0,1,6,0,3,5,4,4]:
        z=[]
        for a,b in advance(h,i):
            x=((a+Q//8)//(Q//4))*(Q//4)
            assert x-Q//8<a<=b<x+Q//8
            z.append((x,x))
        h=z
        tag^=int(i==4)
    assert tag==0
    v=min(check(h,tag))
    assert v[1]<0
    print('quarter mixed adverse logit below',up(1000*v[1],Q),'thousandths')


if __name__=='__main__':
    ternary()
