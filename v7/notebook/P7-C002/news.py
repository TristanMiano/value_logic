"""Price a message as the change in the value of a decision made after reading it."""
import sys
from pathlib import Path
import numpy as np
from forecasters import FORMS, TARGETS, CHECK, LEVEL, boundaries, targets, J
from rentals import frame, daily, hourfile


def using(value, cut):
    """Independent deployment prices uniform on [0,1]."""
    return (value-.5*cut)*cut


def readers(fc, public, y, begin, end, users=CHECK, public_weight=0., shrink=4):
    """Fit one question and response per person, objective and channel.
    Shape fc = buyer, date, channel. Calibration on dates [begin,end).
    No dependence on y[end:]. Hard decision = buy when deployment price < cutoff.
    """
    z = fc[:,begin:end]
    q = np.quantile(z, LEVEL, axis=1)
    reply = z[None] > q[:,:,None,:]
    count = reply.sum(axis=2)
    cuts, queries, spreads = [],[],[]
    i,j = np.indices((len(fc),fc.shape[-1]))
    for role in users:
        value = y[begin:end,role]
        reference = public[:,role]*public_weight
        r = value-reference[begin:end]
        # Independent uniform deployment prices make squared error the decision loss.
        mu = r.mean()
        ry = np.einsum("kbtj,t->kbj", reply, r-mu)
        dy = ry/(count+shrink)
        dn = -ry/(end-begin-count+shrink)
        # Best question after partial pooling toward the uninformative prediction.
        gain = ry*(dy-dn)-.5*(count*dy**2+(end-begin-count)*dn**2)
        chosen = gain.round(12).argmax(0)
        qstar = q[chosen,i,j]
        a,b = dn[chosen,i,j], dy[chosen,i,j]
        fitted = np.where(fc>qstar[:,None,:], b[:,None,:], a[:,None,:])
        result = (reference[None,:,None]+mu+fitted).clip(0.,1.)
        result[...,0] = value.mean()
        result[...,1] = public[None,:,role]
        cuts.append(result)
        queries.append(qstar)
        spreads.append(b-a)
    return np.stack(cuts,1),np.stack(queries,1),np.stack(spreads,1)


def improvement(cuts,y,users=CHECK):
    u = using(y[:,list(users)].T[None,:,:,None], cuts)
    return u-u[..., :1]


def load(tmp, width, step=64, depth=1, label="dc", starts=(1,)):
    fc = []
    for first in starts:
        with np.load(tmp/f"fc_{label}_{width}_{depth}_{first}.npz") as z:
            fc.append(z["fc"][(16,64,192).index(step)])
            public = z["pub"]
    return np.concatenate(fc),public


def pilot(tmp):
    df = frame(daily(hourfile(tmp)))
    u = targets(df)
    n, b = boundaries(len(df))
    print(n, b, len(df))
    print(np.corrcoef(u[b:,0],u[b:,1])[0,1])
    for w in (4,32,128):
        for step in (16,64,192):
            signals,pub = load(tmp,w,step)
            cut,q,d = readers(signals,pub,u,n,b)
            inc = improvement(cut,u)
            if w==32 and step==64:
                for j, name in enumerate(FORMS):
                    print(name, np.round(inc[:,:,:b,j][:,:,n:].mean((0,2))*1000,3),
                          np.round(inc[:,:,b:,j].mean((0,2))*1000,3))
            g = inc[:,:2,b:,-6:].mean(2)
            print(w,step,np.round(g.mean((0,1))*1e3,3),
                np.round((g.argmax(-1)[:,0]==g.argmax(-1)[:,1]).mean(),3))


if __name__=="__main__":
    pilot(Path(sys.argv[1]))
