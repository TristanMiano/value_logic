"""Exercise timing and factual recovery on historical daily power-price triples."""

import argparse
import json
from pathlib import Path

import atlas
import numpy as np
from power_source import observed
from scipy.spatial.distance import cdist
from sklearn.cluster import KMeans
import torch
from torch import nn


MENUS = 64
STEPS = 2600
SUPPORT = 48


def contexts(days, tick):
    ids = np.array([i for i in range(1,len(days)) if (days[i]-days[i-1]).days==1])
    phase = np.array([2*np.pi*days[i].timetuple().tm_yday/365.25 for i in ids])
    ctx = np.column_stack((tick[ids-1]/6-1, np.sin(phase), np.cos(phase),
                           [float(days[i].weekday()>=5) for i in ids]))
    train = np.array([days[i].year<2024 for i in ids])
    return ctx[train], tick[ids[train]], ctx[~train], tick[ids[~train]]


def strikes(ctx, rng):
    local = np.rint(6*(ctx[:, :3]+1)).astype(int) + rng.integers(-4,5,(len(ctx),3))
    uniform = rng.integers(0,12,local.shape)
    return np.clip(np.where(rng.random((len(ctx),1))<.5,local,uniform),0,11)


def settled(prices, k, rule):
    excess = (prices-k).clip(min=0)
    return excess.max(-1).values if rule=="exclusive" else excess.sum(-1)


class Judge(nn.Module):
    def __init__(self, rule, atoms=None):
        super().__init__()
        self.rule = rule
        self.scenarios = atoms is not None
        if self.scenarios:
            self.register_buffer("atoms", atlas.tensor(atoms))
            self.weights = nn.Sequential(nn.Linear(6,32), nn.ReLU(), nn.Linear(32,len(atoms)))
        else:
            self.features = nn.Sequential(nn.Linear(9,64), nn.ReLU(),nn.Linear(64,32),nn.ReLU())
            self.readout = nn.Linear(32,1)

    def contributions(self, ctx, k):
        if self.scenarios:
            p = self.weights(ctx).softmax(1)
            payoff = settled(self.atoms[None],k[:,None],self.rule)
            return p*payoff
        z = self.features(torch.cat((ctx,k/6-1),dim=1))
        return 12*z*self.readout.weight

    def forward(self, ctx, k):
        offset = 0. if self.scenarios else 12*self.readout.bias
        return self.contributions(ctx,k).sum(-1)+offset


def fit(ctx, prices, rule, seed, atoms):
    torch.manual_seed(seed)
    model = Judge(rule,atoms)
    opt = torch.optim.Adam(model.parameters(),lr=.002)
    rng = np.random.default_rng(seed+7391)
    for step in range(STEPS):
        idx = rng.integers(len(ctx),size=192)
        k = atlas.tensor(strikes(ctx[idx],rng))
        received = settled(atlas.tensor(prices[idx]), k, rule)
        predicted = model(atlas.tensor(ctx[idx]), k)
        opt.zero_grad(set_to_none=True)
        ((predicted-received)/12).square().mean().backward()
        opt.step()
    return model


def read(model,c,k):
    values = []
    contributions = []
    with torch.no_grad():
        for offset in range(0,len(c),512):
            x = atlas.tensor(c[offset:offset+512])
            strike = atlas.tensor(k[offset:offset+512])
            values.append(model(x,strike).numpy())
            contributions.append((model.contributions(x,strike)-model.contributions(x,strike+1)).numpy())
    return np.concatenate(values),np.concatenate(contributions)


def score(yes, q):
    probability = np.clip(q,0,1)
    brier = ((yes-probability)**2).reshape(-1,MENUS).mean(1)
    gain = np.mean(probability*yes-probability**2/2)
    return brier,dict(brier=float(brier.mean()),net_ticket_gain=float(gain),
                      outside_probability=float(np.mean((q < -1e-6)|(q > 1+1e-6))))


def paired_blocks(series, ref, rng):
    diff = series-ref
    n = len(diff)
    indices = (rng.integers(n,size=(3000,(n+13)//14,1))+np.arange(14))%n
    draws = diff[indices.reshape(3000,-1)[:,:n]].mean(1)
    return dict(difference=float(diff.mean()),interval_95=np.quantile(draws,[.025,.975]).tolist())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache",type=Path,required=True)
    parser.add_argument("--output",type=Path,default=Path("power_options.json"))
    args = parser.parse_args()
    days,tick,metadata = observed(args.cache)
    torch.set_num_threads(1)
    train,prices,test,real = contexts(days,tick)
    unique = np.unique(prices,axis=0)
    centers = KMeans(n_clusters=SUPPORT,n_init=5,random_state=5301).fit(prices).cluster_centers_
    atoms = np.unique(unique[cdist(centers,unique).argmin(1)],axis=0)
    rng = np.random.default_rng(9310)
    c = np.repeat(test,MENUS,axis=0)
    k = strikes(c,rng)
    realized = np.repeat(real,MENUS,axis=0)
    yes = np.any(realized>k,axis=1).astype(float)
    perday, summary = {}, {}
    def save(name,forecast):
        perday[name],summary[name] = score(yes,forecast)
    # All candidate analogs are from before the held-out year.
    idx = np.argsort(cdist(test,train),axis=1)[:,:32]
    full = np.repeat(prices[idx],MENUS,axis=0)
    flags = full>k[:,None]
    marginals = flags.mean(axis=1)
    empirical = flags.any(axis=2).mean(axis=1)
    independent = 1-(1-marginals).prod(axis=1)
    lower = marginals.max(axis=1)
    upper = np.minimum(1,marginals.sum(axis=1))
    save("joint_analog",empirical)
    save("independent_analog",independent)
    save("marginal_minimax",(lower+upper)/2)
    archive = np.maximum(full-k[:,None],0).max(axis=2).mean(axis=1)
    cap = (12-k).max(axis=1)
    save("single_price_interval_midpoint",(archive/cap+np.minimum(1,archive))/2)
    metadata.update(training_days=len(train),test_days=len(test),scenarios=len(atoms),
                    test_menus=len(c),mean_marginal_ambiguity=float((upper-lower).mean()),
                    empirical_independent_gap=float(abs(empirical-independent).mean()))
    networks = []
    for seed in atlas.SEEDS:
        for kind, choices in (("ordinary",None),("scenarios",atoms)):
            for rule in ("exclusive","additive"):
                model = fit(train,prices,rule,seed,choices)
                value, roles = read(model,c,k)
                yes_count = (realized>k).sum(1)
                totals = np.maximum(realized-k,0)
                target_value = totals.max(1) if rule=="exclusive" else totals.sum(1)
                forecast = roles.sum(axis=1)
                result = dict(training=rule,architecture=kind,seed=seed,
                              settled_cash_rmse_ticks=float(np.mean((value-target_value)**2)**.5),
                              negative_difference_mass=float(np.maximum(-roles,0).sum(1).mean()),
                              difference_rmse_for_own_event=float(np.mean((forecast-(yes if rule=="exclusive" else yes_count))**2)**.5))
                name=f"{kind}_{rule}_{seed}"
                if rule=="exclusive":
                    save(name,forecast)
                else:
                    # Lawful single-hour repricing recovers three marginal thresholds.
                    p = []
                    with torch.no_grad():
                        for j in range(3):
                            bump = k.copy()
                            bump[:,j]+=1
                            up,_ = read(model,c,bump)
                            p.append(np.clip(value-up,0,1))
                    p = np.array(p).T
                    save(name,1-np.prod(1-p,axis=1))
                networks.append(result)
    means = {}
    for kind in ("ordinary","scenarios"):
        for rule in ("exclusive","additive"):
            group=[f"{kind}_{rule}_{seed}" for seed in atlas.SEEDS]
            key=f"{kind}_{rule}_mean"
            perday[key] = np.mean([perday[g] for g in group],axis=0)
            means[key]=dict(brier=float(perday[key].mean()),
                            net_ticket_gain=float(np.mean([summary[g]["net_ticket_gain"] for g in group])))
    interval={k:paired_blocks(s,perday["joint_analog"],rng) for k,s in perday.items()}
    interval["joint_minus_independence"]=paired_blocks(perday["joint_analog"],perday["independent_analog"],rng)
    args.output.write_text(json.dumps(dict(source=metadata,means=means,methods=summary,
                                           networks=networks,paired_vs_joint_analog=interval),indent=2)+"\n",
                           encoding="utf-8",newline="\n")


if __name__=="__main__":
    main()
