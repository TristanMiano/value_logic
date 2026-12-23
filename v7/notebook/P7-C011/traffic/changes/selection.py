"""Descriptive follow-up on the original agents and identical mutation draws."""
from contest import *


def quota(x, y, places):
    pooled = np.r_[x,y]
    cut = np.partition(pooled, -places)[-places]
    fill = (places - np.sum(pooled>cut))/np.sum(pooled==cut)
    return (np.sum(x>cut)+np.sum(x==cut)*fill)/places


def contest(x, y, parent):
    # center the scores for a comparison to the unchanged parent
    x, y = x - parent, y - parent
    kept = np.zeros(8)
    intact = quota(np.r_[x[:40],kept], np.r_[y[:40],kept], 16)
    return np.array([quota(x,y,16), quota(x,y,48), quota(x,y,80), intact,
                     np.mean(x>1.e-13), np.mean(y>1.e-13),
                     float((x[:40]>1.e-13).any() or (y[:40]>1.e-13).any())])


def paired(e1,e2,parent):
    return .5*(contest(e1[:48],e2[48:],parent) + contest(e1[48:],e2[:48],parent))


def inspect(block, key, g, sigma):
    rng = np.random.default_rng([key,926173])
    contracts = history(rng.random((1536,2,5)), MIRROR)
    x = input_features(contracts, MIRROR)
    h = x[...,1] - C*x[...,2]
    side = margin(x[...,2])*margin(h)
    money = margin(qscore(contracts,.4))
    t = reflected(x)
    d = margin(judge(t,g))
    e = sigma*rng.standard_normal((96,len(g)))
    aa = margin(score(t,g+e))>0
    bb = margin(score(x,rewrite(g)+e))>0
    rows0 = []
    for label, mark, mask in [('aligned',1,side>0),('opposed',-1,side<0)]:
        # Orient to the version with lower predicted direct mutation variance.
        low, high = (aa[:,mask],bb[:,mask]) if mark>0 else (bb[:,mask],aa[:,mask])
        direct = money[mask]
        left, right = low@direct, high@direct
        # Ensure exact ties if two candidates use the same choices.
        total = np.r_[low,high,(d[mask]>0)[None,:]].astype(float)
        values = (total*direct).sum(1)
        assert np.max(abs(values[:-1]-np.r_[left,right])) < 1.e-10
        top, middle, lenient, copies, better_l, better_h, anywin = paired(
            values[:96],values[96:192],values[-1])
        # A different performance standard, rewarding preservation of the
        # original decision wherever the original decision was not optimal.
        fidelity = np.sign(d[mask])*np.abs(direct)
        loyal = (total*fidelity).sum(1)
        top_match = paired(loyal[:96],loyal[96:192],loyal[-1])[0]
        rows0.append(dict(block=block, key=key, condition=label, sigma=sigma,
                     mean=(left-right).mean()/len(direct), top=top, middle=middle,
                     lenient=lenient, copies=copies, wins_lower=better_l,
                     wins_higher=better_h, any_gain=anywin, match=top_match))
    return rows0


def run(stock, dest):
    dest.mkdir(exist_ok=True,parents=True)
    records = []
    for block, keys in enumerate(KEYS):
        genes = np.load(stock/('family_%d.npy' % keys[0])).astype(float)
        for i,k in enumerate(keys):
            for sigma in [.15,.015]:
                records.extend(inspect(block, k, genes[i], sigma))
    data = pd.DataFrame(records)
    cols = ['sigma','condition']
    by = data.drop(columns='key').groupby(['block']+cols,as_index=False).mean()
    means = by.drop(columns='block').groupby(cols).mean()
    print(means.round(7).to_string())
    summary = by.drop(columns='condition').groupby(['block','sigma'],as_index=False).mean()
    print('paired means and standard errors')
    print(summary.drop(columns='block').groupby('sigma').agg(['mean','sem']).T.round(7).to_string())
    # The top-sixth analysis in the first experiment used a matrix product
    # that could introduce tiny rounding differences for ties.
    old = pd.read_csv(HERE/'means.csv').set_index('condition')
    for name,side in [('aligned',1),('opposed',-1)]:
        check = means.loc[(.15,name)]
        assert abs(check['mean']-old.loc[name].net*side)<1.e-10
        print(name, 'share difference from primary', check.top-.5-side*(old.loc[name].share-.5))
    by.to_csv(dest/'competition.csv',index=False,float_format='%.11g',lineterminator='\n')
    means.to_csv(dest/'standards.csv',float_format='%.11g',lineterminator='\n')


if __name__=='__main__':
    run(Path(sys.argv[1]), Path(sys.argv[2]))
