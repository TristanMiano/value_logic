"""Cross-check the price reader with different calibrations and irregular assignments."""
import numpy as np
import lessons
from record_reader import solve, audit_channel, read, conceal


def var(q,v):
    return q@((v-q@v)**2)


def school():
    for b in [23,24,25]:
        q = np.full(4,.25)
        s = np.array([[0,b,2,10]])/25
        v = np.array([0,0,1,1])
        base = conceal(q,q[None],s,v)
        assert abs(float(lessons.threshold(b)[0])-base)<1e-10
        for t in [".001",".01",".1",".25"]:
            tgt = .25-2*float(lessons.solve(b,lessons.D(t)))
            yield q,q[None],s,v,base*(1-float(t)),tgt


def advisers():
    for w in [.25,.8,1.]:
        q = np.full(4,.25)
        s = .5+w*(np.array([[0,0,1,1],[1,0,1,0]])-.5)
        pm = np.array([1,-1,-1,1])
        for k in [0,.01,.4,.6,.8,.9,.99,1.]:
            p = q*(1+k*np.stack([pm,-pm]))/2
            v = .5+.5*w*w*pm
            base = conceal(q,p,s,v)
            assert abs(base-w*w*(1-k*k)/8)<1e-10
            for d in [base*.01,base*.5,base*.9,base*1.2,.0256]:
                if d<1e-10:
                    continue
                z = min(1.,d/base) if base else 1.
                t = (np.sqrt((k*z)**2+4*(1-z))-k*z)/2
                tgt = w**4*(1-t*t)/4
                yield q,p,s,v,d,tgt


def random_cases(rng):
    for n in (4,5,7,11):
        for g in (1,2,5):
            for j in range(5):
                q = rng.uniform(.5,1.5,n)
                q /= q.sum()
                p = rng.uniform(.2,1.,(g,n))*(rng.random((g,n))>.25)
                for ii in np.where(p.sum(axis=0)==0)[0]:
                    p[rng.integers(g),ii] = .5
                p /= p.sum()
                s = rng.uniform(0,1,(g,n))
                v = rng.uniform(0,1,n)
                if j==1:  # exact neutral last file
                    v[-1] = q[:-1]@v[:-1]/(1-q[-1])
                if j==2:
                    v = np.arange(n)%2
                base = conceal(q,p,s,v)
                for r in [.25,.8,1.005]:
                    yield q,p,s,v,base*r+1e-5,var(q,v) if r>=1 else None


def main():
    rng = np.random.default_rng(58173)
    for name,items in [("school",school()),("advisers",advisers()),("shift",random_cases(rng))]:
        gaps,errors = [],[]
        for q,p,s,v,d,answer in items:
            low,high,actual,y,lam = solve(q,p,s,v,d)
            gaps.append(high-low)
            if answer is not None:
                errors.append(max(abs(high-answer),abs(low-answer)))
            assert high-low<1e-5 and abs(high-actual)<1e-5, (name,d,low,high,actual)
            if answer is not None:
                assert abs(low-answer)<1e-5
            # The reader must also handle records with many files per message,
            # and price vectors unrelated to the optimizer.
            x = rng.uniform(size=(9,len(q)))
            audit_channel(q*x/x.sum(0),q,p,s,v,y,lam)
            read(rng.random((50,len(p))),q,p,s,v,y,lam)
        print(name, len(gaps),"max bracket width",max(gaps),"reference cases",len(errors),
              "max discrepancy",max(errors))


if __name__=="__main__":
    main()
