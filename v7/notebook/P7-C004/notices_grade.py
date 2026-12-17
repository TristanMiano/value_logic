"""Analyze retirement, private evidence and error correction."""
from notices import *
from summary import contrasts
from tunnel_grade import exact


def grade(work):
    rows,policy,tests,rates=[],[],[],[]
    for n in (8,12):
        v,h=panel(work,n,range(401,437))
        # Each volunteer's outside option is costless. The only added
        # condition for unilateral renewal is strictly positive payoff.
        rows.extend(h)
        pr=v['net'][:,0,0]
        m=v['mismatch'][:,0,0]
        assert (v['stay']<=v['lock']).all()
        assert np.all(v['mismatch'][...,-1]==0)
        for j,t in enumerate(OPTIONS):
            for k,a in enumerate([4,7]):
                for l,shared in enumerate([0,256]):
                    f=lambda u:v[u][:,k,l,j]
                    fields={u:f(u).mean() for u in ('mismatch','payout','net','before','lock','stay',
                            'reform','trap','extra','room','positive','conservative')}
                    policy.append(dict(nboard=n,arm=a,shared=shared,method=t,**fields,
                              **interval(f('net')-pr[:,0])))
                    if j==0:
                        rates.append(dict(nboard=n,arm=a,shared=shared,**exact(f('stay'),.05/8)))
        tests.extend([(f'half{n}',m[:,1]-m[:,3],'>',.012 if n==8 else .009),
                      (f'check{n}',m[:,2]-m[:,3],'>',.035),
                      (f'pay{n}',pr[:,3]-pr[:,1],'>',.0006)])
        lock,keep=[v[name][:,0,0,0].astype(float) for name in ('lock','stay')]
        if n==12:
            tests.append(('exit12',lock-keep,'>',.42))
        else:
            tests.append(('stay8',keep,'>',.70))
    out=contrasts(work,'notices',tests,True)
    for tag,q in [('choice',policy),('world',rows),('rate',rates)]:
        table(work,'notices_'+tag,q)
    print(sum(i['cleared'] for i in out),len(out))


if __name__=='__main__':
    grade(Path(sys.argv[1]))
