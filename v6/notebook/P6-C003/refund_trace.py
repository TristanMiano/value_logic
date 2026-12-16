"""Exploratory trace of a tail failure and a neighboring seed. No fitting on the test files."""
from refund_run import *
from torch.nn.functional import linear


@torch.no_grad()
def inspect(net, x, role):
    h = net.e(x)
    t = targets(x)
    f = net.f[0]
    print('D singular values', torch.linalg.svdvals(net.d.weight).numpy().round(3))
    for a in range(2,4):
        i = int(S[a]) ^ role
        j = a ^ i
        m = net.trade(h,a)
        first = net.d(m)
        last = net.d(net.trade(m,a))[:,i]
        price = first[:,j]
        need = t[:,i]
        # The same scalar readout of the trade has two potential input distributions.
        r0 = net.d(net.trade(h,a))[:,i]-net.d(h)[:,j]
        r1 = last-price
        assert torch.allclose(price-need, (last-need)-r1, atol=1e-5)
        def paid_loss(y):
            return float(12*(y.clip(-5,5)-need).square().mean())
        states = [h,m]
        def gates(k):
            return (f(torch.cat([k,EYE[a].expand(len(x),4)],1))>0)
        base, shifted = [gates(z).float().mean(0) for z in states]
        print('trade, old, new', a,i,j,'losses',round(paid_loss(price),3),round(paid_loss(last),3),
              'mean,sd',round(float(price.mean()),3),round(float(price.std()),3),
              'outside',round(float((price.abs()>4).float().mean()),3),
              'RMS ordinary/returned', *[round(float(v.square().mean().sqrt()),3) for v in [r0,r1]],
              'gate shifts >.8', int(((base-shifted).abs()>.8).sum()))


if __name__ == '__main__':
    y = load_records(sys.argv[1],0)
    for i in range(2):
        v = y[:,i,:,-1]
        print(DUTIES[i], 'medians', np.median(v.mean(1),0).round(4))
        out = np.where((v[:,:,[2,5]]>=.5).any((1,2)))[0]
        print('individual exceptions', [SEEDS[i] for i in out])
    for seed in [63415,63416]:
        for role in [0,1]:
            print(seed,role)
            x = cases(1024,torch.Generator().manual_seed(seed+145400))
            for s,net in returns(seed,role,'refund'):
                if s==1800:
                    inspect(net,x,role)
                    v = measure(errors(net,x),role)
                    assert np.allclose(v, y[SEEDS.index(seed),0,role,-1],atol=1e-6)
