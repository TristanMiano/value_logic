"""Public teaching under uncertainty about the recipient's interests."""
from fund import *
from scipy.optimize import linprog


def features(g,b,size):
    angles=np.arange(size)*np.pi/size
    x,y=quote(g,b,np.cos(angles),np.sin(angles))
    z=y.clip(-1.,1.)
    rates=(z-b[:,1:2].clip(-1.,1.))/2
    money=gain(x,y,b,np.zeros(len(g)))
    return money,rates,z


def solve(A,D,Z,protection='each',radius=0.,allow=None,accuracy=1.e-9):
    # Conventions. Positive A saves cash, D is conditional change of assignment
    # probability at a service job. The last column is no school and no gain.
    if allow is None:
        allow=np.ones(A.shape[1],bool)
    n=len(A)
    cash=np.column_stack([A[:,allow],np.zeros(n)])
    delta=np.column_stack([D[:,allow],np.zeros(n)])
    sense=delta
    if protection=='group':
        sense=delta.reshape(n//2,2,-1).mean(0)
    if protection=='none':
        sense=delta[:0]
    if protection=='loose':
        sense=delta
    g=cash
    if radius:
        assert protection=='none'
        g=np.vstack([cash+P*radius*delta,cash-P*radius*delta])
    m=cash.shape[1]
    obj=np.r_[np.zeros(m),-1.]
    Aeq=np.zeros((1,m+1))
    Aeq[0,:m]=1.
    Aineq=np.column_stack([-g,np.ones(len(g))])
    bineq=np.zeros(len(g))
    if len(sense):
        if protection=='loose':
            items=np.vstack((sense,-sense))
            Aineq=np.vstack((Aineq,np.column_stack([items,np.zeros(len(items))])))
            bineq=np.r_[bineq,np.full(len(items),.005)]
        else:
            Aeq=np.vstack((Aeq,np.column_stack([sense,np.zeros(len(sense))])))
    beq=np.r_[1.,np.zeros(len(Aeq)-1)]
    opt=linprog(obj,A_ub=Aineq,b_ub=bineq,A_eq=Aeq,b_eq=beq,
        bounds=[(0.,None)]*m+[(None,None)],method='highs-ds',
        options={'dual_feasibility_tolerance':accuracy,'primal_feasibility_tolerance':accuracy})
    if not opt.success:
        # Blank is always feasible. Try the interior solver on identical rows.
        print('dual solver inconclusive',opt.message,n,m,flush=True)
        opt=linprog(obj,A_ub=Aineq,b_ub=bineq,A_eq=Aeq,b_eq=beq,
            bounds=[(0.,None)]*m+[(None,None)],method='highs-ipm',
            options={'presolve':False,'dual_feasibility_tolerance':accuracy,
            'primal_feasibility_tolerance':accuracy,'ipm_optimality_tolerance':1.e-10})
    if not opt.success:
        raise ValueError(opt.message)
    mix=np.zeros(A.shape[1])
    mix[allow]=opt.x[:-2]
    skip=opt.x[-2]
    net=A@mix
    movements=D@mix
    protected=net-P*radius*np.abs(movements)
    best=protected.min()
    # Independently evaluate both primal and upper certificates.
    alpha=-opt.ineqlin.marginals
    eq=-opt.eqlin.marginals
    gap=(bineq@alpha+beq@eq)-best
    error=max(abs(gap),abs(best+opt.fun),np.max(np.abs(Aeq@opt.x-beq)),
        np.max(Aineq@opt.x-bineq),-opt.x[:-1].min(),-alpha.min(),
        -(obj+Aeq.T@eq+Aineq.T@alpha).min(),
        abs((obj+Aeq.T@eq+Aineq.T@alpha)[-1]))
    if error>1.e-7:
        raise ArithmeticError(error)
    one=(Z.min(0)>0)|(Z.max(0)<0)
    strong=(Z.min(0)>.08)|(Z.max(0)<-.08)
    radius10=(net-.07*np.abs(movements)).min()
    return dict(insured=radius10,best=best,no=skip,viable=best>FEE,net=net.min(),avg=net.mean(),
              err=error,drift=np.abs(movements).max(),safe=np.abs(movements).max()<1.e-7,
              group=np.abs(movements.reshape(n//2,2).mean(0)).max(),
              joint=mix@one.astype(float),strong=mix@strong.astype(float),
              support=np.sum(mix>1.e-7),noisy=np.mean(np.sqrt(np.maximum(0.,(D**2)@mix))))


def conditions(g,b,size=256):
    a,d,z=features(g,b,size)
    one=(z.min(0)>1.e-10)|(z.max(0)<-1.e-10)
    strong=(z.min(0)>.04)|(z.max(0)<-.04)
    data={q:solve(a,d,z,q) for q in ['each','none','group','loose']}
    data.update({f'v_{r}':solve(a,d,z,'none',r) for r in (.10,.50,2.)})
    data['same']=solve(a,d,z,allow=one)
    data['all04']=solve(a,d,z,allow=strong)
    return data


if __name__=='__main__':
    info=np.load(Path(sys.argv[1])/'banks/v_64_0.npz')
    g,b=info['G'],info['b']
    for m in [1,2,4]:
        series=[conditions(g[i:i+m].reshape(-1,2,2),b[i:i+m].reshape(-1,2))
                         for i in range(0,len(g),m)]
        for k in series[0]:
            print(m,k,np.round([np.mean([r[k][j] for r in series])
                    for j in 'best viable drift safe joint strong support'.split()],5),flush=True)
