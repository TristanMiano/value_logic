"""All-legal deployment of discovered and conventional objectives."""
import numpy as np
from pathlib import Path
import sys
from arena import play, future, orbits, motifs
from motifs import local
from curriculum import difference, operator, unit
from prizes import BASIS
from surgery import rules

GOALS = ('victory','margin','border','corner','activity','burst','churn',
         'passes','clock','switch','touched','untouched','late','lead')
NEW = (9,10,11,12,13)
TEACHERS = ('victory', 'margin', 'border', 'corner', 'flips','swing','own_options',
            'immediate','security','broad','process','space','blind','broken')
STUDENTS = ('direct','vector','two','plain')
SCHEMES = ('coin','positional','take','restrain')
LIMIT = 256


def fees(z, t, e):
    """Utility vector. Preserve raw, interpretable stakes and their negations."""
    n = z.shape[-1]
    delta = z.sum((-2,-1))
    border = z[..., 0, :].sum(-1)+z[..., -1, :].sum(-1)
    border += z[..., 1:-1, 0].sum(-1)+z[..., 1:-1, -1].sum(-1)
    corner = z[..., 0, 0]+z[..., 0, -1]+z[..., -1, 0]+z[..., -1, -1]
    return np.stack([np.sign(delta), delta, border, corner, t[...,1], t[...,2], t[...,6],
                     t[...,0], t[...,7], e[...,0], e[...,3], e[...,4], e[...,5], e[...,2]], -1)


def lessons(work):
    from search_grade import data, principal
    source = data(work)
    a = np.stack([f['broadw'] for f in source])
    choices = rules(work)
    choices.update(blind=principal(a[:,:,1]), broken=principal(a[:,:,3]))
    return np.stack([np.eye(len(BASIS))[BASIS.index(s)] if s in BASIS else choices[s]
                     for s in TEACHERS], 1)


def assemble(work, n, k, fresh, test):
    dest = Path(work)/'paired'/str(n)/str(k)
    g = dict(np.load(dest/'linear.npz'))
    p = np.load(dest/'sample.npz')
    # Student positions excluded from both training populations.
    x = p['x'][:LIMIT]
    a = p['a'][:LIMIT]
    y = p['y'][:LIMIT]
    seed = np.random.SeedSequence([81013, n, k, fresh]).generate_state(16).tolist()
    z,t,e = future(x, a, 0, seed[0], 12, *orbits(n), *motifs())
    q = difference(fees(z, t, e).mean(2))
    codes = lessons(work)
    feature = difference(local(y))
    direct = operator(feature, q, .15)
    policies, responses = [], []
    for key in ('a','b'):
        v = g[key]
        desc = feature@v
        effects = v@codes
        vote = np.sign((feature@effects).T@q)
        # A zero fitted slope means the service cannot decide.
        readers = [direct, v@operator(desc, q, .15)]
        for pair in (['broad','process'], ['victory','flips']):
            col = effects[:,[TEACHERS.index(h) for h in pair]]
            readers.append(col@operator(feature@col,q,.15))
        weights = np.column_stack([effects,*readers])
        weights = unit(weights.T)
        policies.append(np.concatenate([weights, -weights]))
        responses.append(vote)
    num = len(TEACHERS)+len(STUDENTS)*len(GOALS)
    assert len(policies[0]) == num*2
    control = np.zeros((len(SCHEMES),direct.shape[0]))
    bank = np.concatenate((*policies, control))
    own = [-1]*(len(bank)-len(control))+list(range(4))
    score = []
    for j, opponent in enumerate([0,1]):
        end, path, extra = play(n, bank, own, opponent, test, seed[8+j])
        price = fees(end, path, extra)
        score.append(price)
    np.savez(dest/f'league{fresh}.npz', scores=np.stack(score).astype(np.int32),
             vote=np.stack(responses), norm=weights, policies=bank)


if __name__ == '__main__':
    work, fresh, games, *jobs = sys.argv[1:]
    for job in jobs:
        n, k = divmod(int(job), 1000)
        assemble(work, n, k, int(fresh), int(games))
