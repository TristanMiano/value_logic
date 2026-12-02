"""Generate a critic's aggregate cash labels from physically compatible pilot offers."""

import os
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["OMP_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"

from dataclasses import dataclass

import numpy as np

from one_more_lamp import field, future_metric, rotations
from reset_bench import CODE, LEFT, RIGHT, source_tables
from reset_customers import Workshop, old_boards, outside_lamps, table_ids
from rule_accounts import BETA, ETA, split_levels


USERS = 100
PRICES = .8
DISABLED = 2.5


@dataclass
class Trades:
    files: np.ndarray
    expected: np.ndarray
    actual: np.ndarray | None
    surplus: np.ndarray


class Docket:
    def __init__(self):
        tables = source_tables("full")
        codes = rotations(CODE)
        shop = Workshop(LEFT, RIGHT, tables, np.full(len(tables), 1/len(tables)))
        self.boards = old_boards(LEFT)
        self.g = future_metric(shop,codes)
        self.future = np.stack([shop.chance(c,1)[1] for c in codes]).astype(np.float32)
        self.lamps = np.stack([outside_lamps(RIGHT,11,4)[table_ids(tables[:,c])] for c in codes])
        raw3 = field(tables,codes,3)[0]
        self.third = raw3
        third = shop.weights @ raw3
        self.reads = []
        for t in (1,2,4):
            sensor = field(tables,codes,t)
            marginal = np.stack([shop.weights @ y for y in sensor])
            joint = np.stack([shop.weights @ (raw3*y) for y in sensor])
            self.reads.append(np.stack([(marginal-joint)/(1-third),joint/third]).astype(np.float32))
        # Shape: prior three-step reading, hidden map, old start, board, next start.
        assert np.allclose(field(tables,codes,3),raw3[None,:,:])

    def information(self, odds):
        p = odds.mean(axis=-1)
        shift = (odds-p[...,None])/3
        return USERS*np.einsum("...i,ij,...j->...",shift,self.g,shift)/(p*(1-p))

    def old(self,rng,shape):
        f = rng.integers(256,size=shape)
        h = rng.integers(self.boards.shape[1],size=shape)
        b = np.where(rng.random(size=shape)<BETA,rng.integers(128,size=shape),self.boards[f,h])
        return f,h,b

    def offers(self,n,rng,levels):
        files = np.empty((n,3,4),dtype=np.float32)
        for j,dossier in enumerate(self.reads):
            f,h,b = self.old(rng,n)
            x = rng.choice(levels,size=n)
            seen = (rng.random(n)<self.third[f,x]).astype(int)
            files[:,j,:3] = dossier[seen,:,h,b,x]
            price = rng.random(n)*PRICES
            files[:,j,3] = np.where(rng.random(n)<.12,DISABLED,price)
        return files

    def cash(self,files,surplus,rng):
        n=len(files)
        wallet=np.zeros(n,dtype=np.float32)
        i=surplus.argmax(axis=1)
        chosen=np.flatnonzero(surplus[np.arange(n),i]>0)
        for group in np.array_split(chosen, max(1,(len(chosen)+799)//800)):
            if not len(group):
                continue
            seq=np.arange(len(group))
            kind=rng.integers(3,size=len(group))
            p=files[group,i[group],:3]
            read=rng.random(len(group))<p[seq,kind]
            likelihood=np.where(read[:,None],p,1-p)
            w=likelihood/likelihood.sum(axis=1,keepdims=True)
            shape=(len(group),USERS)
            f,h,b=self.old(rng,shape)
            x=rng.integers(self.lamps.shape[2],size=shape)
            y=self.lamps[kind[:,None],f,x].astype(bool) ^ (rng.random(size=shape)<ETA)
            judges=self.future[:,h,b,x]
            baseline=judges.mean(axis=0)
            revised=np.einsum("ni,inu->nu",w,judges)
            light=rng.random(size=shape)<.5
            fee=rng.random(size=shape)
            bought=fee<np.where(light,revised,1-revised)
            oldbuy=fee<np.where(light,baseline,1-baseline)
            # All future prices and lamps are the same for the two lawful policies.
            different=bought.astype(int)-oldbuy.astype(int)
            wallet[group]=np.sum(different*((light==y)-fee),axis=1)-files[group,i[group],3]
        return wallet

    def sample(self,n,seed,held=False,settle=True):
        rng=np.random.default_rng(seed)
        levels=split_levels()[int(held)]
        files=self.offers(n,rng,levels)
        surplus=self.information(files[:,:,:3])-files[:,:,3]
        optimal=np.maximum(surplus.max(axis=1),0)
        actual=self.cash(files,surplus,rng) if settle else None
        return Trades(files,optimal.astype(np.float32),actual,surplus)


if __name__ == "__main__":
    d=Docket()
    for held in (False,True):
        t=d.sample(50_000,3821+held,held)
        gap=t.actual-t.expected
        print("held, acted, mean expected/settled, paired standard error",held,
              (t.expected>0).mean(),t.expected.mean(),t.actual.mean(),gap.std()/np.sqrt(len(gap)))
        print("right values at 10/50/90/99 percentiles",
              np.quantile(t.surplus+t.files[:,:,3],[.1,.5,.9,.99],axis=0).round(4).tolist())
