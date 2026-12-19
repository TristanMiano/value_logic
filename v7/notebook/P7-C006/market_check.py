"""Cross-check by Markov iteration and slow finite paths on tiny worlds."""
from market import np,evaluate


def check():
    g=np.random.default_rng(9117)
    worst=0.
    for n in [5,8,16,28]:
        b=90
        x=g.normal(size=(b,n,n))
        q=x-x.swapaxes(-1,-2)
        h=g.normal(size=(b,n))
        c=g.uniform(.001,2,b)
        # Include classes of different sizes and a transient cycle with an exit.
        q[:3]=0;h[:3]=0;c[:3]=.1
        for j in [0,1,2]:
            for i,k in [(0,1),(1,2),(2,0)]:
                q[j,i,k]=1.;q[j,k,i]=-1.
        q[0,0,3]=1.;q[0,3,0]=-1.
        q[1,3,0]=1.;q[1,0,3]=-1.
        z=evaluate(q,h,c)
        assert z[0,0]==1 and abs(z[0,2])<1.e-8
        assert abs(z[1,2]-4/n)<1.e-8 and abs(z[2,2]-3/n)<1.e-8
        a=(q>h[:,None,:]-h[:,:,None]+c[:,None,None])/n
        move=a.sum(-1)
        p=a+(1-move)[:,:,None]*np.eye(n)
        law=np.full((b,1,n),1/n)
        trades=np.zeros(b)
        for t in range(2048):
            trades+=(law[:,0]*move).sum(-1)
            law=law@p
            if t in [127,2047]:
                worst=max(worst,abs(z[:,6+int(t>127)]-trades).max())
        for _ in range(19):p=p@p
        assert np.max(abs(z[:,3]-np.einsum('nij,nj->n',p,move)/n))<1.e-7
    assert worst<1.e-7
    print('360 finite and asymptotic checks, greatest finite error',worst)


if __name__=='__main__':
    check()
