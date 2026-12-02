"""Find a bridge with the ordinary course's joined endpoints, without one-step resets."""

from itertools import permutations

import numpy as np

from reset_bench import CODE, LEFT, RIGHT
from reset_customers import old_boards, outside_lamps
from rule_accounts import BETA, ETA, outside


class CandidateMaps:
    def __init__(self):
        self.codes = np.array(list(permutations(range(8))), dtype=np.uint8)
        labels = np.arange(256,dtype=np.uint16)
        self.rules = np.zeros((len(self.codes),256),dtype=np.uint8)
        for j in range(8):
            bits = (labels[None,:] >> self.codes[:,j,None]) & 1
            self.rules |= (bits << j).astype(np.uint8)
        self.boards = old_boards(LEFT)
        self.single = np.full((self.boards.shape[1],128),-1,dtype=int)
        for h,bs in enumerate(self.boards.T):
            for b in np.flatnonzero(np.bincount(bs,minlength=128)==1):
                self.single[h,b] = int(np.flatnonzero(bs==b)[0])
        self.old = sorted(set(self.single[self.single>=0].tolist()))

    def exact(self,width,steps):
        y = outside_lamps(RIGHT,width,steps)
        _, classes = np.unique(np.packbits(y,axis=1),axis=0,return_inverse=True)
        profiles = classes[self.rules[:,self.old]]
        _, counts = np.unique(profiles,axis=0,return_counts=True)
        print("width/steps, different outside rules, identifiable maps by singleton endpoints",
              width,steps,len(set(classes)),len(counts),"largest class",counts.max())
        # Greedy lower-cost selection from full future response profiles.
        partition = np.zeros(len(self.codes),dtype=np.int32)
        chosen = []
        while len(chosen)<len(self.old):
            best = None
            for j,f in enumerate(self.old):
                if f in chosen:
                    continue
                label = partition.astype(np.int64)*256 + profiles[:,j]
                _, inv, mult = np.unique(label,return_inverse=True,return_counts=True)
                pairs = int(np.sum(mult*(mult-1))//2)
                if best is None or pairs<best[0]:
                    best = (pairs, f, inv)
            if len(np.unique(best[2])) == len(np.unique(partition)):
                break
            _, f, partition = best
            chosen.append(f)
            if len(np.unique(partition)) == len(counts):
                break
        print("old singleton rules sufficient for full attainable partition",chosen)
        return len(counts),chosen

    def sample(self,width,steps,seed,n,checkpoints):
        rng = np.random.default_rng(seed)
        y = outside_lamps(RIGHT,width,steps)
        true = int(np.flatnonzero(np.all(self.codes==np.array(CODE),axis=1))[0])
        q = y.mean(axis=0)
        w = ((1-BETA)/256)/((1-BETA)/256+BETA/128)
        ll = np.zeros(len(self.codes))
        used = 0
        best = None
        for i in range(1,n+1):
            f = int(rng.integers(256))
            h = int(rng.integers(self.boards.shape[1]))
            x = int(rng.integers(len(q)))
            b = int(self.boards[f,h]) if rng.random()>=BETA else int(rng.integers(128))
            observed = y[self.rules[true,f],x] ^ (rng.random()<ETA)
            # Half the practice boards are saved. Randomly opposed customers give
            # a physical reading on half the offers after the signed right is decoded.
            saved = rng.random()<.5
            light = rng.random()<.5
            price = rng.random()
            forecast = .25 + .5*(int(outside(width)[x])&1)
            sale = price < (forecast if light else 1-forecast)
            single = self.single[h,b]
            if saved and sale and single>=0:
                cash = float(light==bool(observed)) - price
                signed = (cash+price>.5) if light else (cash+price<=.5)
                p = ETA+(1-2*ETA)*(w*y[self.rules[:,single],x]+(1-w)*q[x])
                ll += np.log(p if signed else 1-p)
                used += 1
            if i in checkpoints:
                best = int(np.argmax(ll))
                post = np.exp(ll-ll.max())
                print("ordinary offers, singleton sales, true rank/post, best code",width,seed,i,used,
                      int(np.count_nonzero(ll>ll[true]))+1,round(float(post[true]/post.sum()),8),
                      self.codes[best].tolist())
        return tuple(self.codes[best].tolist())


def main():
    maps = CandidateMaps()
    print("old hidden rules identified by at least one noiseless singleton board",len(maps.old))
    for steps in (1,2,4,6):
        maps.exact(9,steps)
    for width,steps in ((9,3),(11,4)):
        maps.exact(width,steps)
        for seed in (331,2311,5013):
            maps.sample(width,steps,seed,8192,(512,2048,8192))


if __name__ == "__main__":
    main()
