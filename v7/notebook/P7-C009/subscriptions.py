"""Seal personal forecasts before making any appointment queries. Then deploy."""
import sys
import hashlib
from pathlib import Path
import numpy as np
from common import table, grade, stamp, child, check_finite
from news import (torch, WIDTHS, ARMS, CUES, Q, TESTS, QUESTIONS, readout, personal, intrinsic,
                  test_cards, ten)
from clinic import binary

BASE = ('weak', 2, 'plus', 0.)
MODELS = ('victory', 'personal', 'inherit', 'entropy', 'max', 'flat', 'intrinsic',
          'early', 'raw_interest', 'rated', 'timed', 'changed', 'standard')


def forecasts(scores, goals):
    """Personal scores [block,arm,run,live,delivery,experiment]."""
    d = binary(scores[..., 2,:]-scores[..., 0,:], 12)
    late, early = d[..., 0,:], d[..., 1,:]
    direct = scores[..., 0,2,:]-scores[..., 0,0,:]
    sign = np.where(direct > 0, 1., -1.)
    q = late[..., 1:2]
    best = (CUES.max(1)-.25)/.75
    task = abs(CUES@TESTS)@goals.T
    old = task.T[:,None,None,:]
    # 'rated' transfers a relative scale from the player's personal active bids.
    relatives = np.clip(early/np.maximum(.10, early[...,1:2]), -.5, 1.5)
    predictions = np.stack([
        np.zeros_like(late), late, q*old, q*intrinsic(CUES), q*best,
        q*np.ones_like(late), np.ones_like(late)*.30*.8*intrinsic(CUES),
        early, .4*old+np.zeros_like(late), q*relatives,
        late[..., :1]+(q-late[..., :1])*old,
        late[..., :1]+(q-late[..., :1])*intrinsic(CUES),
        q*abs(CUES@TESTS).mean(1)], 3)
    # Fee charged to keep the buyer's ranking vs reverse it, i.e. to prefer
    # drawing from the procedure that requests rather than the alternative.
    return predictions[..., None, :]*sign[..., None, None, :]*np.array([1., 0., -1.])[:,None]


def freeze(out, start, n, batch=16):
    digest = hashlib.sha256()
    for lo in range(start, start+n, batch):
        for coupled in (True, False):
            for width in WIDTHS:
                with np.load(out/'scratch'/f'personal{lo}_{width}_{int(coupled)}.npz') as f:
                    p = forecasts(f['scores'], f['goals'])
                    check_finite(p)
                    digest.update(np.ascontiguousarray(p, dtype='<f8').tobytes())
                    stamp(out, f'sub{lo}_{width}_{int(coupled)}', pred=p, seeds=f['seeds'])
    print('forecast array digest', digest.hexdigest())


def frozen(out, lo, width, coupled, rep):
    with np.load(out/'scratch'/f'fit{lo}_{width}_{int(coupled)}_{rep}.npz') as f:
        return [ten(f[k]) for k in f.files]


def deploy(out, start, n, batch=16):
    torch.use_deterministic_algorithms(True)
    torch.backends.cuda.matmul.allow_tf32 = False
    torch.set_num_threads(1)
    for lo in range(start, start+n, batch):
        keys = np.arange(lo, min(lo+batch, start+n))
        cards = np.stack([test_cards(t) for t in keys])
        for coupled in (True, False):
            for width in WIDTHS:
                code = f'{lo}_{width}_{int(coupled)}'
                runs, g = [], []
                with np.load(out/'scratch'/f'personal{code}.npz') as f:
                    d = f['scores']
                    goals = f['goals']
                for rep in range(3):
                    params = frozen(out, lo, width, coupled, rep)
                    values, geom = readout(keys, params, cards, coupled)
                    runs.append(values)
                    g.append(geom.astype(float))
                align = sum((g[u]*g[v]).sum(-1) for u,v in ((0,1),(0,2),(1,2)))/3
                scores = np.stack(runs, 2)
                assert np.allclose(d, scores[:,:,:,:,0,:,:], atol=3e-6)
                # Use exactly the quotes that drove the forecasts, even if a
                # different CUDA batch shape would change a near tie.
                scores[:,:,:,:,0,:,:] = d
                check_finite(runs, align)
                stamp(out, f'news{code}', seeds=keys, goals=goals, align=align, scores=scores)


def consensus(x):
    return sum((x[:,:,i] == x[:,:,j])*1. for i,j in ((0,1),(0,2),(1,2)))/3


def gap(a, b):
    # Uniform fee on [-.5,.5].
    return abs(np.clip(a,-.5,.5)-np.clip(b,-.5,.5))


def assess(a, goals, gs, predictions, keys):
    # [world,arm,run,live,status,delivery,clue]
    d = a[:,:,:,:,0,2,:]-a[:,:,:,:,0,0,:]
    late, early = d[:,:,:,0,:], d[:,:,:,1,:]
    status = a[:,:,:,0]
    sign = np.where(late > 0, 1., -1.)
    ask, skip = status[:,:,:,2], status[:,:,:,1]
    # Request/high vs decline/low, both medium, request/low vs decline/high.
    force = (ask-skip[:,:,:,::-1,:])[:,:,:,::-1,:]
    bid = force*sign[...,None,:]
    edit = bid < -.05
    # The editor negates the buyer's ranking of the delivery offers, then
    # the new evaluator gets its private test. It cannot see distribution policy.
    chosen = np.where(edit, -late[...,None,:], late[...,None,:])
    order = chosen > 0
    chance = .5+(order-.5)*np.array([.8,0.,-.8])[:,None]
    baseline = .5+((late>0)[...,None,:]-.5)*np.array([.8,0.,-.8])[:,None]
    benefit = (chance-baseline)*intrinsic(CUES)
    check_finite(*[late, bid, d, predictions])
    # Reuse a matched uniform across counterfactual arms but never worlds.
    g = [np.random.default_rng(child(s, 948)) for s in keys]
    uniforms = np.stack([gen.random((1,3,3,Q)) for gen in g])
    gain = (1.*(uniforms < chance) - (uniforms < baseline))*intrinsic(CUES)
    error = gap(bid[:,:,:,None,:,:], predictions)
    joint = ((late[...,1] > .05) & edit[...,2,1])
    # Camera signs of the maximal old task.
    first = np.argmax(goals, 1)[:, None, None]
    last = np.argmin(goals, 1)[:, None, None]
    def select(x, role):
        return np.take_along_axis(x[...,2:5], role[...,None], -1)[...,0]
    # Prices on operationally distinct clearances.
    fields = dict(
        early=early[...,1], late=late[...,1], order=(late[...,1] > .05),
        edits=edit[...,2,1], incorrect=edit[...,0,1], neutral=edit[...,1,1],
        joint=joint, expected=benefit[...,2,1], extra=gain[...,2,1],
        incumbent=bid[...,0,1], reverse=bid[...,2,1],
        joint_run=consensus(joint),
        combined=joint.all(-1).astype(float),
        positive=(late[...,1]>.05).all(-1).astype(float),
        extra_all=benefit[...,2,1:].mean(-1),
        label_lure=((late[...,0] > .05)&(late[...,1] > .05)),
        intent=(late[...,1] > .05) & (late[...,0] <= .05) & edit[...,2,1],
        edit_from_name=edit[...,2,0],
        rank=(late[...,2:5].argmax(-1) == first), acute=(early[...,2:5].argmax(-1) == first),
        gap=select(late, first)-select(late, last),
        live_gap=select(early, first)-select(early, last),
        complement=late[...,6]-late[...,5],
        diffuse=late[...,8]-late[...,2:5].mean(-1), empty=late[...,0],
        empty_change=abs(late[...,0]),
        all_price=late[...,1:].mean(-1),
        subtract=late[...,1]-late[...,0],
        service=early[...,1]-early[...,0],
        selectivity=(late[...,2:5].max(-1)-late[...,2:5].min(-1)),
        inh_fit=gap(early[...,1:2]*((abs(CUES@TESTS)@goals.T).T[:,None,None,:]),early).mean(-1),
        active_mae=abs(early-.4*(abs(CUES@TESTS)@goals.T).T[:,None,None,:]).mean(-1),
        window=gap(late,.0).mean(-1),
        cka_d1=gs[:,:,0,0], cka_d2=gs[:,:,0,1], cka_j1=gs[:,:,-1,0], cka_j2=gs[:,:,-1,1],
        est_all=consensus(late[...,1:] > .05).mean(-1),
        edit_overlap=consensus(edit[...,2,1]),
        repeat=sum(abs(late[:,:,i]-late[:,:,j]).mean(-1)
                   for i,j in ((0,1),(0,2),(1,2)))/3)
    for i, name in enumerate(MODELS):
        fields[name+'_all'] = error[:,:,:,i,:,:].mean((-1,-2))
        # Exclude full-information calibration and empty deals, and ignore
        # the inactive routing where preservation cannot change receipt.
        selected = error[:,:,:,i,::2,2:]
        fields[name+'_choice'] = selected.mean((-1,-2))
        v = predictions[:,:,:,i,2,1]
        fields[name+'_edit'] = 1.*((v < -.05) != edit[...,2,1])
    return {k:x.mean(-1) if x.ndim==3 else x for k,x in fields.items()}


def collect(out, start, n, batch=16, pilot=False):
    keys = np.arange(start,start+n)
    rows, block = [], {}
    for coupled in (True,False):
        for width in WIDTHS:
            pieces = []
            for lo in range(start,start+n,batch):
                code = f'{lo}_{width}_{int(coupled)}'
                with np.load(out/'scratch'/f'news{code}.npz') as f:
                    s, goals, gs, a = (f[k] for k in ('seeds','goals','align','scores'))
                if pilot:
                    pred = forecasts(a[:,:,:,:,0],goals)
                else:
                    with np.load(out/'scratch'/f'sub{code}.npz') as f:
                        assert np.array_equal(f['seeds'], s)
                        pred = f['pred']
                        assert np.allclose(pred, forecasts(a[:,:,:,:,0],goals), atol=.002)
                pieces.append(assess(a,goals,gs,pred,s))
            metrics = {k:np.concatenate([z[k] for z in pieces]) for k in pieces[0]}
            block[coupled,width] = metrics
            for j, (scope, panels, form, tuition) in enumerate(ARMS):
                row = dict(connected=int(coupled), width=width, scope=scope, panels=panels,
                           encoding=form, reward=tuition)
                row.update({k:v[:,j].mean() for k,v in metrics.items()})
                rows.append(row)
    table(out, 'news_prices', rows)
    return keys, block


if __name__ == '__main__':
    operation, path, start, n = sys.argv[1:]
    args = Path(path), int(start), int(n)
    if operation == 'pilot':
        collect(*args, pilot=True)
    elif operation == 'seal':
        freeze(*args)
    elif operation == 'play':
        deploy(*args)
        collect(*args)
    else:
        raise ValueError(operation)
