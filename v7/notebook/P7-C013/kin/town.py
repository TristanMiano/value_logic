"""What pressure does a stranger's purchase put on private conventions? Codex (GPT-6)."""
import itertools

import numpy as np

K = 4
SIZE = 48
DIALECTS = np.asarray(list(itertools.permutations(range(K))))
assert np.all(DIALECTS[:,0] == np.arange(24)//6)
POINT = np.eye(K, dtype=np.int32)[DIALECTS].reshape(24, K*K)
# per household: old judgment on j gives u, current message m reports h
LOOKUP = (POINT[:, :, None] * POINT[:, None, :]).reshape(24, K**4)
DIRECT = .90
BILL = .40


def market(counts):
    """Query and fallback rules learned by frequency, with random resolution of ties."""
    n = len(counts)
    denom = (K*SIZE) * K
    counts = counts.reshape(n, 24)
    raw = (counts @ POINT).reshape(n,K,K)
    raw_correct = raw.max(axis=-1).sum(axis=-1)
    history = (counts @ LOOKUP).reshape(n, K,K,K,K)
    hits = history.max(axis=-1)
    naive = hits.sum((2,3))  # conditional expected number correct at each j
    answers = history == hits[..., None]
    probs = answers / answers.sum(axis=-1, keepdims=True)
    # shape: world x probe symbol x teacher. Each teacher sends a fair current symbol.
    teaching = np.stack([
        probs[:, j].reshape(n, K**3) @ LOOKUP[:, j*K**3:(j+1)*K**3].T / K
        for j in range(K)], axis=1)
    best_j = naive == naive.max(axis=-1,keepdims=True)
    flex = (teaching*best_j[...,None]).sum(axis=1)/best_j.sum(axis=1,keepdims=True)
    archived = teaching.mean(axis=1)
    # oracle receipts available as integer counts over equally weighted assignments
    uniform = naive.sum(axis=1)/(denom*K)
    chosen = naive.max(axis=1)/denom
    np.testing.assert_allclose((counts*archived).sum(1)/(K*SIZE), uniform)
    np.testing.assert_allclose((counts*flex).sum(1)/(K*SIZE), chosen)
    return dict(raw=raw_correct/denom, archived=uniform, chosen=chosen,
                score_archive=archived, score_choice=flex)


def born(rng, frequencies, scores, mu=.004, beta=8.):
    """Independent reproduction within each district. Infrequent new private dialects."""
    n = len(frequencies)
    w = frequencies * np.exp(beta*scores.reshape(n, K, 6))
    p = (1-mu)*w/w.sum(axis=-1,keepdims=True) + mu/6
    # Tabulate inverse-CDF assignments without storing any lineage history.
    draws = rng.random((n,K,SIZE))
    cut = np.cumsum(p, axis=-1)
    less = (draws[:,:,None,:] < cut[:,:,:-1,None]).sum(axis=-1)
    return np.diff(less,axis=-1,prepend=0,append=SIZE)


def decision(counts, method='archive', uses=8, assigned=False):
    values = market(counts)
    field = dict(archive='archived', choice='chosen')[method]
    willingness = (values[field] - np.maximum(values['raw'], DIRECT))*uses
    sold = willingness > BILL
    # In this design any raw accuracy is <= .625. Otherwise account for its effect.
    assert np.all(values['raw'] <= DIRECT)
    score = values[f'score_{method}'] * (sold | assigned)[:,None]
    summary = {k: values[k] for k in ('raw','archived','chosen')}
    summary.update(sold=sold, gross=values[field], value=willingness,
                   net=np.where(sold, values[field]-BILL/uses, DIRECT))
    return score, summary


def follow(name, n, seed, periods):
    rng = np.random.default_rng(seed)
    counts = np.full((n,K,6),SIZE//6,dtype=int)
    t = 0
    def event():
        return dict(name=name, generation=t, **{k:v.mean() for k,v in metrics.items()})
    history = []
    averages = []
    for length,method,uses,assigned in periods:
        sums = {}
        for day in range(length):
            score,metrics = decision(counts, method, uses, assigned)
            if day in (0,7,15,31,63,127,length-1):
                history.append(event())
            if day >= length-32:
                for key,val in metrics.items():
                    sums[key] = sums.get(key, 0.) + val/min(length,32)
            counts = born(rng,counts,score)
            t += 1
        averages.append(sums)
    return history, averages
