"""Second test of voluntary preservation. New runs, frozen first market untouched."""
from pathlib import Path
import sys
import numpy as np
from numba import njit

from market import POP, SAMPLES, T, WINDOW, OLD, GAP, start, history, reproduce, draw, examine
from review import grade, table, means

# contract 0 none, 1 single paid case, 2 mean of ten, 3 all ten
# The remaining fields are single candidate tested, know own talent,
# fee during intervention and fee on withdrawal.
STUDIES = {
    'ordinary': (1,0,1,.027,.027),
    'mean': (2,0,1,.027,.027),
    'perfect': (3,0,1,.027,.027),
    'single': (1,1,1,.0135,.0135),
    'expensive': (1,1,1,.027,.027),
    'discount': (1,0,1,.0135,.0135),
    'uninformed': (1,1,0,.0135,.0135),
    'no_course': (0,1,0,.0135,.0135),
    'temporary': (1,1,1,.0135,.027),
    'uninformed_temporary': (1,1,0,.0135,.027),
}
RELEASE = 280
LABELS = ('keep_H','keep_L','pass','fail','pay','gain','success','contract','p','joint')


@njit(cache=True)
def hire(pa,pb,want,tie,single):
    if want==0:
        return tie
    if single:
        # tie==1 tests A. Hire the sole examinee on the desired result.
        x = pa if tie else pb
        return tie if x==(want==1) else 1-tie
    return examine(pa-pb,want==1,tie)


@njit(cache=True)
def challenge(seed,t,s,contract,single,knows,before,after):
    np.random.seed(seed)
    metrics = np.zeros((RELEASE+T,10))
    for date in range(RELEASE+T):
        ss = np.zeros(5)
        ts = np.zeros(4)
        fee = before if date<RELEASE else after
        grant = contract if date<RELEASE else 0
        h,l = t[2]+t[3],t[1]+t[3]
        if not knows:
            h,l = (h+l)/2,(h+l)/2
        gain = (.04*h-.02*l)*(s[1]-s[2])-fee*(s[1]+s[2])
        hits,total = 0,0.
        for _ in range(SAMPLES):
            a,b = int(np.random.random()<.5),int(np.random.random()<.5)
            i = a if knows else int(np.random.random()<.5)
            j = b if knows else int(np.random.random()<.5)
            ta,tb = draw(t,4),draw(t,4)
            ka,kb = (ta>>i)&1,(tb>>j)&1
            buy = draw(s,3)
            tie = int(np.random.random()<.5)
            # Potential reports. A one-test student sees only the chosen one.
            ua,ub = np.random.random(),np.random.random()
            qa,qb = .7+.2*a,.7+.2*b
            pa = int(ua < (qa if ka else .5))
            pb = int(ub < (qb if kb else .5))
            ra = int(np.random.random()<.55+.4*a)
            rb = int(np.random.random()<.55+.4*b)
            for r in range(3):
                hit = ra if hire(pa,pb,r,tie,single) else rb
                ss[r] += hit-fee*int(r>0)
                if r==buy:
                    hits += hit
            # Every teacher policy sees the same independent service cases.
            n = 10 if grant>=2 else 1
            correct0, correct1 = 0,0
            for c in range(n):
                u = np.random.random()
                correct0 += int(u<.5)
                correct1 += int(u<qa)
            for g in range(4):
                keep = (g>>i)&1
                win = hire(int(ua<(qa if keep else .5)),pb,buy,tie,single)
                cases = correct1 if keep else correct0
                paid = int(cases==10) if grant==3 else (cases/n)*int(grant>0)
                ts[g] += win+paid-.13*keep
                if g==ta:
                    total += paid
        metrics[date,:] = (h,l,s[1],s[2],fee*(s[1]+s[2]),gain,hits/SAMPLES,
                           total/SAMPLES,.04*h-.02*l,gain-.13*(h+l))
        reproduce(t,ts,4)
        reproduce(s,ss,3)
    return metrics


def run(key):
    def seed(path):
        return int(np.random.SeedSequence([598827,key,path]).generate_state(1)[0])
    t,s = start()
    history(seed(1),t,s,OLD,144)
    history(seed(2),t,s,GAP,T)
    # Share streams for matched policies. Cases may diverge after reproduction.
    return {name:challenge(seed(3),t.copy(),s.copy(),*protocol)
            for name,protocol in STUDIES.items()}


def verify():
    # Enumerate all potential outcomes. The law of appointments agrees,
    # even though coupled outcomes may differ on the same tie coin.
    for a in (0,1):
        for b in (0,1):
            for want in (0,1,2):
                assert sum(hire(a,b,want,c,1) for c in (0,1))==sum(
                           hire(a,b,want,c,0) for c in (0,1))
    assert (9**10-5**10)*100 > 33*10**10
    assert (7**10-5**10)*100 < 3*10**10
    assert POP==2048 and SAMPLES==256


def collect(keys):
    samples = []
    for key in keys:
        for name,a in run(key).items():
            assert np.isfinite(a).all()
            for stage,end in [('paid',RELEASE),('later',RELEASE+T)]:
                r = dict(zip(LABELS,a[end-WINDOW:end].mean(0)))
                samples.append(dict(index=key,name=name,stage=stage,**r))
    return samples


def display(rows):
    for n in STUDIES:
        for st in ('paid','later'):
            a = np.array([[r[k] for k in LABELS] for r in rows if r['name']==n and r['stage']==st])
            print(n,st,a[:,[0,1,2,5,7,9]].mean(0).round(4),sum(a[:,2]>.80))


def evaluate(root,rows,keys):
    def x(name,column='pass',stage='later'):
        data = [r for r in rows if r['name']==name and r['stage']==stage]
        assert [r['index'] for r in data]==list(keys)
        return np.array([r[column] for r in data])
    checks = []
    def trial(name,event,rate):
        checks.append((name,event.astype(int),'>',rate,True))
    trial('conditional',(x('perfect')>.80)&(x('ordinary')<.10)&(x('mean')<.10),.82)
    trial('sorting',(x('perfect','keep_L','paid')<.12)&(x('perfect','keep_H','paid')>.90)
          &(x('mean','keep_L','paid')>.90),.78)
    trial('cheaper',(x('single')>.80)&(x('expensive')<.10)&(x('discount')>.80),.75)
    trial('universal',(x('uninformed')>.80)&(x('uninformed','keep_L')>.80)
          &(x('no_course')<.10),.62)
    trial('pupils',(x('single','gain')-x('uninformed','gain')>.012)
          &(x('uninformed','keep_L')-x('single','keep_L')>.60),.60)
    trial('lapse',(x('temporary')-x('uninformed_temporary')>.60),.50)
    means(root,'bonus',rows,['name','stage'])
    grade(root,'challenge',checks,keys)


if __name__=='__main__':
    target = Path(sys.argv[1])
    keys = range(2000,2128)
    verify()
    rows = collect(keys)
    evaluate(target,rows,keys)
    display(rows)
