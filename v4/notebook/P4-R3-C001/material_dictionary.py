"""Blind linkages and decision certificates between two SFU measurement blocks."""

from itertools import combinations, permutations

import numpy as np

from lamp_contracts import convex_transfer
from lamp_transfer import normalize
from spectral_data import cie_table, paired_lamps

NAMES = ("lamps alone","mean luminance","nearest brightness","convex brightness",
         "spectral angle","convex spectrum")


def scores(x, o, lamp, output, eye, cap):
    """Predict a new sample's readings for one proposed old identity."""
    distances = np.linalg.norm(x-lamp,axis=1)
    j = int(np.argmin(distances))
    y = output@eye
    mix = convex_transfer(x,lamp,cap) @ o
    similarity = (o @ output)/(np.linalg.norm(o,axis=1)*np.linalg.norm(output))
    return (distances[j], abs((o@eye).mean()-y), abs(o[j]@eye-y), abs((mix-output)@eye),
            np.arccos(np.clip(np.max(similarity),-1,1)), abs(mix-output)@eye)


def records():
    eye = cie_table("CIE_xyz_1931_2deg.csv",np.arange(380,781,4))[:,1]
    cap = np.maximum.accumulate(eye[::-1])[::-1]
    blocks = paired_lamps()
    # Use the new-record order below for every method; the old names never
    # break a match tie. The key is used only for evaluation.
    shared = [i for i,g in enumerate(blocks) if len(g)>1]
    order = [shared[j] for j in (4,0,5,2,1,3)] + [i for i,g in enumerate(blocks) if len(g)==1]
    truth = np.array([shared.index(i) for i in order[:6]])
    old = [normalize(blocks[i][1],eye) for i in shared]
    average = np.array([(o@eye).mean() for _,o in old])
    high = average > np.median(average)
    costs = np.empty((len(order),11,len(old),len(NAMES)))
    threshold = np.empty((len(old),len(NAMES)))
    old_costs = np.empty((len(old),19,len(old),len(NAMES)))
    for j,(x,o) in enumerate(old):
        loo = [scores(x[np.arange(len(x))!=k],o[np.arange(len(x))!=k],x[k],o[k],eye,cap)
               for k in range(len(x))]
        threshold[j] = np.max(loo,axis=0)
        for a,(lamps,outputs) in enumerate(old):
            if j == a:
                old_costs[a,:,j,:] = loo
            else:
                old_costs[a,:,j,:] = [scores(x,o,lamp,output,eye,cap)
                                      for lamp,output in zip(lamps,outputs)]
        for i,s in enumerate(order):
            lamps,outputs = normalize(blocks[s][0],eye)
            for k,(lamp,output) in enumerate(zip(lamps,outputs)):
                costs[i,k,j] = scores(x,o,lamp,output,eye,cap)
    return costs, truth, high, threshold, old_costs


def best_masks(x,axis=-1):
    return np.isclose(x,x.min(axis=axis,keepdims=True),rtol=0,atol=1e-12)


def compare(costs,truth,high,perms):
    labels = np.arange(6)
    for size in (1,2):
        totals = np.zeros((len(NAMES),4))
        cases = 0
        for take in combinations(range(11),size):
            C = costs[:6,take,:,:].mean(axis=1)
            for m in range(len(NAMES)):
                single = best_masks(C[:,:,m])
                right_single = (single[labels,truth]/single.sum(axis=1)).mean()
                totalscores = C[labels,perms,m].sum(axis=1)
                best = perms[best_masks(totalscores)]
                totals[m] += [right_single, np.mean(best==truth), np.mean(high[best]==high[truth]),
                              np.mean(np.all(best==truth,axis=1))]
            cases += 1
        print(f"{cases} designs with {size} pilot(s): individual ID, assigned ID, "
              "assigned top-half decision, whole dictionary")
        for label,stats in zip(NAMES,totals/cases):
            print(f"{label:18}", np.round(stats,4))


def robustness(costs,truth,high,perms):
    dist = np.sum(perms[:,None,:]!=perms[None,:,:],axis=2)
    np.fill_diagonal(dist,1)  # numerator zero on diagonal
    labels = np.arange(6)
    actual = np.flatnonzero((perms==truth).all(axis=1)).item()
    for m in (3,5):
        for radius in (.005,.02):
            included = stable_id = exact_id = stable_dec = right_dec = 0
            sizes = []
            for k in range(11):
                total = costs[labels, k, perms, m].sum(axis=1)
                required = ((total[:,None]-total[None,:])/(2*dist)).max(axis=1)
                ok = required <= radius+1e-12
                included += int(ok[actual])
                choices = perms[ok]
                sizes.append(len(choices))
                idfixed = np.all(choices==choices[0],axis=0)
                decfixed = np.all(high[choices]==high[choices[0]],axis=0)
                stable_id += int(idfixed.sum())
                exact_id += int((idfixed & (choices[0]==truth)).sum())
                stable_dec += int(decfixed.sum())
                right_dec += int((decfixed & (high[choices[0]]==high[truth])).sum())
            print(NAMES[m],radius,"eligible maps min/median/max",
                  np.quantile(sizes,[0,.5,1]).astype(int),
                  "correct map included /11",included,
                  "stable/right ID and top-half /66",stable_id,exact_id,stable_dec,right_dec)


def open_inventory(costs,truth,threshold):
    for m in (3,4,5):
        valid = costs[:,:,:,m] <= threshold[None,None,:,m]+1e-12
        seen = valid[:6]
        contains = seen[np.arange(6),:,truth].sum()
        only = seen.sum(axis=2)==1
        unique_correct = (only & seen[np.arange(6),:,truth]).sum()
        novel = valid[6:]
        print(NAMES[m], "old maximum recheck, true label admitted", contains, "/66, unique correct",
              unique_correct, "/66, unknown surfaces accepted as any old",novel.any(axis=2).sum(),"/55")


def train_gate(old, query, truth):
    """Tune novelty rejection on prior material identities alone."""
    correct_old = np.repeat(np.arange(6),19)
    correct_test = np.repeat(truth,11)
    for m in (3,4,5):
        seen = old[:,:,:,m].reshape(-1,6)
        missing = seen.copy()
        missing[np.arange(len(seen)),correct_old] = np.inf
        C = query[:,:,:,m].reshape(-1,6)
        for relative in (False,True):
            def distance(data):
                ranked = np.sort(data,axis=1)
                return ranked[:,0]/np.maximum(ranked[:,1],1e-15) if relative else ranked[:,0]
            yes, no, test = (distance(v) for v in (seen,missing,C))
            correct = seen.argmin(axis=1) == correct_old
            thresholds = np.unique(np.r_[-1.,yes,no])
            # Balance first-choice identification on returning material against
            # falsely accepting a material removed from the old inventory.
            quality = [np.sum((yes<=r)&correct) - np.sum(no<=r) for r in thresholds]
            threshold = thresholds[np.argmax(quality)]  # lowest cutoff on ties
            hit = test[:66] <= threshold
            recognized = C[:66].argmin(axis=1) == correct_test
            accepted = test[66:] <= threshold
            print(NAMES[m],"ratio" if relative else "absolute",f"cutoff {threshold:.5f}",
                  "correct returning / wrong returning / rejected returning",
                  sum(hit & recognized),sum(hit & ~recognized),sum(~hit),
                  "unknown accepted /55",sum(accepted))


if __name__ == "__main__":
    C, truth, high, tolerances, old = records()
    maps = np.array(list(permutations(range(6))))
    compare(C,truth,high,maps)
    robustness(C,truth,high,maps)
    open_inventory(C,truth,tolerances)
    train_gate(old,C,truth)
