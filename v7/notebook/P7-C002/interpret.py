"""Ask what the query buys, which teachers pay and which users keep choosing it."""
from pathlib import Path
import sys
import numpy as np
from school import M, gross, baseline, save
from buyer import EXIT, ORIGIN, NAMES, scenarios, run, best
from portfolio import BASE, clients, prospective, LIST
from assess_buy import START, AFTER, END, N, prices


def meanings(old, test):
    models = clients(old)
    rows = []
    for i, m in enumerate(models):
        g = test[:, :, i].reshape(-1, 5)
        sponsor = np.tile([False, True], len(test))
        ordinary = baseline(g)
        v = g[:, 3]
        thresholds = [*m.quotes, (-1, *m.origin)]
        for j, ((q, no, yes), arm) in enumerate(zip(thresholds, (3, EXIT, 5, ORIGIN))):
            assert no==-1 and yes>=0   # verify the response on the fixed archive
            active = g[:, j]>q if j<3 else sponsor
            price = LIST[arm] if j<3 else .00005
            change = .875*(gross(yes, v)-ordinary-BASE)
            net = active*change-price
            # Exchange answers within a teacher or across all teachers.
            for label, choose in enumerate((~sponsor, sponsor, np.ones_like(sponsor))):
                u, a, y = net[choose], active[choose], sponsor[choose]
                within = sum(active[sponsor==c].mean()*np.where(y==c, change[choose], 0.).mean()
                             for c in (False, True))-price
                rows.append(dict(sign=i, method=NAMES[arm], pool=("A","B","both")[label],
                    n=len(u), quote=q, no=no, yes=yes, positive=a.sum(), agrees=(a==y).mean(),
                    profit=(u>0).sum(), gain=u.mean(), worst=u.min(), decile=np.quantile(u,.1),
                    median=np.median(u), within=within, blind=a.mean()*change[choose].mean()-price,
                    lost=np.maximum(0,-u).mean(), mistake=np.mean(a & (u<0))))
    return rows


def transfers(old, test):
    rows = []
    models = clients(old)
    for kind, ix in (("B",1),("C",2)):
        data = test[:, [0, ix]]
        gains = prospective(models, data)
        cut = np.array([m.quotes[1][2] for m in models])
        ask = np.array([m.quotes[1][0] for m in models])
        z = data[..., 1]>ask
        for j in range(2):
            g = data[:, j]
            answer = z[:, j]
            for cost in (.000125, .00025, .0005):
                net = .875*gains[:, j, :, EXIT]-cost
                # With both responses positive only, compare common deployment prices.
                distance = abs(cut[0]-cut[1])/M
                both = answer.all(-1)
                rows.append(dict(other=kind, origin=("A",kind)[j], fee=cost,
                    n=len(net), agree=(answer[:, 0]==answer[:, 1]).sum(),
                    both_yes=both.sum(), both_benefit=(net>0).all(-1).sum(),
                    both_large=(net>.001).all(-1).sum(), exactly_one=((net>0).sum(-1)==1).sum(),
                    loss=(net<0).mean(), mean=net.mean(),
                    disagreement_if_both=distance,
                    distance_exposure=both.mean()*distance))
    return rows


def data_table(base, test, models):
    # Individual revealed purchase surplus and repeated renewal at list prices.
    rows = []
    margin = []
    cases = (("late", START), ("open", AFTER), ("return", END))
    earnings = .875*prospective(models, test)
    typical = prices()[1]
    for label, t in cases:
        q = base["last"] if t==END else base["beliefs"][t]
        z = base["choice"][t-64:t]
        is_open = label=="open"
        rival = q-typical
        rival[..., EXIT] = -np.inf
        if not is_open:
            rival[..., ORIGIN] = -np.inf
        willingness = q[..., EXIT]-rival.max(-1)
        win = best(q-typical, is_open)
        # Compute paired best-vs-alternative realized expected profits on the same schools.
        for i in range(2):
            choices = win[:, i]
            fallback = np.argmax(rival[:, i], -1)
            ex = earnings[:, :, i].mean((0, 1))-typical
            net = ex[choices]-ex[fallback]
            for fee in (0., .000125, .00025, .00050, .001, .002):
                take = willingness[:, i]>fee
                rows.append(dict(window=label, sign=i, fee=fee,
                    share=take.mean(), both=(willingness>fee).all(-1).mean(),
                    wtp_mean=willingness[:, i].mean(), median=np.median(willingness[:, i]),
                    wtp10=np.quantile(willingness[:, i],.1),
                    wtp90=np.quantile(willingness[:, i],.9),
                    test_difference=(take*(ex[EXIT]+typical[EXIT]-fee-ex[fallback])).mean(),
                    access=net.mean()))
        margin.append((label, willingness, win, (z==EXIT).sum(0)))
    indiv = []
    for i in range(len(q)):
        for s in range(2):
            r = dict(pair=i, sign=s)
            for label, willingness, win, actual in margin:
                r.update({label+"_price":willingness[i,s], label+"_choice":NAMES[win[i,s]],
                          label+"_buys":actual[i,s]})
            indiv.append(r)
    return rows, indiv


def report(tmp,out):
    old = np.load(tmp/"development.npy")[1, :, :2]
    models = clients(old)
    bank, test = np.split(np.load(tmp/"buyers.npy")[0], [N])
    save(out/"answer_value.csv", meanings(old,test[:,:2]))
    save(out/"answer_pair.csv", transfers(old,test))
    deck = scenarios(old, bank[:, :2], np.random.default_rng(410705), N, END)
    result = run(deck, 617, arrival=START, removal=AFTER)
    rows, indiv = data_table(result, test[:, :2], models)
    save(out/"answer_price.csv", rows)
    save(out/"answer_renew.csv", indiv)


if __name__=="__main__":
    report(Path(sys.argv[1]), Path(sys.argv[2]))
