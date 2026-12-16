"""Predeclared finite markets and stronger current information."""
from pathlib import Path
import sys
import numpy as np
from reach import ceiling, clients, by_case, known, act_value
from school import read, M, gross, baseline, steady, save
from portfolio import BASE, LIST


def full_passive(z, floor):
    # When even the historical reader given the truth on every reachable case
    # cannot match the exit signal, no ordinary such reader can.
    closed = z[:, 0]<=floor
    awake = ~closed
    informed = known(z)    # current incumbent and provisional action observed
    inside = z[closed]
    if not len(inside):
        return informed.mean(), (0., 0., 0.)
    _, _, s = steady(inside)
    # Upper bound allows the best ex ante facility in the indistinguishable set.
    mu = inside[:,3].mean()
    price = gross(mu,mu)-baseline(inside).mean()-BASE
    sort = s.mean()-BASE
    current = by_case(inside)
    frozen = max(0., price, sort, current)
    # Outside, seeing the signals and paying only on changes dominates all
    # precommitted options when type is known. Check explicitly.
    ceiling_by_plan = np.maximum(gross(z[:,3],z[:,3])-baseline(z)-BASE,0.)
    assert np.all(informed+1.e-12>=ceiling_by_plan)
    return closed.mean()*frozen+(informed*awake).mean(), (price, sort, current)


def evaluate(x, models):
    for market, test in enumerate(np.split(x, 8)):
        for i, model in enumerate(models):
            z = test[:, :, i].reshape(-1,5)
            q = model.quotes[1][0]
            act = .875*act_value(model, z, z[:,1]>q).mean()-LIST[4]
            full = ceiling(z,.04,0)
            late, (cut, wait, current) = full_passive(z, .04)
            open_late, _ = full_passive(z, 0.)
            ok = (act-full["limit"]>.00015) and (act-late>.0001) and (act<open_late)
            yield dict(market=market, first=12501+128*market, sign=i, ask=q,
                dark=full["dark"], active=act, early=full["limit"], current=late,
                nofloor=open_late, gap1=act-full["limit"], gap2=act-late, gap3=act-open_late,
                hidden_cut=cut, hidden_wait=wait, hidden_current=current, passed=int(ok))


def fetch(tmp):
    f = tmp/"reach.npy"
    if not f.exists():
        a = read(tmp, 12501, 1024)[0][:,[0,2]]
        np.save(f, a)
    return np.load(f)


def main(tmp, out):
    old = np.load(tmp/"development.npy")[1,:,:2]
    x = fetch(tmp)
    assert x.shape==(1024,2,2,5)
    rows = list(evaluate(x, clients(old)))
    save(out/"reach_fresh.csv", rows)
    print(sum(a["passed"]*b["passed"] for a,b in zip(rows[::2],rows[1::2])),"/ 8")


if __name__ == "__main__":
    main(*map(Path, sys.argv[1:]))
