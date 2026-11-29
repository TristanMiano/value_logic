"""Price and choose a coordinate after receiving a compressed archive."""

import argparse
from fractions import Fraction
import json
from math import lcm, log2
from pathlib import Path

from flagged_codes import best_partition
import numpy as np
from scipy.optimize import brentq, minimize_scalar


def entropy(p):
    if p == 0 or p == 1:
        return 0.
    return -p*log2(p)-(1-p)*log2(1-p)


def finite_partitions(m):
    words = 1 << m
    scale = lcm(*range(1, words+1))*words
    observations = [sum(1 << x for x in range(words) if (x >> j)&1) for j in range(m)]
    pop = np.array([x.bit_count() for x in range(1 << words)], np.int32)
    costs = np.zeros(len(pop), np.int64)
    for cell in range(1,len(pop)):
        size = int(pop[cell])
        yes = [(cell & col).bit_count() for col in observations]
        worst = max(k*(size-k) for k in yes)
        costs[cell] = worst*(scale//(size*words))
    result = []
    for bits in range(1,m):
        candidates = [best_partition(costs,pop,k) for k in range(1,(1 << bits)+1)]
        cost, cells = min(candidates,key=lambda pair: pair[0])
        result.append(dict(bits=bits, loss=str(Fraction(int(cost),scale)),
                           cells=[[x for x in range(words) if (int(s) >> x)&1] for s in cells]))
    return result


def syndrome_distribution(cols, r, p):
    grid = np.arange(1 << r)
    prob = np.zeros(len(grid))
    prob[0] = 1.
    for h in cols:
        prob = (1-p)*prob + p*prob[grid ^ h]
    return prob


def posterior(cols, r, p):
    """Marginal estimation over all syndromes, with no word sampling."""
    grid = np.arange(1 << r)
    prob = syndrome_distribution(cols,r,p)
    if np.any(prob <= 0):
        raise ArithmeticError("Each syndrome must have positive probability.")
    # Invert the one-bit mixture to recover each leave-one-coordinate law.
    ones = p/(1-2*p)*np.array([(1-p)*np.mean(prob[grid ^ h]/prob)-p for h in cols])
    assert np.all((ones >= -1e-9) & (ones <= 1+1e-9))
    return ones, .5*np.sum(abs(prob-1/len(prob)))


def encode_batch(words, cols, r, p, rng):
    """Privately sample conditional noise, transmit only the information bits."""
    indices = np.arange(1 << r)
    suffix = [np.zeros(len(indices))]
    suffix[0][0] = 1.
    for h in reversed(cols):
        tail = suffix[-1]
        suffix.append((1-p)*tail+p*tail[indices ^ h])
    x = np.asarray(words,dtype=np.int8)
    residual = np.bitwise_xor.reduce(x * np.asarray(cols), axis=1)
    codeword = x.copy()
    for j,h in enumerate(cols):
        tail = suffix[-2-j]
        denom = suffix[-1-j][residual]
        flip = rng.random(len(x)) < p*tail[residual ^ h]/denom
        residual[flip] ^= h
        codeword[:,j] ^= flip
    assert (residual == 0).all()
    k = len(cols)-r
    parity = np.bitwise_xor.reduce(codeword[:,:k]*np.asarray(cols[:k]),axis=1)
    reconstruction = np.column_stack([codeword[:,:k], *[(parity>>j)&1 for j in range(r)]])
    assert np.array_equal(reconstruction,codeword)
    return codeword


def exhaustive(cols, r, p):
    m = len(cols)
    counts = np.zeros((1 << (m-r),m))
    masses = np.zeros(len(counts))
    synd = syndrome_distribution(cols,r,p)
    for x in range(1 << m):
        source = np.array([(x>>j)&1 for j in range(m)])
        s = np.bitwise_xor.reduce(source*cols)
        row_sum = 0.
        for y in range(len(counts)):
            info = np.array([(y>>j)&1 for j in range(m-r)])
            parity = np.bitwise_xor.reduce(info*cols[:m-r])
            code = np.r_[info,[(parity>>j)&1 for j in range(r)]]
            bits = source ^ code
            weight = int(sum(bits))
            prob = p**weight*(1-p)**(m-weight)/synd[s]
            row_sum += prob
            masses[y] += prob/(1<<m)
            counts[y] += prob*bits/(1<<m)
        assert abs(row_sum-1) < 1e-12
    want,_ = posterior(cols,r,p)
    assert np.max(abs(masses-1/len(counts))) < 1e-12
    assert np.max(abs(counts/masses[:,None]-want)) < 1e-12


def sparse_codes(rng):
    result = []
    for m,r,count in [(12,5,12),(24,8,12),(32,12,8),(32,16,3),(48,12,5)]:
        best = None
        for _ in range(count):
            cols = [*rng.integers(1,1<<r,size=m-r).tolist(), *[1<<j for j in range(r)]]
            def loss(p):
                ones,_ = posterior(cols,r,p)
                return float(np.max(ones*(1-ones)))
            opt = minimize_scalar(loss,bounds=(.025,.4),method="bounded",
                                  options={"xatol":1e-5})
            if best is None or opt.fun < best[0]:
                best = (float(opt.fun),float(opt.x),cols)
        worst,p,cols = best
        ones,tv = posterior(cols,r,p)
        n = 16000
        x = rng.integers(0,2,size=(n,m),dtype=np.int8)
        codeword = encode_batch(x,cols,r,p,rng)
        measured = np.mean(x!=codeword,axis=0)
        assert np.max(abs(measured-ones)) < .02
        asymptotic_p = brentq(lambda q: entropy(q)-r/m,1e-12,.5)
        result.append(dict(files=m,transmitted_bits=m-r,matrices_tried=count,columns=cols,
                           private_temperature=p,marginal_error_range=[ones.min(),ones.max()],
                           normalized_posterior_loss=worst,syndrome_tv=tv,
                           entropy_lower_loss=asymptotic_p*(1-asymptotic_p),
                           sampling_check_words=n,largest_sampling_error=max(abs(measured-ones))))
    return result


def main():
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument("--output",type=Path,default=Path("inspection.json"))
    path = args.parse_args().output
    rng = np.random.default_rng(230726)
    exhaustive(np.array([3,5,6,7,1,2,4]),3,.17)
    finite = {m:finite_partitions(m) for m in (2,3,4)}
    rates = []
    for e in (.025,.05,.1,.15):
        p = (1-np.sqrt(1-4*e))/2
        rates.append(dict(tolerance=e,late_rate=1-entropy(p),early_uniform_rate=1-entropy(2*e)))
    data = dict(loss_units="one unit is the largest reservation, .225",
                finite_deterministic=finite,asymptotic_rates=rates,syndrome_codes=sparse_codes(rng))
    path.write_text(json.dumps(data,indent=2)+"\n",encoding="utf-8",newline="\n")


if __name__ == "__main__":
    main()
