"""Reproduce a frozen distributional critic and its physical payout stream."""

import argparse
import hashlib
import io
import json
from math import comb
from pathlib import Path
import urllib.request

import atlas
import gymnasium as gym
import numpy as np
import torch


REV = "a6507cb508c57b2a2fd0a841d4d99a7f8441fa56"
URL = f"https://huggingface.co/cleanrl/CartPole-v1-c51-seed1/resolve/{REV}/c51.cleanrl_model"
BLOB = "1b4bfdeee9dfe03bbb556b6eeb56f516586f7e07"
GAMMA = .99
GRID = np.arange(-100,101,2)
C = 1/100
N = 50
J = (1,2,5,10,25,50)


def load(cache):
    cache.mkdir(exist_ok=True,parents=True)
    path = cache/"c51.cleanrl_model"
    if not path.exists():
        with urllib.request.urlopen(URL,timeout=35) as f:
            data = f.read()
        path.write_bytes(data)
    data = path.read_bytes()
    assert hashlib.sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest() == BLOB
    saved = torch.load(io.BytesIO(data),weights_only=True,map_location="cpu")
    cfg = saved["args"]
    assert cfg["gamma"] == GAMMA and cfg["v_max"]==100 and cfg["n_atoms"]==101
    weights = saved["model_weights"]
    assert np.array_equal(weights["atoms"].numpy(),GRID)
    layers = [(weights[f"network.{i}.weight"].numpy().T.copy(),weights[f"network.{i}.bias"].numpy().copy())
              for i in (0,2,4)]
    return layers,hashlib.sha256(data).hexdigest()


def pmf(layers,x,features=False):
    h = x.astype(np.float32)
    for w,b in layers[:-1]:
        h = np.maximum(0,h@w+b)
    w,b = layers[-1]
    logits = (h@w+b).reshape(len(x),2,len(GRID))
    vals = np.exp(logits-logits.max(2,keepdims=True))
    mass = vals/vals.sum(2,keepdims=True)
    return (mass,h) if features else mass


def source_forward(layers,x):
    h = torch.as_tensor(x,dtype=torch.float32)
    for w,b in layers[:-1]:
        h = torch.relu(torch.nn.functional.linear(h,torch.as_tensor(w.T),torch.as_tensor(b)))
    w,b = layers[-1]
    logit = torch.nn.functional.linear(h,torch.as_tensor(w.T),torch.as_tensor(b))
    mass = torch.softmax(logit.reshape(len(x),2,len(GRID)),2)
    action = (mass*torch.as_tensor(GRID,dtype=torch.float32)).sum(2).argmax(1)
    return mass.numpy(),h.numpy(),action.numpy()


def forward_test(layers,x):
    mass = pmf(layers,x)
    want,_,action = source_forward(layers,x)
    err = float(abs(want-mass).max())
    assert err < 8e-6
    return dict(maximum_pmf_error=err,numpy_action_matches=float(np.mean(action==(mass@GRID.astype(np.float32)).argmax(1))))


def step(x,a):
    pos,vel,theta,omega = x.T
    co,si = np.cos(theta),np.sin(theta)
    force = np.where(a,10.,-10.)
    tmp = (force+.05*omega**2*si)/1.1
    angular = (9.8*si-co*tmp)/(.5*(4/3-.1*co**2/1.1))
    horizontal = tmp-.05*angular*co/1.1
    result = x + .02*np.column_stack((vel,horizontal,omega,angular))
    failed = (abs(result[:,0])>2.4)|(abs(result[:,2])>12*np.pi/180)
    return result,failed


def gym_test(x,seed):
    rng = np.random.default_rng(seed)
    env = gym.make("CartPole-v1").unwrapped
    errors = []
    for state in x[:100]:
        env.reset(seed=seed)
        env.state = state.copy()
        a = rng.integers(2)
        real,r,done,_,_ = env.step(int(a))
        got,failed = step(state[None],np.array([a]))
        errors.append(abs(real-got[0]).max())
        assert bool(failed[0]) == done and r == 1.
    env.close()
    assert max(errors) < 2e-7
    return float(max(errors))


def rollout(layers,states,cap,epsilon=0.,seed=2026):
    rng = np.random.default_rng(seed)
    x = states.copy()
    active = np.arange(len(x))
    length = np.full(len(x),cap)
    capped = np.ones(len(x),dtype=bool)
    for t in range(1,cap+1):
        _,_,a = source_forward(layers,x)
        if epsilon:
            random = rng.random(len(a))<epsilon
            a[random] = rng.integers(0,2,size=random.sum())
        x,done = step(x,a)
        length[active[done]] = t
        capped[active[done]] = False
        x,active = x[~done],active[~done]
        if not len(active):
            break
    return length,capped


def projected(cap):
    """Column k is the distribution of collected coupons after t payments."""
    p = np.zeros((cap+1,N+1))
    p[0,0] = 1
    rise = C*(N-np.arange(N+1))
    for t in range(1,cap+1):
        p[t] = p[t-1]*(1-rise)
        p[t,1:] += p[t-1,:-1]*rise[:-1]
    return p


def patience(j):
    # A nonnegative physical horizon puts zero ideal mass at negative returns.
    k = np.maximum(GRID//2,0)
    return np.array([(1-comb(N-int(a),j)/comb(N,j))/(j*C) for a in k])


def discounted(t,beta):
    return -np.expm1(np.asarray(t)*np.log(beta))/(1-beta)


def main():
    pa = argparse.ArgumentParser(description=__doc__)
    pa.add_argument("--cache",type=Path,required=True)
    pa.add_argument("--output",type=Path,default=Path("cart_critic.json"))
    args = pa.parse_args()
    torch.set_num_threads(1)
    layers,digest = load(args.cache)
    rng = np.random.default_rng(190789)
    standard = rng.uniform(-.05,.05,(128,4))
    broad = rng.uniform(-1,1,(3072,4))*[2.3,1.8,.20,2.]
    check = dict(torch_pmf_error=forward_test(layers,broad[:256]),gym_error=gym_test(broad,472))
    standard_t,standard_c = rollout(layers,standard,500,epsilon=.05)
    t,capped = rollout(layers,broad,1000)
    all_mass,hidden,actions = source_forward(layers,broad)
    mass = all_mass[np.arange(len(actions)),actions].astype(float)
    mass /= mass.sum(1,keepdims=True)
    np.savez_compressed(args.cache/"cart_paths.npz",state=broad,length=t,capped=capped,mass=mass,hidden=hidden)
    dist = projected(1000)
    ideal = dist@np.arange(0,101,2)
    true = discounted(np.arange(len(ideal)),GAMMA)
    assert np.max(abs(ideal-true))<2e-10
    origin = np.arange(len(ideal))
    head = {}
    for j in J:
        beta = 1-j*C
        exact = discounted(origin,beta)
        head[str(j)] = float(abs(dist@patience(j)[50:]-exact).max())
    assert max(head.values())<2e-10
    variance = dist@(np.arange(0,101,2)**2)-ideal**2
    varformula = 4*(N*(1-GAMMA**origin)*GAMMA**origin+
                    N*(N-1)*((1-2*C)**origin-GAMMA**(2*origin)))
    assert abs(varformula-variance).max()<1e-10
    lengths = (5,20,50,100,200,500)
    stats = {}
    for name,idx in [("all",slice(None)),("test",slice(1536,None))]:
        mu = mass[idx]@GRID
        g = discounted(t[idx],GAMMA)
        sd = np.maximum(0.,mass[idx]@GRID**2-mu**2)**.5
        stats[name] = dict(count=len(g),mean_length=float(t[idx].mean()),cap_rate=float(capped[idx].mean()),
                           mean_return=float(g.mean()),native_mean_rmse=float(np.mean((mu-g)**2)**.5),
                           native_sd_mean=float(sd.mean()),ideal_projected_sd_mean=float(np.sqrt(np.maximum(0.,variance[t[idx]])).mean()),
                           negative_mass=float(mass[idx,:50].sum(1).mean()))
    data = dict(revision=REV,weight_sha256=digest,gym_version=gym.__version__,checks=check,
                standard_mean=float(np.mean(standard_t)),standard_sd=float(np.std(standard_t)),standard_cap_rate=float(standard_c.mean()),
                other_discount_identity_errors=head,measured=stats,
                deterministic_paths=[dict(steps=k,return_value=float(ideal[k]),projected_sd=float(np.sqrt(variance[k])),
                                          shortfall_at_own_mean=float(dist[k]@np.maximum(0.,ideal[k]-np.arange(0,101,2))))
                                     for k in lengths])
    args.output.write_text(json.dumps(data,indent=2)+"\n",encoding="utf-8",newline="\n")


if __name__=="__main__":
    main()
