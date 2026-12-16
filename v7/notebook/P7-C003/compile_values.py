"""Choose a future practical criterion from raw chance descriptions.

P7-C003. Codex (GPT-6). No flags for equality, information, beneficiary
count or the downstream technology enter the expression alphabet.
"""
from itertools import product
from dataclasses import dataclass
import numpy as np

GRID = np.array(list(product(np.linspace(0,1,5), repeat=3)))
N = len(GRID)
BASE = GRID.T
H = .10
ALPHA = .8
SYMBOL = ('-', '*', '+', '>', '<', '~')


def shifts(y):
    return y - y.mean(axis=-1,keepdims=True)


def chances(states=GRID):
    x,y,z = states.T
    return np.stack([1-(1-x)*(1-y)*(1-z), x*y+x*z+y*z-2*x*y*z,x*y*z])


def panel(seed, law, repeats):
    """Randomly assign a project and a rank requirement. Keep only outcomes."""
    gen = np.random.default_rng(seed)
    kind = gen.choice(3,(repeats,N),p=law)+1
    wins = (gen.random((repeats,N,3)) < GRID).sum(axis=-1)
    return (wins>=kind).mean(axis=0)


def instruction(op, a, b):
    if op==0:
        return 1-a
    if op==1:
        return a*b
    if op==2:
        return (a+b)/2
    if op==3:
        return np.maximum(a,b)
    if op==4:
        return np.minimum(a,b)
    return abs(a-b)


def desc(op, a, b):
    return '-' + a if op==0 else SYMBOL[op]+a+b


def proposal(rng, terms, budget, grammar=None):
    """Invent instructions by composition in random registers.

    Each argument comes from a raw input or a previous instruction.
    A syntax bound prevents accidental runaway expansions. Previous terms
    are available, but can be forgotten or modified.
    """
    raw = ['a','b','c'] + [t.word for t in terms]
    z = len(raw)
    A = np.empty((z+budget,N))
    A[:3] = BASE
    for i,t in enumerate(terms):
        A[i+3] = t.feature
    ids = np.arange(z,z+budget)[:,None]
    src = (rng.random((budget,2))*ids).astype(int)
    for k in (0,1):
        bias = rng.random(budget)<.3
        src[bias,k] = rng.integers(0,3,bias.sum())
    ops = rng.choice(6,budget,p=grammar)
    for j in range(budget):
        u,v = src[j]
        op = ops[j]
        if len(raw[u])>32:
            u %= 3
        if len(raw[v])>32:
            v %= 3
        raw.append(desc(op,raw[u],raw[v]))
        A[j+z] = instruction(op,A[u],A[v])
    return A, raw


@dataclass
class Term:
    word: str
    feature: np.ndarray
    weight: float
    typed: bool


def value(terms):
    y = np.zeros((2,N))
    for t in terms:
        y[int(t.typed):] += t.weight*t.feature
    return shifts(y)


def returns(y, target, freq=ALPHA):
    # x uniform [-1,1]. Expected gain over the founder's immediate
    # choices for all ordered pairs including ties. y and target centered.
    by_case = (y*(target-.5*y)).mean(axis=-1)
    return (1-freq)*by_case[...,0]+freq*by_case[...,1]


def best(terms, A, raw, target, cost, gate, freq, step):
    """Compare keeping, discarding everything, deleting one and adding.

    Use the coefficients of payoff on this set of assignments to locate
    its maximum. Equivalently use its values at zero and two endpoints.
    """
    inc = value(terms)
    alternatives = [terms, []]+[terms[:i]+terms[i+1:] for i in range(len(terms))]
    scores = [float(returns(value(alt),target,freq)) for alt in alternatives]
    best_j = int(np.argmax(scores))
    top, selected = scores[best_j],alternatives[best_j]
    change = ('keep' if best_j==0 else 'clear' if best_j==1 else 'drop')
    delta = shifts(A)
    norm = (delta*delta).mean(axis=1)
    # A newly compiled instruction can be general or restricted to
    # commissioned cases. A specialization costs a one-time assessment fee.
    for pre, basis in ((inc,terms),(np.zeros_like(inc),[])):
        origin = returns(pre,target,freq)
        resid = target-pre
        global_margin = (1-freq)*resid[0]+freq*resid[1]
        for cond in (False,True) if gate else (False,):
            y = freq*resid[1] if cond else global_margin
            linear = (delta*y).mean(axis=1)
            quadratic = norm*(freq if cond else 1.)
            coeff = np.clip(linear/np.maximum(1e-18,quadratic),-step,step)
            trial = origin+coeff*(linear-.5*coeff*quadratic)-cond*cost
            i = np.argmax(trial)
            if trial[i] > top+1e-14:
                selected = basis+[Term(raw[i],A[i].copy(),coeff[i],cond)]
                top = trial[i]
                change = ('add' if basis else 'write') + ('_if' if cond else '')
    check = returns(value(selected),target,freq)-cost*change.endswith('_if')
    assert abs(check-top)<1e-12
    return selected,change,top


def develop(seed, sequence, who='current', budget=96, repeats=6,
            cost=.00008, gate=True, freq=ALPHA, step=H, grammar=None,
            start=None, supplied=None):
    terms = [] if start is None else list(start)
    path = [(terms,'begin',0.)]
    for age,law in enumerate(sequence):
        gen = np.random.default_rng([479139,seed,age])
        extras = [] if supplied is None else supplied[age]
        A, raw = proposal(gen,terms+extras,budget,grammar)
        target = value(terms) if who=='current' else np.zeros((2,N))
        if law is not None:
            target[1] += step*shifts(panel([85573,seed,age],law,repeats))
        terms,action,gain = best(terms,A,raw,target,cost,gate,freq,step)
        assert np.ptp(value(terms),axis=1).max()<=1+1e-9
        path.append((terms,action,gain))
    return path
