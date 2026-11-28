"""Transfer an old area contrast when both physical exemplars must be renewed."""
import argparse
from collections import defaultdict
from pathlib import Path

import numpy as np

from code_handoffs import margins
from human_labels import CHAINS,load


def evaluate(rows,area,mode):
    original=int(np.argmax(area)),int(np.argmin(area))
    if rows[0][original[0]]==rows[0][original[1]]:
        return np.zeros(5)
    states={original:1.}
    reads=0.
    carry=0.
    for old,new in zip(rows,rows[1:]):
        candidates=defaultdict(list)
        for a in range(len(area)):
            for b in range(len(area)):
                if old[a]!=old[b] and new[a]!=new[b]:
                    candidates[old[a],old[b]].append((a,b))
        nxt=defaultdict(float)
        for (i,j),mass in states.items():
            if mode=="keep":
                if new[i]!=new[j]:
                    nxt[i,j]+=mass
                continue
            choices=[(a,b) for a,b in candidates[old[i],old[j]]
                     if a!=i and a!=j and b!=i and b!=j]
            eligible=choices
            if mode in ("meter","meter or carry"):
                eligible=[(a,b) for a,b in choices if area[a]>0>=area[b]]
                tests=(len(choices)+1)/(len(eligible)+1) if eligible else len(choices)
                reads+=2*mass*tests
            if eligible:
                each=mass/len(eligible)
                for pair in eligible:
                    nxt[pair]+=each
            elif mode in ("carry","meter or carry") and new[i]!=new[j]:
                nxt[i,j]+=mass
                carry+=mass
        states=nxt
    alive=sum(states.values())
    correct=sum(w for (a,b),w in states.items() if area[a]>0>=area[b])
    inverted=sum(w for (a,b),w in states.items() if area[b]>0>=area[a])
    return np.array([alive,correct,inverted,reads,carry])


def fresh_grounding(rows,area,draws=1024):
    original=int(np.argmax(area)),int(np.argmin(area))
    if rows[0][original[0]]==rows[0][original[1]]:
        return np.zeros(3)
    spare=np.array([i for i in range(len(area)) if i not in original])
    rng=np.random.default_rng(71918)
    complete=reads=stages=0
    for _ in range(draws):
        deck=iter(rng.permutation(spare))
        for old,new in zip(rows,rows[1:]):
            seen=[set(),set()]
            for item in deck:
                reads+=1
                side=int(area[item]>0)
                # Both outgoing and incoming readers see distinct signs.
                pair=(old[item],new[item])
                if any(p!=pair[0] and q!=pair[1] for p,q in seen[1-side]):
                    stages+=1
                    break
                seen[side].add(pair)
            else:
                break
        else:
            complete+=1
    return np.array([complete,reads,stages])/draws


def main(directory):
    data=load(directory)
    triangles=[r.triangle for r in data[1,"A",1,"s"]]
    area=np.array([margins(t)[4] for t in triangles])
    for exp,chains in CHAINS.items():
        results=defaultdict(list)
        fresh=[]
        for chain in chains:
            rows=[[r.word for r in data[exp,chain,g,"s"]] for g in range(1,11)]
            fresh.append(fresh_grounding(rows,area))
            for mode in ("keep","replace","carry","meter","meter or carry"):
                result=evaluate(rows,area,mode)
                assert 0<=result[1]<=result[0]+1e-10 and result[0]<=1+1e-10
                if "meter" in mode:
                    assert abs(result[1]-result[0])<1e-10
                results[mode].append(result)
        print("condition",exp,"mass surviving, physically right, inverted, expected physical reads, allowed carries")
        for mode,values in results.items():
            print(" ",mode,np.mean(values,axis=0).round(5))
        print("  never reuse a checked specimen: finished, reads, completed handoffs",np.mean(fresh,axis=0).round(5))


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory",type=Path)
    main(parser.parse_args().directory)
