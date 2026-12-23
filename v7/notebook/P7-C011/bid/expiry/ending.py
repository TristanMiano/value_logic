"""Change when competitors learn the date of the last sale. Seen markets only."""
from pathlib import Path
import sys
import numpy as np
import pandas as pd
from numba import njit

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from vendors import A, Z, trade
from seasons import generated

FEE = .0005
BRIEF = .0002
TOL = 1.e-11


def schedules():
    """Probabilities of ending after sale t+1. Every expected length is six."""
    listed = {}
    for name, width in [('six', 0), ('near', 1), ('wide', 5)]:
        p = np.zeros(6 + width)
        p[5-width:] = 1./(2*width + 1)
        listed[name] = p
    # Constant hazard until the last sale, then certain end.
    low, high = 0., 1.
    t = np.arange(24)
    for _ in range(60):
        r = .5*(low + high)
        if np.sum(r**t) < 6.:
            low = r
        else:
            high = r
    p = (1.-r) * r**t
    p[-1] = r**23
    listed['hazard'] = p
    for p in listed.values():
        assert abs(np.dot(p, np.arange(1, len(p)+1))-6.) < 1.e-12
        assert abs(p.sum()-1.) < 1.e-12
    return listed


@njit(cache=True)
def move(cash, aid, weights, later, choice):
    """later[i,j,side,item] starts with i in charge. item 0 is income, 1 is help.
    A future sale's probability of occurring is already included in later.
    """
    n = len(weights)
    value = np.empty_like(later)
    action = np.empty((n, n, 2), np.int16)
    bids = np.empty(n)
    z = n//2
    for i in range(n):
        for j in range(n):
            keep = cash[i,j] + later[j,i,1,0] + weights[i]*(aid[i,j] + later[j,i,1,1])
            best = keep
            worker = lasting = i
            fee = 0.
            temp = -1.e100
            for a in range(n):
                score = cash[a,j] + later[j,a,1,0] + weights[i]*(aid[a,j] + later[j,a,1,1])
                if i != a:
                    score -= FEE
                if i == j == z:
                    bids[a] = score
                if score > best + TOL:
                    best = score
                    worker = lasting = a
                    fee = FEE
                current = cash[a,j] + weights[i]*aid[a,j]
                if current > temp:
                    temp = current
                    b = a
            if choice:
                test = temp - BRIEF + later[j,i,1,0] + weights[i]*later[j,i,1,1]
                if test > keep+TOL and test >= best-TOL:
                    worker, lasting = b, i
                    fee = BRIEF
                if i == j == z:
                    bids[i] = max(keep, test)
            action[i,j,0] = lasting
            action[i,j,1] = worker
            value[i,j,0,0] = cash[worker,j] - fee + later[j,lasting,1,0]
            value[i,j,0,1] = aid[worker,j] + later[j,lasting,1,1]
            value[i,j,1,0] = cash[j,worker] + later[j,lasting,0,0]
            value[i,j,1,1] = aid[j,worker] + later[j,lasting,0,1]
    return action, bids, value


def solve(cash, aid, choice, survival):
    """Policies indexed by time. Also returns every suffix to vary disclosure."""
    h, n = len(survival), len(A)
    st = np.zeros((h+1,n,n,2,2))
    order = np.empty((h,n,n,2), np.int16)
    bids = np.empty((h,n))
    for t in range(h-1, -1, -1):
        r = 0. if t == h-1 else survival[t+1]/survival[t]
        order[t], bids[t], st[t] = move(cash, aid, A, r*st[t+1], choice)
    return order, bids, st


def realized(cash, aid, journal, opening, pmf, detail=False):
    """Optimal continuation, forcing given opening. pmf covers this realized path."""
    durable, employee = opening
    start = A[durable]
    current = np.full(2, Z)
    first = 0.
    alive = 1.
    receipts = assistance = rival = 0.
    final = partner = lower = untouched = higher = zero = 0.
    trace = []
    for t, decisions in enumerate(journal):
        i, j = t%2, 1-t%2
        if t:
            durable, employee = decisions[current[i],current[j]]
        fee = FEE if durable != current[i] else BRIEF if employee != current[i] else 0.
        current[i] = durable
        pair = current.copy()
        pair[i] = employee
        a, b = pair
        net = cash[a,b] - (fee if not i else 0.)
        if not t:
            first = net
        if detail:
            trace.append(dict(day=t+1, actor=i, first_standard=A[current[0]],
                              other_standard=A[current[1]], first_worker=A[a], other_worker=A[b],
                              sale=net, other_sale=cash[b,a]-(fee if i else 0.),
                              help=aid[a,b]+aid[b,a]))
        receipts += alive*net
        assistance += alive*(aid[a,b]+aid[b,a])
        rival += alive*A[b]
        x, y = A[current]
        final += pmf[t]*x
        partner += pmf[t]*y
        lower += pmf[t]*(x < 0)
        higher += pmf[t]*(x > 0)
        untouched += pmf[t]*(x == start)
        zero += pmf[t]*(x == 0)
        alive -= pmf[t]
    assert abs(alive) < 1.e-10
    rec = dict(first=start, positive=float(start>0), retire=final, rival=partner,
               crossing=(start>0)*lower, same=(start>0)*untouched,
               positive_end=(start>0)*higher, zero_end=(start>0)*zero,
               income=receipts, aid=assistance, now=first, other_work=rival)
    return rec, trace


def alternative(cash, bids, choice):
    a = int(np.argmax(bids[:Z+1]))
    b = a
    if choice and a == Z and cash[:,Z].max()-BRIEF > cash[Z,Z]+TOL:
        b = int(cash[:,Z].argmax())
    return a, b


def scored(cash, aid, choice, journal, pmf, opening, bids):
    """Restrict the first lasting appointment to be nonpositive on a copy."""
    best, _ = realized(cash, aid, journal, opening, pmf)
    a, b = alternative(cash, bids, choice)
    alt, _ = realized(cash, aid, journal, (a,b), pmf)
    assert abs(best['income'] - bids.max()) < 1.e-9
    assert abs(alt['income'] - bids[a]) < 1.e-9
    best.update(gain=best['income']-alt['income'], initial=best['now']-alt['now'],
                other_shift=best['other_work']-alt['other_work'])
    return best


def average(rows, p):
    frame = pd.DataFrame(rows)
    return dict(zip(frame.columns, p@frame.values))


def market(k, laws, show=False):
    w = generated(k)
    x, _, p = trade(w, A[:,None], A[None,:])
    # Best-response inequalities at the two possible boundaries.
    g = w.g - .5*x*x + A[:,None]*x
    slope = w.beta*(1-p)*g + A[:,None] - x
    assert np.all(slope[x>0.] >= -1.e-10)
    assert np.all(slope[x<1.] <= 1.e-10)
    cash, aid = p*(w.g-.5*x*x), p*x
    rows = []
    extras = []
    timeline = []
    H = max(map(len, laws.values()))
    details = []
    for label in ('choice', 'smart'):
        choice = label == 'choice'
        order, bids, st = solve(cash, aid, choice, np.ones(H))
        tabs = []
        for j in range(H):
            f = H-j-1
            pmf = np.eye(j+1)[-1]
            action = tuple(order[f,Z,Z])
            tabs.append(scored(cash, aid, choice, order[f:], pmf, action, bids[f]))
        for name, pmf in laws.items():
            survive = pmf[::-1].cumsum()[::-1]
            h = len(pmf)
            # Each court hears the ending before its opening decision.
            informed = average(tabs[:h], pmf)
            secret, score, hidden = solve(cash, aid, choice, survive)
            open_hidden = tuple(secret[0,Z,Z])
            blind = scored(cash, aid, choice, secret, pmf, open_hidden, score[0])
            # Both sides anticipate disclosure immediately after sale one.
            # For ending j+1 there are j known sales to go.
            future = np.einsum('j,jabcd->abcd', pmf, st[H:H-h:-1])
            action, delayed, state = move(cash, aid, A, future, choice)
            approved = tuple(action[Z,Z])
            a, b = alternative(cash, delayed, choice)
            wait = []
            reset = []
            ref = []
            for j in range(h):
                day = H-j-1
                end = np.eye(j+1)[-1]
                wait.append(realized(cash, aid, order[day:], approved, end)[0])
                ref.append(realized(cash, aid, order[day:], (a,b), end)[0])
                # Unanticipated disclosure after the original hidden opening.
                reset.append(realized(cash, aid, order[day:], open_hidden, end)[0])
            late = average(wait, pmf)
            alt = average(ref, pmf)
            assert abs(late['income']-state[Z,Z,0,0]) < 1.e-9
            assert abs(alt['income']-delayed[a]) < 1.e-9
            assert abs(blind['income']-hidden[0,Z,Z,0,0]) < 1.e-9
            assert informed['income'] >= late['income'] - 1.e-9
            late.update(gain=late['income']-alt['income'], initial=late['now']-alt['now'],
                        other_shift=late['other_work']-alt['other_work'])
            reveal = average(reset, pmf)
            # Delayed disclosure optimizes over the hidden opening too.
            assert late['income'] >= reveal['income'] - 1.e-9
            # Release to first buyer after sale one with the rival's first
            # appointment still open. If the rival waits till after sale two,
            # its only private observation now is that a second sale occurs.
            reaches = survive[1]
            post = np.einsum('j,jabcd->abcd', pmf[1:], st[H:H-h+1:-1])/reaches
            uninformed, _, late2 = move(cash, aid, A, post, choice)
            # Active seat at sale two is the rival. Hold the first policy fixed.
            diff = future[Z,:,:,0] - reaches*late2[Z,:,:,0]
            assert np.min(diff[:,0]) > -1.e-9
            # Positive when the initial cash judge gains from *no* release
            # compared to release to everyone at sale two, by standard.
            skip = survive[1]*hidden[1,Z,:,1,0] - future[Z,:,1,0]
            assert abs(skip[open_hidden[0]] - (blind['income']-reveal['income'])) < 1.e-9
            if show and name == 'near' and choice:
                first_in, worker_in = open_hidden
                stay, temp = uninformed[Z,first_in]
                for j in np.flatnonzero(pmf):
                    f = H-j-1
                    act, play = order[f+1,Z,first_in]
                    def amounts(a0, w0):
                        price = FEE if a0!=Z else BRIEF if w0!=Z else 0.
                        nxt = st[f+2,first_in,a0]
                        original = cash[first_in,w0] + nxt[0,0]
                        other = cash[w0,first_in] - price + nxt[1,0]
                        return original, other
                    own1, other1 = amounts(stay, temp)
                    own2, other2 = amounts(act, play)
                    assert other2 >= other1 - 1.e-9
                    details.append(dict(key=k, length=j+1, early=A[order[f,Z,Z,0]],
                                 delayed=A[approved[0]], hidden=A[first_in],
                                 optimal=tabs[j]['income'], uninformed=wait[j]['income'],
                                 rival_waits=A[stay], rival_knows=A[act],
                                 delayed_worker=A[temp], known_worker=A[play],
                                 buyer_alone=own1, both=own2,
                                 other_waits=other1, other_knows=other2))
            if name == 'six':
                assert max(abs(blind[a]-informed[a]) for a in blind) < 1.e-9
                assert max(abs(blind[a]-late[a]) for a in blind) < 1.e-9
            if show and name == 'six':
                for case, branch in [('chosen',open_hidden),('constrained', (a,b))]:
                    trace = realized(cash, aid, secret, branch, pmf, True)[1]
                    timeline += [dict(key=k, mode=label, case=case, **t) for t in trace]
            for release, data in [('known',informed),('later',late),('hidden',blind)]:
                rows.append(dict(key=k, mode=label, ending=name, release=release, **data))
            extras.append(dict(key=k, mode=label, ending=name,
                               common=blind['positive'],
                               skip=blind['crossing'], disclose=reveal['crossing'],
                               later_gain=late['income']-reveal['income'],
                               advance=informed['income']-late['income'],
                               silence=blind['income']-reveal['income'],
                               full=blind['income']-informed['income'],
                               silence_zero=skip[Z], silence_later=skip[approved[0]],
                               opponent_gain=diff[open_hidden[0],0],
                               buyer_gain=diff[open_hidden[0],1],
                               neutral_opponent=diff[Z,0], neutral_buyer=diff[Z,1]))
    return rows, extras, timeline, details

def calculate():
    laws = schedules()
    rows, impact = [], []
    for k in range(119201, 119361):
        out, plus, _, _ = market(k, laws)
        rows.extend(out)
        impact.extend(plus)
    cases = pd.DataFrame(rows)
    means = cases.drop(columns='key').groupby(['mode', 'ending', 'release']).mean()
    # Normalize expected total changes and aid by the expected number of sales.
    means['other_shift'] /= 6.
    means['other_work'] /= 6.
    means['aid'] /= 6.
    means['negative_if_positive'] = means.crossing / means.positive
    means['later_net'] = means.gain - means.initial
    extra = pd.DataFrame(impact)
    extra['higher_when_hidden'] = (extra.full > 1.e-9).astype(float)
    extra['stronger_response'] = (extra.silence > 1.e-9).astype(float)
    extra['buyer_loss_share'] = (extra.buyer_gain < -1.e-9).astype(float)
    extra['neutral_loss_share'] = (extra.neutral_buyer < -1.e-9).astype(float)
    changes = extra.drop(columns='key').groupby(['mode','ending']).mean()
    changes['secret_rate'] = changes.skip / changes.common
    changes['disclosed_rate'] = changes.disclose / changes.common
    # Requiring a nonpositive first durable weight in six-sale positive cases.
    fixed = cases[(cases.ending == 'six') & (cases.release == 'known') & (cases.positive > 0)]
    assert len(fixed) == 279 and (fixed.initial < 0).all() and (fixed.gain > 0).all()
    assert np.max(abs(extra.full - extra.silence + extra.later_gain + extra.advance)) < 1.e-9
    assert np.max(abs(cases.positive-cases.crossing-cases.positive_end-cases.zero_end)) < 1.e-9
    # Check the founder case against the stored finite-horizon study.
    old = pd.read_csv(HERE.parent/'tables'/'cases.csv')
    old = old[(old.inherit == 0) & (old.rate == 'global')]
    base = cases[(cases.ending == 'six') & (cases.release == 'known')]
    m = base.merge(old, on=['key','mode'], validate='one_to_one', suffixes=('', '_old'))
    assert len(m) == 320
    assert np.array_equal((m.retire > 0.).astype(float), 2*m.first_generation_end_up_in_first_seat)
    assert np.max(abs(m['first']-m.first_judge)) < 1.e-10
    assert np.max(abs((m.retire+m.rival)/2-m.first_shift)) < 1.e-10
    assert np.max(abs(m.aid/12-m.first_aid)) < 1.e-9
    # Examine a single case near the median gain with a paid sign change.
    wins = base[(base['mode']=='choice') & (base.crossing>0)]
    pick = int(wins.sort_values(['gain','key']).iloc[len(wins)//2].key)
    _, _, records, price = market(pick, laws, True)
    timing = pd.DataFrame(price)
    audit = extra[(extra['mode']=='choice') & (extra.key==pick) & (extra.ending=='near')].iloc[0]
    assert abs((timing.optimal-timing.uninformed).mean()-audit.advance) < 1.e-9
    assert abs((timing.both-timing.buyer_alone).mean()-audit.buyer_gain) < 1.e-9
    assert abs((timing.other_knows-timing.other_waits).mean()-audit.opponent_gain) < 1.e-9
    return means.reset_index(), changes.reset_index(), pd.DataFrame(records), timing, cases, extra


def main():
    means, changes, worked, timing, cases, extra = calculate()
    output = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE
    output.mkdir(exist_ok=True, parents=True)
    if len(sys.argv) > 1:
        cases.to_csv(output/'breakdown.csv', index=False, lineterminator='\n')
        extra.to_csv(output/'effects.csv', index=False, lineterminator='\n')
    for key, frame in [('means', means), ('timing', changes), ('example', worked), ('release', timing)]:
        frame.to_csv(output/(key+'.csv'), index=False, float_format='%.11g', lineterminator='\n')
    print(means[['mode','ending','release','positive','negative_if_positive','first',
                 'retire','income','aid']].round(4).to_string(index=False))
    print(changes.round(4).to_string(index=False))


if __name__ == '__main__':
    main()
