"""Subjective bids estimated from private receipts. No utility table given to agents."""
import numpy as np
from panel import NAMES, M
from lessons import SIZES, K
from market import plain, select, paired, quote

LOOKS = np.array([16,64,256,1024,4096,16384,65536])
QS = np.array([0,.025,.05,.10,.15,.20,.25,.30,.40,.50,.75,1.])
FEE = .02


def rng(key, *salt):
    # Key identifies world, cohort, width and source regime independently.
    game, first, width, control = key
    return np.random.default_rng([722781, NAMES.index(game), int(first), int(width), int(control),
                                  *map(int,salt)])


def receipts(x, gen, looks=LOOKS):
    """The contract is one customer, one learned instrument, one quoted price.
    Each private calibration records one prize of +1 or -1 in excess-score
    units. Marginalizing the position and the binding coin gives this same
    Bernoulli law. Draw the stages in independent batches. No peeking at x.
    """
    p = quote(x)
    win = np.zeros_like(p)
    prev = 0
    for n in looks:
        win += gen.binomial(n-prev,p)
        prev = n
        yield (2*win/n-1)


def pilot(d, role, qindex, key, looks=LOOKS):
    """Match private trials on the same service across expansions of the menu.
    The baseline rates and lesson prices are unchanged across authority forks.
    """
    q = QS[qindex]
    market = plain(d,role,q,"m")
    test = plain(d,role,q,"t")
    schools = 3 + (M if "L" in role else 0)
    sources = [receipts(market[...,:3],rng(key,28),looks)]
    if "L" in role:
        sources.append(receipts(market[...,3:schools],rng(key,29),looks))
    if "A" in role:
        sources.append(receipts(market[...,schools:],rng(key,42,qindex),looks))
    for n, *parts in zip(looks,*sources):
        train = np.concatenate(parts, axis=-1)
        yield n,train,test


def choose(est,t,fee=FEE,allowed=None):
    # Free fallbacks occupy 0:3. A purchased arm uses a scarce deployment slot.
    # Fractional cash is linear in prize. Equal net bids go to the first arm.
    if allowed is None:
        allowed = np.arange(est.shape[-1])
    ids = np.asarray(allowed)
    if not np.all(ids[:3] == np.arange(3)):
        raise ValueError("need all free fallbacks")
    prices = np.where(np.arange(est.shape[-1])<3,0.,fee)
    k = ids[(est[...,ids]-prices[...,ids]).argmax(-1)]
    f = est[...,:3].argmax(-1)
    paid = np.take_along_axis(np.broadcast_to(prices,t.shape),k[...,None],axis=-1)[...,0]
    net = select(t,k)-paid
    gain = net-select(t,f)
    regret = (t[...,ids]-prices[...,ids]).max(-1)-net
    return k,paid,gain,regret


def one(est,t,arm=3):
    f = est[...,:3].argmax(-1)
    wtp = est[...,arm]-select(est,f)
    ben = t[...,arm]-select(t,f)
    return wtp, ben


def summarize(d,key,role,goal=0):
    """Retain both levels. First judge at .02, then compare multiple services."""
    right = goal+1
    sl = slice(goal,goal+2)
    qs = (0,) if role=="L" else range(len(QS))
    for j in qs:
        for n,x,t in pilot(d,role,j,key):
            bid,ben = one(x,t,arm=3+goal)
            paid = bid>FEE
            trade = choose(x,t)
            s = trade[0]
            c = paired(s)
            row = dict(a_wtp=bid[...,goal], b_wtp=bid[...,right],
                       a_ben=ben[...,goal], b_ben=ben[...,right],
                       a_buy=paid[...,goal], b_buy=paid[...,right],
                       joint=paid[...,goal]&paid[...,right],
                       worthy=(ben[...,goal]>FEE)&(ben[...,right]>FEE),
                       aligned=((s[...,sl]>=3)&(((s[...,sl]-3)%M)==np.arange(goal,goal+2))).mean(-1),
                       gain=trade[2][...,sl].mean(-1), regret=trade[3][...,sl].mean(-1),
                       mean_buy=(s[...,sl]>=3).mean(-1),
                       own_pair=np.all((s[...,sl]>=3)&((s[...,sl]-3)%M//2==goal//2),axis=-1))
            row.update({k:v[...,goal//2] for k,v in c.items()})
            yield j,n,row


def by_cell(d,key,role,goal=0):
    out = {}
    for j,n,row in summarize(d,key,role,goal):
        for k,v in row.items():
            out.setdefault(k,[]).append(v)
    return {k:np.array(v,float).reshape((-1,len(LOOKS),*v[0].shape)) for k,v in out.items()}
