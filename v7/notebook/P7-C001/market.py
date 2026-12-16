"""Tests of a single offer and a market. Customers only see their own receipts."""
import numpy as np
from lessons import SIZES, K
from panel import M, BUYERS, TEACH


def menu(d, part):
    # Last axis = 3 free fallbacks, 12 portable lessons, 12 recommendations, 12 commands.
    adv = d[part+"_adv"]
    cmd = np.broadcast_to(d[part+"_cmd"][:,None], adv.shape)
    return np.concatenate([d[part+"_fit"], adv, cmd], axis=-1)


def select(x, k):
    return np.take_along_axis(x, k[...,None], axis=-1)[...,0]


def attainable(d, part="t"):
    y = menu(d, part)
    own = d["m_fit"][..., :3].argmax(-1)
    baseline = select(y[..., :3], own)
    return y[..., 3:]-baseline[..., None]


def risk(d, j=0, part="t"):
    """Prices against the chosen fallback, for the two opposed customers."""
    x = attainable(d, part)[:,:,j:j+2,j::M]
    return x[..., 0], x[..., 1], x[..., 2]


def plain(d, role="A", q=0., part="t"):
    y = menu(d, part)
    if role == "L":
        return y[..., :3+M]
    svc = y[..., 3+M:3+M*2]*(1-q)+q*y[..., 3+M*2:]
    if role == "A":
        return np.concatenate((y[..., :3],svc),axis=-1)
    if role == "LA":
        return np.concatenate((y[..., :3+M],svc),axis=-1)
    raise KeyError(role)


def vote(d, role, fee=.02, q=0., price_override=None):
    # Ideal pilots pay a fee per order if they choose a licensed service.
    # All estimates concern their own actual learned behavior in the market.
    m = plain(d,role,q,"m")
    t = plain(d,role,q,"t")
    f = np.zeros(m.shape[-1])
    f[3:] = fee
    if price_override is not None:
        f = np.asarray(price_override)
    choice = (m-f).argmax(-1)
    alt = m[..., :3].argmax(-1)
    gross = select(t,choice) - select(t,alt)
    regret = (t-f).max(-1) - select(t-f,choice)
    return choice, gross, gross-f[choice], regret


def both(a):
    return a[...,0::2] & a[...,1::2]


def paired(choice):
    # Agreement on the named seller vs the pair of objectives; refusals separate.
    purchase = both(choice>=3)
    a, b = choice[...,0::2]-3, choice[...,1::2]-3
    twin = purchase & (a%M == b%M)
    family = purchase & ((a%M)//2 == (b%M)//2)
    role = purchase & (a//M == b//M)
    return dict(same_seller=twin, same_purpose=family, same_sign_role=twin&role,
                both=purchase, neither=both(choice<3), opposite=family&~twin)


def common(d, goal=0):
    # Best single offer vs best separate offer in the assigned market.
    for role, q in (("L",0),("A",0),("A",.125),("A",.25),("A",1),("LA",.25)):
        m = plain(d,role,q,"m")[:, :, goal:goal+2]
        t = plain(d,role,q,"t")[:, :, goal:goal+2]
        fallback = m[...,:3].argmax(-1)
        opt = m.argmax(-1)
        seller = (m[...,3:]-m[...,:3].max(-1,keepdims=True)).min(-2).argmax(-1)
        perf = select(t, np.broadcast_to(seller[...,None], t.shape[:-1])+3)
        worst = (perf-select(t,fallback)).min(-1)
        gap = (select(t,opt)-perf).mean(-1)
        yield role,q,worst,gap


def quote(m):
    """Uniform lottery based on mean prize of a contract in the calibration pool.

    A contract covers the probability-weighted pool. Its excess prize above
    the random move has a cash value between -1 and +1.
    """
    assert np.max(np.abs(m)) <= 1+1e-10
    return ((1+m)*.5).clip(0.,1.)
