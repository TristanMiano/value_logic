"""Which threshold customers need the environmental join to choose a cultivar?"""

from itertools import product

import numpy as np

from field_keys import Register
from field_trials import DEFAULT, TRAITS, blocks, load_plots


def main():
    reg=Register()
    means,ids,_=load_plots(DEFAULT)
    panel=blocks(means,ids,TRAITS)
    later=np.array([v for k,v in panel.items() if k[0]>=2018])/(2*(len(ids)-1))
    labels=("maximin marginals","random pairing","matched optimum")
    returns=[]
    changed=0
    for a,b in product((.25,.5,.75),repeat=2):
        y=reg.y>=a; p=reg.p>=b
        ny=y.sum(axis=0); np_=p.sum(axis=0)
        lower=np.maximum(0,ny+np_-reg.n)
        old=(y&p[reg.match]).sum(axis=0)
        upper=np.minimum(ny,np_)
        assert np.all(lower<=old) and np.all(old<=upper)
        decisions=np.array([lower.argmax(),(ny*np_).argmax(),old.argmax()])
        results=((later[:,:,0]>=a)&(later[:,:,1]>=b)).sum(axis=0)
        changed+=int(old[decisions[0]]<old.max())
        returns.append(results[decisions]/len(later))
        print("thresholds",a,b,"selected",reg.names[decisions].tolist(),
              "old success /55",old[decisions].tolist(),"later /25", results[decisions].tolist(),
              "number tied on robust floor",int((lower==lower.max()).sum()))
    print("cases of strictly improved old choice",changed,"equal-grid later averages",
          dict(zip(labels,np.array(returns).mean(axis=0).tolist())))


if __name__=="__main__":
    main()
