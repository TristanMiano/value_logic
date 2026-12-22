"""P7-C010 · independent check on released Hex blocks. Pass the Hex run directory."""
import csv
from pathlib import Path
import sys

import numpy as np
from scipy.stats import t

# Original four families of 4,4,3,4 jobs. Column 8 duplicates a lesson.
fees = np.array([3]*8 + [0] + [4]*3 + [3]*4) / 48
original = np.r_[fees, np.zeros(8)]
uniform = np.r_[np.sign(fees)/15, np.zeros(8)]
entrant = np.r_[np.zeros(16), np.full(8, .125)]


def data(root, kind, width, age, size, fields):
    first = 200 if kind == 'monitor' else 100
    out = {k: [] for k in fields.split()}
    for key in range(first, first + 64):
        with np.load(root/kind/f'{key}_{width}_{age}_{size}.npz') as f:
            for k in out:
                out[k].append(f[k].astype(float))
    return {k: np.stack(v) for k, v in out.items()}


def portfolio(root, tag):
    with np.load(root/f'portfolio_{tag}.npz') as a:
        names = 'pay own scalar exact same coin reverse raw'.split()
        return {(int(w), int(j)): {
            k: a[f'{w}_{j}__{k}'].astype(float) for k in names
        } for w in (24, 112) for j in (128, 1536)}


def verify(root, name, trials):
    def rows(suffix):
        with (root/'tables'/f'{name}{suffix}.csv').open() as f:
            return list(csv.DictReader(f))
    units, summary = rows('_units'), rows('')
    start = 200 if name == 'price' else 100
    assert [int(r['index']) for r in units] == list(range(start, start+64))
    assert set(trials) == {r['test'] for r in summary}
    missed = []
    for r in summary:
        label = r['test']
        a = trials[label]
        assert a.shape == (64,) and int(r['n']) == 64
        np.testing.assert_allclose(a, [float(u[label]) for u in units], atol=1e-9, rtol=0)
        h = t.isf(.025/len(summary), 63)*a.std(ddof=1)/8
        result = a.mean() + np.array([0., -h, h])
        np.testing.assert_allclose(result, [float(r[k]) for k in ('mean','lower','upper')],
                                   atol=1e-9, rtol=0)
        test = result[1] > float(r['target']) if r['direction']=='>' else result[2] < float(r['target'])
        assert test == int(r['cleared'])
        if not test:
            missed.append(label)
    print(name, len(trials), 'checked. Missed', *missed)


def first(root, home):
    f = data(root, 'judges', 112, 1536, 'test',
             'score scalar oracle own_skill message input n32 n1024 fresh')
    for key, field in [('pay', 'score'), ('own', 'own_skill'), ('scalar', 'scalar')]:
        np.testing.assert_array_equal(home[112,1536][key][...,:16], f[field])
    init = data(root, 'judges', 112, 0, 'test', 'score')
    large = data(root, 'judges', 112, 1536, 'bigger', 'score')
    spread = data(root, 'judges', 112, 1536, 'scattered', 'score input')

    def last(x, k='score'):
        return (x[k][:,2] @ fees).mean(axis=1).T

    def diff(k):
        g = (f[k] @ fees).mean(1)
        return g[:,9] - g[:,4]

    v = last(f)
    h = last(large)
    s = last(spread)
    win, coin, influence = v[0], v[4], v[9]
    skill = f['own_skill'][:,:,0].mean(1)
    early = home[112,128]
    oracle = (f['oracle'][:,:,9] @ fees).mean(1)
    territory = f['score'][:,2,:,:,12:].mean((1,3))
    resample = (f['fresh'][:,2,9] - f['score'][:,2,1,9]) @ fees
    verify(root, 'transfer', dict(
        wins=skill, training=win-last(init)[0], earlier=(f['score'][:,0,:,0] @ fees).mean(1)-win,
        turns=coin-win, spread=v[2]-win, influence=influence-coin, subtract_coin=v[12]-coin,
        territory=territory[:,9]-territory[:,4], subtract_win=win-v[13],
        oracle_floor=diff('oracle'), oracle_ceiling=diff('oracle'),
        scalar_floor=diff('scalar'), scalar_ceiling=diff('scalar'),
        representation=influence-oracle, messages=influence-f['message'] @ fees,
        discovery=influence-v[10], chance=influence-v[11], larger=h[9]-h[0], larger_turns=h[9]-h[4],
        scattered=s[9]-s[4], raw=influence-s[9]+(spread['input']-f['input']) @ fees,
        width=influence-(home[24,1536]['pay'][:,2,:,9] @ original).mean(1),
        early=(early['pay'][:,2,:,9] @ original).mean(1)-influence,
        training_win=skill-early['own'][:,:,0].mean(1), extra=last(f,'n1024')[9]-last(f,'n32')[9],
        pupils_floor=resample, pupils_ceiling=resample))


def second(root):
    z = data(root, 'monitor', 112, 1024, 'test', 'score cost skill err short pca fixed')
    small = data(root, 'monitor', 24, 1024, 'test', 'score fixed')
    young = data(root, 'monitor', 112, 128, 'test', 'score')
    large = data(root, 'monitor', 112, 1024, 'bigger', 'score')

    def average(x):
        return (x @ fees).mean(1).T

    def damage(x):
        gain = average(x['score'][:,2])
        return gain[0] - gain[3]

    v = average(z['score'][:,2])
    lite = average(small['score'][:,2])
    cut, project = average(z['short']), average(z['pca'])
    error, play = z['err'].mean(1).T, z['skill'].mean(1).T
    p = v[0]-v[3]
    verify(root, 'price', dict(
        center_win=v[0]-v[1], center_coin=v[8]-v[7], allow_win=v[5]-v[1],
        allow_coin=v[12]-v[7], error_coin=error[7]-error[12], irrelevant=p,
        still_plays=play[3], small_cost=play[3]-play[0], turns=p-(v[7]-v[10]),
        exchange=v[4]-v[3], expression=v[7]-v[9], additional_head=v[6]-v[3],
        damage_width=p-damage(small), damage_age=p-damage(young), damage_transfer=damage(large),
        fixed=average(z['fixed']-small['fixed'])[0], win_level_short=lite[0]-cut[0],
        win_level_select=project[0]-lite[0], coin_free_short=lite[12]-cut[12],
        coin_free_select=project[12]-lite[12]))
    # Recover one common stake per (block, job) using all other arms.
    v, regret = z['score'][:,2], z['cost'][:,2]
    other = [i for i in range(14) if i not in (0,3)]
    stake = regret[:,:,other].sum((1,2))/(1-v[:,:,other]).sum((1,2))
    assert np.all(stake>0)
    gap = regret[:,:,3]-regret[:,:,0]
    raw = gap/stake[:,None,:] @ fees
    delta = (v[:,:,0]-v[:,:,3]) @ fees
    np.testing.assert_allclose(delta, raw, atol=2e-6, rtol=0)
    print('shuffle loss, raw reconstruction, equal job', delta.mean(), raw.mean(),
          (gap/stake[:,None,:] @ uniform[:16]).mean())
    print('positive losses, minimum, jobs with larger mean regret',
          (delta>0).sum(), delta.min(), (gap.mean((0,1))[fees>0]>0).sum())


def differences(archive, weights, width=112):
    last, first = archive[width,1536], archive[width,128]
    own = (last['own']-first['own'])[:,:,0]
    score = (last['scalar']-first['scalar'])[:,:,0] @ weights
    hidden = (last['pay']-first['pay'])[:,2,:,0] @ weights
    return own, score, hidden


def third(root, home, abroad):
    mature, young = abroad[112,1536], abroad[112,128]
    full = mature['pay'][:,2]
    familiar = home[112,1536]['pay'][:,2]
    new, old = full @ entrant, full @ original
    blind = new[:,:,11]
    edge = old[:,:,9]-old[:,:,11]

    def choose(weights):
        idx = (familiar @ weights).argmax(-1)
        return new[np.arange(64)[:,None],np.arange(2),idx]

    def width_at(age, key):
        gap = abroad[112,age][key] - abroad[24,age][key]
        if key=='pay':
            gap = gap[:,2]
        return gap[:,:,0] @ original

    o, s, h = differences(abroad, original)
    x, y, _ = differences(home, original)
    q = {k: mature[k] @ original for k in ('exact','same','reverse','coin','raw')}
    trials = dict(
        skilled=mature['own'][:,:,0], imperfect=mature['scalar'][:,:,0] @ original-q['exact'],
        refine=q['same']-q['exact'], strict_low=q['same']-q['raw'], strict_high=q['raw']-q['same'],
        reverse=q['same']-q['reverse'], inclination=q['coin']-q['same'],
        choice=(mature['exact']-mature['coin'])[...,20:22].mean(-1),
        wider_early=width_at(128,'scalar'), wider_late=-width_at(1536,'scalar'),
        hidden_late=width_at(1536,'pay'), age_scalar=-s, age_hidden=h,
        age_repair=young['same'] @ original-q['same'], prefer_young=-(o+s)/2,
        prefer_old=(o+h)/2, hire_young=np.where(x+y<0,-(o+s)/2,0),
        beat_designed=blind-new[:,:,10], beat_pivot=blind-new[:,:,9], incumbent=edge,
        swing=blind-new[:,:,9]+edge, select=choose(entrant)-new[:,:,0],
        who=choose(entrant)-choose(original))
    verify(root,'challenge',{k: v.mean(1) for k,v in trials.items()})


def sensitivity(archive):
    for label, weights in [('original',original),('equal jobs',uniform),('entrant',entrant)]:
        o,s,h = differences(archive, weights)
        print(label, 'mature gains on own, scalar, hidden', o.mean(), s.mean(), h.mean())
        print('scalar indifference share, opposite hires, reverse hires',
              o.mean()/(o-s).mean(), ((o+s<0)&(o+h>0)).sum(), ((o+s>0)&(o+h<0)).sum())
    o,s,_ = differences(archive, original)
    alt = differences(archive, entrant)[1]
    print('new client share for parity with scalar access at half weight', -(o+s).mean()/(alt-s).mean())
    def omit_one(x):
        return x.sum()-x.sum(axis=1)
    switch = -omit_one(o+s)/omit_one(alt-s)
    print('one block out, extremes', switch.min(), switch.max())
    for k in (20,21):
        o,s,h = differences(archive, np.eye(24)[k])
        print(('reserve','backup')[k-20], 'scalar', s.mean(), 'hidden', h.mean(),
              'combined scalar', (o+s).mean()/2)


if __name__=='__main__':
    root = Path(sys.argv[1])
    home, abroad = portfolio(root,'test'), portfolio(root,'new')
    first(root, home)
    second(root)
    third(root, home, abroad)
    for label, batch in [('13x13',home),('25x25',abroad)]:
        print(label)
        sensitivity(batch)
