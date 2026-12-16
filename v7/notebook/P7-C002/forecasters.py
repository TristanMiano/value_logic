"""Private judgments and transparent alternatives on time-ordered rental days."""
from pathlib import Path
import sys
import numpy as np
from rentals import PUBLIC, PRIVATE, TARGETS, frame, daily, hourfile

WIDTHS = (4,32,128)
STEPS = (16,64,192)
FORMS = (("constant", "public", "am", "late", "early", "temp", "humid", "wind") +
         tuple("ridge_"+k for k in TARGETS)+tuple("net_"+k for k in TARGETS))
J = len(FORMS)
CHECK = (0, 1, 2)
LEVEL = (.05,.15,.25,.375,.5,.625,.75,.85,.95)


def boundaries(n):
    return (int(n*.40), int(n*.65))


def features(data, n):
    # Every feature scale is estimated from the fitting portion only.
    raw = data[list(PUBLIC+PRIVATE)].to_numpy(float)
    avg = raw[:n].mean(0)
    sd = raw[:n].std(0).clip(1.e-8)
    return ((raw-avg)/sd).clip(-4.,4.)


def targets(data):
    return data[list(TARGETS)].to_numpy(float)


def ridge(x, y, n, penalty=.15):
    f = x[:n]
    alpha = n*penalty*np.eye(f.shape[1])
    mu = y[:n].mean(0)
    return (mu+x@np.linalg.solve(f.T@f+alpha,f.T@(y[:n]-mu))).clip(0.,1.)


def minibatch(x, y, n, width, first, count, epochs=STEPS, depth=1):
    """Independent networks parallelized across priority and training seed."""
    import torch
    torch.set_num_threads(1)
    k = y.shape[1]
    d = x.shape[1]
    # Do not standardize using any future outcome.
    avg = y[:n].mean(0)
    sd = y[:n].std(0).clip(.005)
    goal = torch.tensor(((y[:n]-avg)/sd).T.astype("f4")).repeat(count,1)
    tx = torch.tensor(x.astype("f4"))
    variables = []
    dims = [d]+[width]*depth+[1]
    for i,(s,t) in enumerate(zip(dims,dims[1:])):
        arr = np.stack([np.random.default_rng([90638, width, depth, seed, i]).normal(
            scale=1/np.sqrt(s), size=(k,s,t)) for seed in range(first,first+count)])
        variables.append(torch.nn.Parameter(torch.tensor(arr.reshape(-1,s,t),dtype=torch.float32)))
        variables.append(torch.nn.Parameter(torch.zeros(k*count,1,t)))
    adam = torch.optim.Adam(variables, lr=.01, weight_decay=.0003)
    def call(inp):
        h = inp
        for j in range(len(dims)-1):
            h = h@variables[2*j]+variables[2*j+1]
            if j < depth:
                h = torch.relu(h)
        return h[...,0]
    forecasts=[]
    for step in range(1,max(epochs)+1):
        loss=(call(tx[:n])-goal).square().mean(-1).sum()
        adam.zero_grad()
        loss.backward()
        adam.step()
        if step in epochs:
            with torch.no_grad():
                v=call(tx).numpy().reshape(count,k,len(x)).transpose(0,2,1)
            forecasts.append((v*sd+avg).clip(0.,1.))
    return np.stack(forecasts)


def train(data, width, first, count, depth=1, n=None, extra=None):
    if n is None:
        n,_ = boundaries(len(data))
    x, y = features(data,n), targets(data)
    if extra is not None:
        # Transfer with local feature standardization, no label refit.
        x = np.concatenate([x, features(extra,boundaries(len(extra))[0])])
    pub = ridge(x[:, :len(PUBLIC)], y, n)
    all_ridge = ridge(x, y, n)
    mlp = minibatch(x,y,n,width,first,count,depth=depth)
    public = np.zeros((len(x),2))
    simple = np.column_stack([public,x[:,len(PUBLIC):],all_ridge])
    u = np.broadcast_to(simple, (*mlp.shape[:-1], simple.shape[-1]))
    signals = np.concatenate([u,mlp],axis=-1)
    assert signals.shape[-1]==J
    return signals,pub


def save_pred(tmp, data, width, first, count, label="dc", depth=1):
    pr, pub = train(data,width,first,count,depth=depth)
    path = tmp/f"fc_{label}_{width}_{depth}_{first}.npz"
    np.savez_compressed(path, fc=pr, pub=pub)


if __name__=="__main__":
    tmp = Path(sys.argv[1])
    width, first, count = map(int, sys.argv[2:5])
    save_pred(tmp, frame(daily(hourfile(tmp))), width, first, count)
