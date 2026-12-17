"""A finite state learner. The interface is reset, enter a string, receive a bill.
The learner sees no quantities from the simulator, including the state count.
"""
from dataclasses import dataclass
import random


class Queries:
    def __init__(self, supplier):
        self._run=supplier
        self.ledger={}
        self.length=0

    def __call__(self,s):
        if s not in self.ledger:
            self.length+=len(s)
            self.ledger[s]=self._run(s)
        return self.ledger[s]

    @property
    def cost(self):
        return len(self.ledger)


@dataclass
class Machine:
    words: list    # access strings
    go: list       # transition rows
    bills: list

    def run(self,w,q=0):
        for a in w:
            q=self.go[q][a]
        return q

    def __call__(self,w):
        return self.bills[self.run(w)]


class School(Machine):
    """Classify histories by chosen future billing experiments."""
    def __init__(self,letters,ask):
        super().__init__([b''],[[0]*letters],[ask(b'')])
        self.letters=letters
        self.ask=ask
        self.prefix=[bytes([a]) for a in range(letters)]
        self.back=[{(0,a) for a in range(letters)}]
        self.questions={}   # binary discrimination tree. Split by a bill, others go left.
        self.nodes=[0]
        self.tests=set()

    def classify(self,s):
        q=0
        while q in self.questions:
            tail,value,left,right=self.questions[q]
            q=right if self.ask(s+tail)==value else left
        return self.nodes[q]

    def edge(self,i,a):
        target=self.classify(self.words[i]+self.prefix[a])
        self.go[i][a]=target
        self.back[target].add((i,a))

    def refine(self,w):
        """Binary counterexample decomposition, then split exactly one leaf."""
        end=self.run(w)
        if self.bills[end]==self.ask(w):
            return False
        lo,hi=0,len(w)
        ix=0
        base=self.ask(w)
        while hi-lo>1:
            t=(lo+hi)//2
            mid=self.run(w[lo:t],ix)
            if self.ask(self.words[mid]+w[t:])==base:
                lo,ix=t,mid
            else:
                hi,end=t,mid
        assert end==self.go[ix][w[lo]]
        s=self.words[ix]+w[lo:hi]
        dist=w[hi:]
        x=self.ask(s+dist)
        assert x!=self.ask(self.words[end]+dist)
        n=len(self.words)
        leaf=self.nodes.index(end)
        self.nodes[leaf]=None
        self.questions[leaf]=(dist,x,len(self.nodes),len(self.nodes)+1)
        self.nodes.extend([end,n])
        self.tests.add(dist)
        self.words.append(s)
        self.go.append([-1]*self.letters)
        self.bills.append(self.ask(s))
        self.back.append(set())
        for i,a in sorted(self.back[end]):
            if self.ask(self.words[i]+self.prefix[a]+dist)==x:
                self.back[end].remove((i,a))
                self.go[i][a]=n
                self.back[n].add((i,a))
        for a in range(self.letters):
            self.edge(n,a)
        return True


def trial(rng,school,menu,limit):
    a=school.letters
    if menu=='market':
        return bytes(rng.choices(range(a),k=rng.randint(1,limit)))
    start=rng.choice(school.words)
    if menu=='local':
        return start+bytes(rng.choices(range(a),k=rng.randint(1,limit)))
    if menu=='pulse':
        return start+bytes([rng.randrange(a)])+bytes([rng.randrange(a)])*rng.randrange(limit)
    if menu=='feedback':
        suffix=rng.choice(sorted(school.tests)) if school.tests and rng.random()<.7 else b''
        return start+bytes(rng.choices(range(a),k=rng.randint(1,min(3,limit))))+suffix
    raise ValueError(menu)


def train(letters,ask,strategy,limit,seed,targets):
    """Score the last completed model at each cap. Offers drawn with replacement.
    A duplicate costs no additional query. A budget includes all refining probes.
    A fixed draw limit guards against an exhausted question pool.
    """
    rng=random.Random(seed)
    loop=School(letters,ask)
    num=0
    last=None
    index=0
    def snapshot():
        return (Machine(loop.words.copy(),[u.copy() for u in loop.go],
                        loop.bills.copy()),ask.cost,ask.length,num,len(loop.tests))
    # The work since the last completed split can affect the next search.
    while index<len(targets) and num<max(targets)*3:
        if last is None:
            last=snapshot()
        word=trial(rng,loop,strategy,limit)
        num+=1
        changed=loop.refine(word)
        while index<len(targets) and ask.cost>targets[index]:
            yield last
            index+=1
        if changed:
            last=None
        else:
            last=(last[0],ask.cost,ask.length,num,last[4])
    while index<len(targets):
        yield snapshot()
        index+=1


def columns(letters,tails,ask):
    """A separate approach: close the access table under extensions.
    Ask every retained future test of each new history.
    """
    words=[b'']
    probes=[bytes([a]) for a in range(letters)]
    def row(w):
        return tuple(ask(w+tail) for tail in tails)
    key={row(b''):0}
    bills=[ask(b'')]
    go=[]
    for w in words:
        new=[]
        for x in probes:
            r=row(w+x)
            if r not in key:
                key[r]=len(words)
                words.append(w+x)
                bills.append(ask(w+x))
            new.append(key[r])
        go.append(new)
    return Machine(words,go,bills)


def iterative(letters,ask,policy,limit,seed,include=None):
    """Try a growing set of probes. There is no state count or test oracle."""
    tails=[b'']
    rng=random.Random(seed)
    alphabet=list(range(letters))
    rng.shuffle(alphabet)
    for t in range(limit+1):
        if t:
            if policy=='repeat':
                tails.extend(bytes([a])*t for a in alphabet)
            elif policy=='scatter':
                tails.extend(bytes(rng.choices(alphabet,k=t)) for _ in alphabet)
            elif policy=='jump':
                tails.extend(bytes([a])*(1<<(t-1)) for a in alphabet)
            elif policy=='unary':
                tails.append(bytes([alphabet[0]])*t)
            else:
                raise ValueError(policy)
        if include is None or t in include:
            m=columns(letters,tails,ask)
            yield m,ask.cost,ask.length,t,len(tails)
