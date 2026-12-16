"""Counterfactual catalog. Replace seller training seeds only."""
from pathlib import Path
from types import SimpleNamespace
import sys
import numpy as np
from lessons import write
from panel import Panel, game, split, neural, stream, pairs, BUYERS
import lessons


class NewSellers(Panel):
    def __post_init__(self):
        g,r,u,z = game(self.name)
        self.g = g
        self.r = r
        self.pay = u[:,:len(BUYERS)]
        self.truth = dict(control=z,chance=u)[self.world]
        fit, readers, self.market, self.test = split(g,self.seed)
        self.q, self.first, self.last,_ = neural(g,730000+self.seed,fit,self.truth,
                                                self.width,self.steps,self.depth,self.twin)
        f = g.raw.shape[1]
        rand = stream(g.name,self.seed,3).uniform(-f**-.5,f**-.5,size=(f+1,self.width))
        initial = np.maximum(g.raw @ rand[:-1]+rand[-1],0)
        self.views = [g.raw,initial,np.empty((g.n,0)),*self.first]
        self.indices = [stream(self.name,self.seed,2,i).permutation(readers)
                        for i in range(len(BUYERS))]
        self.trades = [pairs(g,x) for x in (self.market,self.test)]


if __name__=="__main__":
    dest,name,first,count=sys.argv[1:]
    lessons.Panel=NewSellers
    write(SimpleNamespace(dest=Path(dest),name=name,world="control",width=32,first=int(first),
                          count=int(count),twin=False,steps=400,depth=3))
