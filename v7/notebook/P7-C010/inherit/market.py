"""P7-C010 · Preserving an old judgment as a test of a new teacher. Codex GPT-6."""
from pathlib import Path
import sys
from time import perf_counter
from typing import NamedTuple
import numpy as np
from numba import njit

POP = 2048
BETA = 5.
MUT = .002
SAMPLES = 256
T = 240
WINDOW = 48


class Regime(NamedTuple):
    old: int = 0         # apply the old skill to productive cases
    knows: int = 1       # mentors know their own old aptitude
    link: int = 1        # +1 aligned, -1 crossed, 0 independent
    grant: float = 0.    # extra contract per independent old question right
    cost: float = .13    # maintaining the old skill
    fee: float = .027    # jointly test both mentors
    direct: int = 0      # can pay .009 instead for one new test on each
    mandatory: int = 0   # all forced to maintain the old skill


OLD = Regime(old=1, link=0, grant=2., cost=.06)
LINK = Regime()
GAP = Regime(link=0)
ARMS = {
    'linked': LINK,
    'cheap': Regime(cost=.06),
    'ignorant': Regime(knows=0),
    'gap': GAP,
    'alternative': Regime(direct=1),
    'aligned': Regime(fee=.005),
    'opposed': Regime(link=-1,fee=.005),
    'required': Regime(link=-1,fee=.005,mandatory=1),
}
PULSES = {'zero': (0.,144), 'modest': (.45,144), 'large': (.90,144),
          'short': (.45,80), 'long': (.45,280), 'brief': (.90,72)}
COLS = ('none','low','high','both','skip','pass','fail','newpass','newfail',
        'keepH','keepL','retained','audits','current','advantage','yield',
        'bill','seller','learner','hits','fees','investment')


@njit(cache=True)
def draw(prob, j):
    x = np.random.random()
    for i in range(j):
        x -= prob[i]
        if x < 0.:
            return i
    return j-1


@njit(cache=True)
def reproduce(pop, gain, j):
    # A lineage earns its score from actual cases. A missing lineage can
    # return only by mutation. Sample an entire generation of replacements.
    p = np.empty(j)
    for i in range(j):
        p[i] = pop[i]*np.exp(BETA*gain[i]/SAMPLES)
    p *= (1.-MUT)/p.sum()
    p += MUT/j
    left = POP
    mass = 1.
    for i in range(j-1):
        n = np.random.binomial(left,min(1.,p[i]/mass))
        pop[i] = n/POP
        left -= n
        mass -= p[i]
    pop[j-1] = left/POP


@njit(cache=True)
def examine(q, positive, tie):
    # q is the difference between two success indicators. Return 1 for A.
    if q == 0:
        return tie
    return int((q>0)==positive)


@njit(cache=True)
def tournament(teachers, students, rule):
    ts = np.zeros(4)
    ss = np.zeros(5)
    hits, bills, upkeep = 0., 0., 0.
    count = 5 if rule.direct else 3
    for _ in range(SAMPLES):
        skill = np.empty(2,np.int64)
        value = np.empty(2)
        service = np.empty(2)
        report = np.empty(2,np.int64)
        target = np.empty(2,np.int64)
        case = np.empty(2,np.int64)
        prepare = np.empty(2,np.int64)
        for i in range(2):
            a = int(np.random.random()<.5)
            signal = a if rule.knows else int(np.random.random()<.5)
            skill[i] = signal
            if rule.link:
                b = a if rule.link==1 else 1-a
            else:
                b = int(np.random.random()<.5)
            value[i] = .2+.2*a
            service[i] = .55+.4*b
            gene = draw(teachers,4)
            keep = 1 if rule.mandatory else ((gene >> signal)&1)
            prepare[i] = keep
            # Shared uniforms let us evaluate every eligible policy on the
            # same cases. Demonstrations and paid cases are distinct.
            u = np.random.random()
            if not i:
                probe = u
            report[i] = int(u < .5+keep*value[i])
            target[i] = int(np.random.random() < service[i])
            q = .5+keep*value[i] if rule.old else service[i]
            case[i] = int(np.random.random() < q)

        buyer = draw(students,count)
        tie = int(np.random.random()<.5)
        for j in range(count):
            if j==0:
                hire,fee = tie,0.
            elif j<=2:
                hire = examine(report[0]-report[1],j==1,tie)
                fee = rule.fee
            else:
                hire = examine(target[0]-target[1],j==3,tie)
                fee = .009
            result = case[1-hire]
            ss[j] += (6. if rule.old else 1.)*result-fee
            if j==buyer:
                hits += result
                bills += fee
                chosen = hire

        # Evaluate A replaced by any policy. The school earns one per
        # appointment, plus any separate old service contract, less upkeep.
        bill = np.random.random()
        for j in range(4):
            keep = 1 if rule.mandatory else (j >> skill[0])&1
            if 1<=buyer<=2:
                offered = int(probe < .5+keep*value[0])
                win = examine(offered-report[1],buyer==1,tie)
            else:
                win = chosen
            ts[j] += win + rule.grant*int(bill<.5+keep*value[0])-rule.cost*keep
        upkeep += rule.cost*prepare[0]
    return ts,ss,hits,bills,upkeep


@njit(cache=True)
def history(seed, teachers, students, rule, generations):
    np.random.seed(seed)
    out = np.empty((generations,22))
    for g in range(generations):
        out[g,:4] = teachers
        out[g,4:9] = students
        h,l = teachers[2]+teachers[3],teachers[1]+teachers[3]
        if not rule.knows:
            h,l = (h+l)/2,(h+l)/2
        if rule.mandatory:
            h,l = 1.,1.
        out[g,9:12] = h,l,(h+l)/2
        aud,now = students[1]+students[2],students[3]+students[4]
        out[g,12:14] = aud,now
        # Diagnostics only. No expected-value calculations enter reproduction.
        if rule.old:
            spread = 6.*(.5*(h*.16+l*.04)-(.2*h+.1*l)**2)
        else:
            spread = .1*rule.link*(.4*h-.2*l)
        out[g,14] = spread
        out[g,15] = spread*(students[1]-students[2])+.04*(students[3]-students[4])
        out[g,16] = rule.fee*aud+.009*now
        ts,ss,hits,fees,up = tournament(teachers, students, rule)
        out[g,17] = (teachers@ts)/SAMPLES
        out[g,18] = (students@ss)/SAMPLES
        out[g,19:22] = hits/SAMPLES, fees/SAMPLES, up/SAMPLES
        reproduce(teachers,ts,4)
        reproduce(students,ss,3+2*rule.direct)
    return out


def start():
    return np.full(4,.25), np.array([.5,.25,.25,0.,0.])


def run(key):
    traces = {}
    def stage(label,state,rule,path,length=T):
        (t,s) = (p.copy() for p in state)
        seed = int(np.random.SeedSequence([271861,key,path]).generate_state(1)[0])
        a = history(seed,t,s,rule,length)
        assert np.allclose(a[:,:4].sum(1),1.) and np.allclose(a[:,4:9].sum(1),1.)
        assert np.all(np.isfinite(a))
        traces[label] = a
        return t,s
    stock = stage('old',start(),OLD,1,144)
    for i,(name,w) in enumerate(ARMS.items()):
        final = stage(name,stock,w,10+i)
        if name=='gap':
            bank = final
    stage('cold',start(),LINK,30)
    stock = {}
    for label,(b,nt) in PULSES.items():
        ready = stage(label+'_grant',bank,Regime(grant=b),40,nt)
        stock[label] = ready
        stage(label,ready,LINK,41)
    # Restore either species from the counterpart with no incentive, or
    # exchange which aptitude a school trains, preserving the total exactly.
    t,s = stock['modest']
    u,v = stock['zero']
    stage('teachers',(t,v),LINK,41)
    stage('students',(u,s),LINK,41)
    stage('swap',(t[[0,2,1,3]],s),LINK,41)
    return traces


def console(blocks):
    print('last-window averages')
    for k in blocks[0]:
        a = np.stack([x[k][-WINDOW:].mean(0) for x in blocks])
        print(f'{k:<14}', np.round(a[:,[9,10,5,6,13,14]].mean(0),4),
              'net', round((a[:,15]-a[:,16]).mean(),4),
              'active', sum(a[:,12]>.5))


if __name__=='__main__':
    root = Path(sys.argv[1])
    root.mkdir(exist_ok=True,parents=True)
    tic = perf_counter()
    blocks = []
    for key in range(int(sys.argv[2]),int(sys.argv[3])):
        traces = run(key)
        np.savez_compressed(root/f'lineage{key}.npz',**traces)
        blocks.append({k:v[-WINDOW:].copy() for k,v in traces.items()})
    console(blocks)
    print('Elapsed',round(perf_counter()-tic,3))
