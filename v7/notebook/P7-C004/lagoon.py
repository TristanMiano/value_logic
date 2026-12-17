"""A continuing ecology. Inherited learning rules, resource use and reproduction.

One place holds one adult. Each day it samples three feeding opportunities.
Stocks and local fertility persist across births. Metabolic returns enter
competition for vacancies. Evolved rewards teach preferences for food cues.
"""
from pathlib import Path
from typing import NamedTuple
import numpy as np
from numba import njit

PLANTS = 16
DIMS = 8
TYPES = ('fixed','reversible','separate')
SIZE = 8
SITES = 24


class World(NamedTuple):
    traits: np.ndarray
    sense: np.ndarray
    calendar: np.ndarray
    income: np.ndarray
    offers: np.ndarray
    shocks: np.ndarray
    noise: np.ndarray
    lottery: np.ndarray
    breed: np.ndarray
    floods: np.ndarray
    replace: np.ndarray
    mutate: np.ndarray


class Life(NamedTuple):
    reward: np.ndarray
    reader: np.ndarray
    rate: np.ndarray
    explore: np.ndarray
    family: np.ndarray
    depth: np.ndarray
    memory: np.ndarray
    slope: np.ndarray
    age: np.ndarray
    credit: np.ndarray
    stock: np.ndarray
    fertility: np.ndarray


class Terms(NamedTuple):
    # Zero fixes the initial reader family. One allows inheritance with mutation.
    adaptive: int = 0
    club: float = .9
    quality: float = .75
    reinvest: float = .55
    fee: float = .025
    receipt: float = .035
    birth: float = .027
    flood: float = .003
    neutral: int = 0
    variation: float = .055
    deplete: float = .18
    learning: int = 1
    message: float = 0.
    erase: int = 0


def fields(seed):
    # Continuous species traits near a balanced orthogonal design. Scale each
    # trait to maximum absolute value one and hide them in a rotated event alphabet.
    from scipy.linalg import hadamard
    g = np.random.default_rng([61367,seed])
    signs = g.choice((-1.,1.),size=DIMS)
    x = hadamard(PLANTS)[:,[1,2,4,8,5,6,7,11]]*signs
    x = x+g.normal(0,.20,size=x.shape)
    x -= x.mean(0)
    x /= abs(x).max(0)
    return x[g.permutation(PLANTS)]


def rotation(seed):
    g = np.random.default_rng([1525,seed])
    q,r = np.linalg.qr(g.normal(size=(DIMS,DIMS)))
    return q*np.sign(r.diagonal())


def world(k,days=3600,food=.15,trade=.50,care=.12,era=12,run=0,history=0,
          language=0,remap=0,places=SITES):
    # Daily external circumstances addressed independently of choices.
    seed = [3317,k,run,history]
    g = np.random.default_rng(seed)
    traits = fields(k)
    q = rotation(k+100003*language)
    sense = traits@q
    if remap:
        sense = sense[np.random.default_rng([5134,k,remap]).permutation(PLANTS)]
    # Marketable resources and who tends them. A fixed environmental law.
    income = 1.+food*traits[:,0,None]+trade*traits[:,1,None]*np.array([1.,-1.])
    income -= care*(traits[:,2:3]+1)/2
    assert income.min()>0
    n = places*SIZE
    if era>0:
        start = g.integers(0,2*era,size=places)
        season = ((np.arange(days)[:,None]+start)//era%2).astype(np.int8)
    else:
        season = np.full((days,places),int(era<0),np.int8)
    # Sample three distinct patches of food in a uniformly random order.
    a = g.integers(PLANTS,size=(days,n),dtype=np.int8)
    b = g.integers(PLANTS-1,size=(days,n),dtype=np.int8)
    b += b>=a
    c = g.integers(PLANTS-2,size=(days,n),dtype=np.int8)
    c += c>=np.minimum(a,b)
    c += c>=np.maximum(a,b)
    menus = np.stack([a,b,c],2)
    assert (np.diff(np.sort(menus,axis=2),axis=2)>0).all()
    return World(traits,sense,season,income,menus,
                 g.random((days,n,3),dtype='f'),
                 g.standard_normal((days,n,2),dtype='f'),
                 g.random((days,n),dtype='f'),
                 g.integers(0,n,size=(days,n,4),dtype=np.int32),
                 g.random((days,places),dtype='f'),
                 g.integers(0,places,size=(days,places,3),dtype=np.int32),
                 g.integers(0,2**30,size=days,dtype=np.int32))


def unit(x):
    return x/np.linalg.norm(x,axis=-1,keepdims=True)


def start(k,mode=0,run=0,places=SITES,dimensions=DIMS):
    n = places*SIZE
    g = np.random.default_rng([9530,k,run])
    reader = g.integers(0,3,size=n) if mode<0 else np.full(n,mode,int)
    return Life(unit(g.normal(size=(n,dimensions))),reader,
                g.uniform(.25,.90,n),g.uniform(.0,.22,n),np.arange(n),
                np.zeros(n,int),np.zeros((n,2,PLANTS)),np.zeros((n,2)),
                np.zeros(n,int),np.full(n,.85),np.ones((places,PLANTS)),
                np.full(places,.5))


def clone(h):
    return Life(*(x.copy() for x in h))


@njit(cache=True)
def action(h,person,season,menu,stock,shock,quality):
    mode = h.reader[person]
    m = len(menu)
    if shock[0]<h.explore[person]:
        return menu[int(m*shock[1])]
    loc = season if mode==2 else 0
    sign = -1. if mode==1 and h.slope[person,season]<0 else 1.
    scale = 1. if mode==2 else .50
    best = -1.e6
    result = -1
    offset = int(m*shock[1])
    for j in range(m):
        plant = menu[(j+offset)%m]
        q = h.memory[person,loc,plant]
        val = max(.05,1.+scale*sign*q)
        val *= 1.+quality*(stock[plant]-1.)
        if val>best:
            best = val
            result = plant
    return result


@njit(cache=True)
def learn(h,w,terms,t,i,p,s):
    e = 0.
    for j in range(h.reward.shape[1]):
        e += h.reward[i,j]*w.sense[p,j]
    # Taste and energy are different observations, both about a unit before congestion.
    cue = e+.10*w.noise[t,i,0]
    receipt = w.income[p,s]-1.+.06*w.noise[t,i,1]
    h.slope[i,s] = .87*h.slope[i,s]+cue*receipt
    r = h.rate[i]
    loc = s if h.reader[i]==2 else 0
    lesson = receipt if h.reader[i]==2 else cue
    h.memory[i,loc,p] += r*(lesson-h.memory[i,loc,p])


@njit(cache=True)
def offspring(h,i,terms):
    a = h.reward[i].copy()
    total = 0.
    for j in range(len(a)):
        a[j] += terms.variation*np.random.randn()
        total += a[j]**2
    rate = h.rate[i]
    explore = h.explore[i]
    if terms.learning:
        rate = min(.99,max(.02,rate+.049*np.random.randn()))
        explore = min(.5,max(0.,explore+.022*np.random.randn()))
    if terms.adaptive and np.random.random()<.025:
        mode = np.random.randint(3)
    else:
        mode = h.reader[i]
    return a/np.sqrt(total),rate,explore,mode


@njit(cache=True)
def tick(h,w,terms,t,book,transfer=None):
    n = len(h.age)
    places = len(h.fertility)
    local = np.zeros(places)
    code = np.zeros(places)
    demand = np.zeros_like(h.stock)
    chosen = np.empty(n,np.int32)
    # Simultaneous harvest. Scarce stocks shared among this day's visitors.
    for i in range(n):
        site = i//SIZE
        s = w.calendar[t,site]
        p = action(h,i,s,w.offers[t,i],h.stock[site],w.shocks[t,i],terms.quality)
        chosen[i] = p
        demand[site,p] += 1
    for i in range(n):
        site = i//SIZE
        s = w.calendar[t,site]
        p = chosen[i]
        scale = 1.+terms.reinvest*(h.fertility[site]-.5)
        if transfer is not None:
            scale = 1.+terms.reinvest*(transfer.value[i]-.5)
        available = min(1.,h.stock[site,p]/(terms.deplete*demand[site,p]+1.e-9))
        factor = scale*available*(1.+terms.quality*(h.stock[site,p]-1.))
        receipt = w.income[p,s]*factor
        if h.reader[i]==1:
            receipt -= terms.fee
        if h.reader[i]==2:
            receipt -= terms.receipt
        h.credit[i] += .10*(receipt-h.credit[i])
        h.age[i] += 1
        learn(h,w,terms,t,i,p,s)
        local[site] += h.credit[i]/SIZE
        code[site] += (1.+w.traits[p,2])/(2*SIZE)
        book[0] += receipt
        book[1] += w.traits[p,0]
        book[2] += w.traits[p,1]*(1-2*s)
        book[3] += w.traits[p,2]
        book[4] += w.traits[p,3]
        book[5] += w.income[p,s]
        book[6] += h.reader[i]==1 and h.slope[i,s]<0
        book[7] += factor
        book[10+p] += 1
    for site in range(places):
        h.fertility[site] += .10*(code[site]-h.fertility[site])
        for p in range(PLANTS):
            now = max(0.,h.stock[site,p]-terms.deplete*demand[site,p])
            h.stock[site,p] = min(1.,now+.19*(1.-now))
    if transfer is not None:
        for i in range(n):
            conduct = 0.
            for j in transfer.sources[i]:
                conduct += (1.+w.traits[chosen[j],2])/(2*len(transfer.sources[i]))
            transfer.value[i] += .10*(conduct-transfer.value[i])
    # Individuals contest vacancies. Occasional local losses open a patch to
    # recolonization from one other site, based on its average prosperity.
    np.random.seed(w.mutate[t])
    born = []
    for site in range(places):
        flooded = w.floods[t,site]<terms.flood
        source = site
        if flooded:
            source = w.replace[t,site,0]
            for q in w.replace[t,site,1:]:
                if not terms.neutral and local[q]>local[source]:
                    source = q
        for i in range(site*SIZE,(site+1)*SIZE):
            if not flooded and w.lottery[t,i]>=terms.birth:
                continue
            same = flooded or w.shocks[t,i,2]<terms.club
            j = -1
            for coord in w.breed[t,i]:
                candidate = source*SIZE+coord%SIZE if same else coord
                if j<0 or (not terms.neutral and h.credit[candidate]>h.credit[j]):
                    j = candidate
            born.append((i,j))
    # Make all descents simultaneous. Genetic memory of a rule survives,
    # observed scores themselves reset unless the message experiment is on.
    cache = []
    for i,j in born:
        gene,rate,explore,reader = offspring(h,j,terms)
        # For the activation test discard only a previously unused score.
        # Draws are paired for the erased and sham branches.
        if terms.erase>0 and h.reader[j]==2 and reader!=2:
            draw = np.random.randn(h.reward.shape[1])
            if terms.erase==1:
                gene = draw/np.sqrt(np.sum(draw**2))
        cache.append((gene,rate,explore,reader,h.family[j],h.depth[j]+1,
                      h.memory[j].copy(),h.slope[j].copy()))
        book[8] += h.credit[j]
        book[9] += 1
    for k in range(len(born)):
        i,j = born[k]
        gene,rate,explore,reader,fam,depth,memory,slope = cache[k]
        h.reward[i] = gene
        h.rate[i] = rate
        h.explore[i] = explore
        h.reader[i] = reader
        h.family[i] = fam
        h.depth[i] = depth
        h.age[i] = 0
        h.credit[i] = .85
        h.memory[i] = terms.message*memory
        h.slope[i] = terms.message*slope


@njit(cache=True)
def play(h,w,terms,start,stop):
    book = np.zeros(10+PLANTS)
    for t in range(start,stop):
        tick(h,w,terms,t,book)
    book /= ((stop-start)*len(h.age))
    return book
