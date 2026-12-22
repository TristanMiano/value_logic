"""Exact reference game. Try every binding cap, including tighter caps after a payment."""
from fractions import Fraction as F
from math import lcm

def complete(N,n,g,fee=None,who='all'):
    # Integer payoffs in one common unit. Income is paid to both the archive and current standard.
    g=F(str(g))
    fee=F(str(fee)) if fee is not None else None
    unit=lcm(g.denominator,(fee or F(0)).denominator,2*N*N)
    cost=unit//(2*N*N)
    price=0 if fee is None else int(fee*unit)
    # k values final outcome j by summing the surpluses on its realized path.
    pay=[]
    for k in range(N+1):
        path=0
        v=[]
        for j in range(N+1):
            if j:
                path+=int(g*unit)+cost*j*(2*k-j)
            v.append(path+n*cost*j*(2*k-j))
        pay.append(v)
    ans={}
    for k in range(N,-1,-1):
        allowed=fee is not None and (who=='all' or (who=='future' and k>0) or (who=='founder' and k==0))
        # In each market with inherited ceiling M, choose among retirement,
        # opening the next referral and all possible new limits.
        for M in range(k,N+1):
            best=pay[k][k]
            out=k,()
            if M>k:
                j,paid=ans[k+1,M]
                val=pay[k][j]-price*len(paid)
                if val>best:
                    best=val
                    out=(j,paid)
                if allowed:
                    for m in range(k+1,M):
                        j,paid=ans[k+1,m]
                        val=pay[k][j]-price*(1+len(paid))
                        if val>best:
                            best=val
                            out=j,(k,)+paid
            ans[k,M]=out
    net={(k,M):F(pay[k][j]-pay[k][k]-price*len(paid),unit) for (k,M),(j,paid) in ans.items()}
    return ans,net

def check():
    N=100
    def result(g,f=None,who='all'):
        A,V=complete(N,20,str(g),f,who)
        j,paid=A[0,N]
        print(str(g),f,who,j,paid,float(V[0,N]))
        return j,paid,V[0,N]
    for g,j in [('.10',31),('.20',14),('.26',2),('.268',0),('.270',100)]:
        assert result(g)[0]==j
    g='.105'
    for f,who,j,bid,v in [(None,'all',30,(), '1.77725'),
                          (1,'founder',30,(), '1.77725'),
                          (1,'future',31,(1,),'.77320'),
                          (1,'all',30,(0,),'.77725'),
                          (2,'all',12,(),'1.0835')]:
        assert result(g,f,who)==(j,bid,F(v))
    assert result('.270',1)[0]==56
    # Every feasible uncharged payoff lies on a grid with step 1/20000.
    # For fees in the interval below there are no further ties against
    # a charge (all uncapped subgames have at most one buyer by the proof).
    # In the full enumeration even if 100 buyers were possible, for fee
    # decrement smaller than 1/(100*20000), every changed comparison moves
    # by < one grid unit. Any equality at the endpoint breaks in a constant
    # direction in this open interval.
    endpoint=F('1.77725')
    assert result(g,endpoint)==(0,(),0)
    ans,net=complete(N,20,g,endpoint)
    assert ans[1,N]==(31,(1,)) and net[1,N]>0
    epsilon=F(1,10**8)
    assert result(g,endpoint-epsilon)==(30,(0,),epsilon)
    print('verified every ceiling subgame by direct summation')

if __name__=='__main__':
    check()
