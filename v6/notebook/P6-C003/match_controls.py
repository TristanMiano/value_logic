"""Follow-up on the same fits. Separate the metric, coordinates and native reader."""
import sys
from pathlib import Path
from match_run import *

EXTRA = ('bid','contrast','aware','aliased','value_ols','contrast_ols','DMD','true_rule')


@torch.no_grad()
def compare(net,x,book,cal):
    h = net.e(x)
    z = targets(x)
    dz = net.d(h)
    m = torch.stack([net.trade(h,a) for a in range(4)])
    y = net.d(m)
    paid = table(book)
    mask,k = access(3,book)
    ok = mask.all(1)
    c = net.e(cal)
    F, _ = regression(c,cal[:,:4]-cal[:,4:])
    # Same information, different calibration, then a completely arbitrary change of units.
    B = net.d.weight.T
    dcal = F @ H / 2
    alias = B @ (H/2)
    ab = torch.cartesian_prod(A,A)
    prices = {}
    def from_perm(mu):
        p = torch.stack(mu)
        idx = p[ab[:,1,None],p[ab[:,0]]]
        return y[:,idx,:].permute(2,1,0,3).reshape(len(x),-1)

    for name, directions in [('bid',B),('contrast',F),('aware',dcal),('aliased',alias@H/2)]:
        maps = []
        for a in range(4):
            u = directions if name=='contrast' else directions[:,paid[a]]
            maps.append(cost(m[a]@u,h@u)[0])
        prices[name]=from_perm(maps)
    for name, directions in [('value_ols',B),('contrast_ols',F)]:
        mu = h.mean(0)
        D = directions.double()
        c = h.double()-h.double().mean(0)
        P = (D @ torch.linalg.pinv(c @ D) @ c).float()
        def go(f):
            q = (f-mu)@P+mu
            return torch.stack([net.trade(q,i) for i in range(4)],-3)
        f = go(go(m))
        prices[name]=net.d(f).permute(3,0,1,2,4).reshape(len(x),-1)
    # Prediction using only quotes. Fit all one-step outputs on all bare outputs.
    mu = dz.mean(0)
    center = y.mean(1)
    W = (torch.linalg.pinv((dz-mu).double())[None] @ (y-center[:,None]).double()).float()
    def dmd(q):
        return torch.stack([(q-mu)@W[i]+center[i] for i in range(4)],-3)
    prices['DMD'] = dmd(dmd(y)).permute(3,0,1,2,4).reshape(len(x),-1)
    prices['true_rule'] = dz[:,k]
    def e(q):
        loss = 12*(q.clip(-5,5)-z[:,k]).square().mean(0)
        return [float(loss[ok].mean()), float(loss.mean())]
    assert torch.max((prices['bid']-prices['aliased']).abs())<.01 or torch.allclose(
        torch.tensor(e(prices['bid'])),torch.tensor(e(prices['aliased'])),atol=.001)
    # Accuracy of both readings in comparable units on ordinary and traded files.
    probes = []
    for R in [B,dcal]:
        u = (z-h@R).mean(0) if R is dcal else net.d.bias
        err = m@R+u-z[:,A[:,None]^A].transpose(0,1)
        probes.append([rms(h@R+u-z)/2,float(err.permute(0,2,1)[paid].square().mean().sqrt())])
    return np.array([e(v) for v in prices.values()]), np.array(probes)


def run_extra(folder):
    folder = Path(folder)
    frozen = records(folder,0)
    for i,seed in enumerate(SEEDS):
        out = folder/f'follow{seed}.npz'
        if out.exists():
            continue
        cal, tests = files(seed)
        rows = []
        for book in BOOK:
            net = next(train(seed,book,12,'shared.deep',steps=(1800,)))[1]
            rows.append([compare(net,x,book,cal) for x in tests])
        y, q = [np.asarray([[trial[j] for trial in a] for a in rows]) for j in range(2)]
        delta = np.abs(y[:,:,[0,1,4,7]]-frozen['regret'][i][:,:,[1,6,9,10]]).max()
        if delta > .01:
            print('Check numerical ties',seed,delta)
        tmp = out.with_suffix('.tmp.npz')
        np.savez_compressed(tmp,regret=y,probes=q)
        tmp.replace(out)
        print(seed,round(delta,6),flush=True)


def show(folder):
    rec = []
    for s in SEEDS:
        with np.load(Path(folder)/f'follow{s}.npz') as z:
            rec.append(dict(z.items()))
    y = np.stack([z['regret'] for z in rec])
    q = np.stack([z['probes'] for z in rec])
    print(EXTRA)
    for i,b in enumerate(BOOK):
        for j,batch in enumerate(['closed','iid']):
            z = y[:,i,j,:,0]
            print(b,batch,'per-route regret',z.mean(0).round(5),
                  'max alias discrepancy',np.max(abs(z[:,0]-z[:,3])))
            print('signed mask minus bid, contrast reset minus bid reset, DMD minus reset',
                  ci(z[:,2]-z[:,0],digits=5),ci(z[:,5]-z[:,4],digits=5),ci(z[:,6]-z[:,4],digits=5))
            print('RMS bare / covered after one', q[:,i,j].mean(0).round(6))


if __name__ == '__main__':
    if len(sys.argv)>2:
        run_extra(sys.argv[1])
    else:
        show(sys.argv[1])
