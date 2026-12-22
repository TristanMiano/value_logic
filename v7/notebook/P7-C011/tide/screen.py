"""Collective completion tests, checked by solving the whole sequential decision."""
from fractions import Fraction as F
from itertools import product
from owners import *
from routes import crossover


def reply(C,H,v,w,R,b):
    # Complete equilibrium. The partner's help is valued separately by each judge.
    j=len(v)
    for k in range(j-1,-1,-1):
        margin=(C[j]+R[j]-C[k]-R[k])+v[k]*(H[j]-H[k])+w[k]*(b[j]-b[k])
        if margin<=0:
            j=k
    return j==len(v)


def questions(C,H,l,L,U,A,rho,B):
    k=len(U)
    d=[H[-1]-h for h in H[:-1]]
    assert min(d)>0
    reverse=[(B-d[i])*(A[i]-U[i])>B*rho[i]*A[i] for i in range(k)]
    off=[-d[i] for i in range(k)]
    def transfer(K):
        return [C[-1]-C[i]+K[i] for i in range(k)]+[0]
    yield (transfer([(l[i]+L[i])*d[i]/2 for i in range(k)]),[0]*(k+1),True)
    for i in range(k):
        if not reverse[i]:
            thresholds=off.copy()
            thresholds[i]=(U[i]+A[i])*d[i]/2
            yield (transfer(thresholds),[0]*(k+1),False)
    if any(reverse):
        cost=off.copy()
        reserve=[0]*(k+1)
        for i in range(k):
            if reverse[i]:
                reserve[i]=B
                cost[i]=((d[i]-B)*U[i]+(d[i]-B*(1-rho[i]))*A[i])/2
        yield (transfer(cost),reserve,True)


def enumerate_profiles():
    C=list(map(F,[3,-2,7,-1]))
    H=list(map(F,[0,1,3,5]))
    l,L,U,A=[list(map(F,r)) for r in
            [('.05','.12','.40'),('.10','.20','.45'),('.20','.40','.65'),('.25','.42','.83')]]
    total=0
    for frac in [F(0),F('.05'),F('.4')]:
        rho=[frac]*3
        for B in map(F,[0,2,4,5,7,10,40,10**6]):
            Q=list(questions(C,H,l,L,U,A,rho,B))
            cands=[[l[i],L[i],U[i],A[i]] for i in range(3)]
            for v in product(*cands):
                for coeff in product([F(1),1-frac],repeat=3):
                    w=[x*y for x,y in zip(coeff,v)]
                    votes=[reply(C,H,v,w,R,b)==wanted for R,b,wanted in Q]
                    expected=all(L[i]<=v[i]<=U[i] for i in range(3))
                    assert all(votes)==expected
                    total+=1
    return total


def check_boundary():
    N,n=100,20
    q=3*n+1.5
    z=3*N-3
    a=(z+q)/(3*z+2*q)
    b=(N+1+q)/(3*(N+1)+2*q)
    for threshold in (a,b):
        for eps in (-.0001,.0001):
            theta=threshold+eps
            U=chain(N,n,0.)
            p=U.cash
            H=U.help
            T=(p[:-1]-p[-1]-U.a[:-1]*theta*(H[-1]-H[:-1]))/np.arange(N,0,-1)
            m=np.argmax(T)
            if m<N-1:
                at=T[m+1]
                lower=solve(U.at(at-1.e-8),theta=theta).end[0]
                upper=solve(U.at(at+1.e-8),theta=theta).end[0]
                assert lower==m+1 and upper<=m
                print('theta',theta,'last maximum',m,'drop',lower,upper)
            else:
                assert theta<a


def diagnose(keys,design):
    output=[]
    for key in keys:
        h=uneven(key,design=design)
        b=crossover(h)
        a,C,H=h[:3]
        t=(C[:-1]-C[-1]-a[:-1]*(H[-1]-H[:-1]))/np.arange(len(a)-1,0,-1)
        assert abs(t[0]-b)<1.e-10
        M=np.max(t[1:])
        mid=(M+b)/2.
        a0=solve(h.at(.4*b)).end[0]
        tested=solve(h.at(mid)).end
        if M<b:
            assert tested[0]==0 and np.min(tested[1:])==len(a)-1
        unregulated=sorted([(g,solve(h.at(g)).end[0]) for g in [.40*b,.72*b,.94*b,1.01*b,.05,.1,.2]])
        affected=any(j==0 and any(k>0 for _,k in unregulated[:i]) for i,(_,j) in enumerate(unregulated))
        row=dict(key=key,design=design,switch=b,alternative=M,offered=mid,
                 veto=int(M<b),strong=int(M<b and .4*b<mid and a0>0),seen=int(affected))
        for volume in (30,60,120,1000):
            for rho,label in ((0.,'equal'),(.02,'small'),(.05,'modest')):
                for A,tag in ((.42,'fine'),(.50,'wide')):
                    u=.4
                    m=int(np.sum((volume-H[-1]+H[:-1])*(A-u)<=rho*volume*A))
                    row[f'{label}_{tag}_{volume}']=m+1+int(m<len(a)-1)
        output.append(row)
    return pd.DataFrame(output)


if __name__=='__main__':
    print('exact checks',enumerate_profiles())
    check_boundary()
    info=pd.concat([diagnose(range(170001,170513),s) for s in ['steps','heterogeneous','bursts']])
    info.to_csv(Path(sys.argv[1])/'screen.csv',index=False,lineterminator='\n',float_format='%.11g')
    print(info.groupby('design')[['veto','strong','seen']].sum())
    print(info.drop(columns='key').groupby('design').mean().T.round(2))
