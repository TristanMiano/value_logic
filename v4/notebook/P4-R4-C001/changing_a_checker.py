"""Value paid tests when a physical answer and its reporting convention can both change."""
from functools import cache
from fractions import Fraction as Q
from itertools import product

RATE = .5  # 2*s-1, where individual read accuracy s is .75
OPTIONS = ("wait","reference","live")


def move(belief, action, sign):
    m,j,x = belief
    if action == "wait":
        return 1.,belief
    s = sign*RATE
    if action == "reference":
        d = 1+s*j
        return d/2, ((m+s*x)/d,(j+s)/d,(x+s*m)/d)
    d = 1+s*x
    return d/2, ((m+s*j)/d,(j+s*m)/d,(x+s)/d)


def advance(old, hazards, projected=False):
    m,j,x = old
    a,b = (1-2*h for h in hazards)
    out = a*m,b*j,a*b*x
    return (out[1]*out[2],out[1],out[2]) if projected else out


def signs(action):
    return (0,) if action=="wait" else (-1,1)


def planner(hazards,fee,projected=False,discount=1.):
    @cache
    def solve(belief,n):
        if not n:
            return 0.,"wait"
        best = -float("inf")
        selected = None
        for action in OPTIONS:
            value = -fee*(action!="wait")
            for sign in signs(action):
                weight,post = move(belief,action,sign)
                continuation = solve(advance(post,hazards,projected),n-1)[0]
                value += weight*((1+abs(post[0]))/2+discount*continuation)
            if value > best+1e-13:
                best,selected = value,action
        return best,selected
    return solve


def score(hazards,fee,n,policy):
    projected = policy=="projected"
    plan = planner(hazards,fee,projected)
    def choose(old,left):
        m,j,x = old
        if policy in ("optimal","projected"):
            return plan(old,left)[1]
        if policy=="one step":
            return plan(old,1)[1]
        if policy=="alternating":
            return "reference" if (n-left)%2==0 else "live"
        if policy=="less certain":
            return "reference" if abs(j) <= abs(x)+1e-12 else "live"
        raise ValueError(policy)
    def play(true,model,left):
        if left==0:
            return 0.,0.
        action = choose(model,left)
        uses = float(action!="wait")
        value = -fee*uses
        for sign in signs(action):
            weight,reality = move(true,action,sign)
            _,forecast = move(model,action,sign)
            decision = (forecast[0]>1e-12) - (forecast[0]<-1e-12)
            utility,work = play(advance(reality,hazards),advance(forecast,hazards,projected),left-1)
            value += weight*((1+decision*reality[0])/2+utility)
            uses += weight*work
        return value,uses
    start=(0.,0.,0.)
    val,work=play(start,start,n)
    if policy=="optimal":
        assert abs(plan(start,n)[0]-val)<1e-10
    first = choose(start,n)
    plan.cache_clear()
    return val,work,first


def independent_check():
    for belief in [(0.,0.,0.),(.64,.8,.8),(.64,0.,0.),(.13,.12,-.2)]:
        m,j,x = belief
        mass = {(h,k):(1+h*m+k*j+h*k*x)/4 for h,k in product((-1,1),repeat=2)}
        for action in ("live","reference"):
            expected = 0.
            for sign in (-1,1):
                raw = {pair:p*(1+sign*RATE*(pair[1] if action=="reference" else pair[0]*pair[1]))/2
                       for pair,p in mass.items()}
                z = sum(raw.values())
                means = tuple(sum(p*f(*pair) for pair,p in raw.items())/z for f in
                              (lambda h,k:h, lambda h,k:k,lambda h,k:h*k))
                weight,post = move(belief,action,sign)
                assert abs(weight-z)<1e-12 and max(abs(a-b) for a,b in zip(means,post))<1e-12
                expected += z*abs(means[0])
            other = j if action=="live" else x
            assert abs(expected-max(abs(m),RATE*abs(other)))<1e-12


def version_or_reference():
    # Enumerate H, the old convention, true flip and both reported signs.
    mean_old=Q(4,5)
    for signal,quality in [('flag',Q(19,20)),('reference',Q(3,4))]:
        mass={}
        for h,j,f,y,b in product((-1,1),repeat=5):
            physical=j*f
            target=f if signal=='flag' else physical
            prob=(1+j*mean_old)/8
            prob*=quality if y==target else 1-quality
            prob*=Q(3,4) if b==h*physical else Q(1,4)
            mass[y,b,h]=mass.get((y,b,h),0)+prob
        assert sum(mass.values())==1
        correct=sum(max(mass[y,b,h] for h in (-1,1)) for y,b in product((-1,1),repeat=2))
        assert correct==({'flag':Q(17,25),'reference':Q(5,8)}[signal])
        fee=Q(1,10) if signal=='flag' else Q(1,50)
        net=[n*(correct-Q(1,2)-Q(1,50))-fee for n in (1,2)]
        print(signal,'one case gross accuracy, one/two case net gain',correct,*net)
    prior=Q(43,50)  # probability that the flag-implied current convention is right
    conflict=prior/4+(1-prior)*Q(3,4)
    repaired=(1-prior)*Q(3,4)**2-prior*Q(1,4)**2
    extra_per_case=repaired/2  # reliability of the subsequent live reading
    expected_fee=(1+conflict)/50
    assert (conflict,extra_per_case,expected_fee)==(Q(8,25),Q(1,80),Q(33,1250))
    print('two reference challenges after the flag: per-case increment and selective expense',extra_per_case,expected_fee)
    for n in (1,2,3,4,8):
        @cache
        def menu(p,refs,flag):
            stop=n*max(Q(0),abs(2*p-1)/4-Q(1,50))
            options=[(stop,'stop',Q(0))]
            for action,s,cost,remaining,available in [('reference',Q(3,4),Q(1,50),refs-1,flag),
                                                      ('version',Q(43,50),Q(1,10),refs,False)]:
                if (action=='reference' and refs==0) or (action=='version' and not flag):
                    continue
                utility=-cost
                used=Q(int(action=='version'))
                for likelihood in (s,1-s):
                    prob=p*likelihood+(1-p)*(1-likelihood)
                    value,_,future=menu(p*likelihood/prob,remaining,available)
                    utility+=prob*value
                    used+=prob*future
                options.append((utility,action,used))
            return max(options,key=lambda a:a[0])
        val,first,buy=menu(Q(1,2),3,True)
        if n==2:
            # Two fresh references settle agreement; the version settles a split.
            split=2*Q(3,4)*Q(1,4)
            orientation=(1-split)*Q(4,5)+split*Q(18,25)
            explicit=2*(orientation/4-Q(1,50))-2*Q(1,50)-split/10
            assert (val,buy)==(explicit,split)==(Q(107,400),Q(3,8))
            assert val-menu(Q(1,2),3,False)[0]==Q(9,800)
        print(n,'clients; up to three references, with/without version, first, version fraction',
              round(float(val),6),round(float(menu(Q(1,2),3,False)[0]),6),first,round(float(buy),6))


if __name__ == "__main__":
    independent_check()
    version_or_reference()
    for hazards in ((0.,0.),(.02,.10),(.10,.02)):
        for policy in ("optimal","projected","one step","alternating","less certain"):
            val,uses,first = score(hazards,.02,6,policy)
            print(hazards, policy, "net correct over 6, reads, first choice",round(val,7),round(uses,5),first)
