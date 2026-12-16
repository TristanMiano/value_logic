"""An extra receipt carrying the same correct answer. P6-C003."""
from routes import *

INVERSE = torch.tensor([0, 3, 1, 2])  # inverse of S
CHECKS = (0, 120, 360, 1080, 1800)


def returns(seed, role, duty, kind='shared.deep', width=4,
            steps=CHECKS, batch=128, make=Trader):
    torch.manual_seed(seed)
    net = make(width, kind)
    opt = torch.optim.Adam(net.parameters(), lr=.006 if 'shared' in kind else .012)
    x, i, k, u = draws(steps[-1], batch, seed)
    a, j = schedule(k, u, 'red')
    # To issue a refund to buyer i who does business after trade b, S(b) XOR role = i.
    b = INVERSE[i ^ role]
    t = targets(x)
    y, z = collect(t, i), collect(t, k)
    for s in range(steps[-1]+1):
        if s in steps:
            net.eval()
            yield s, net
            net.train()
        if s == steps[-1]:
            break
        h = net.e(x[s])
        bare = collect(net.d(h), i[s])
        old = collect(net.d(net.trade(h,a[s])), j[s])
        m = net.trade(h,b[s])
        if duty == 'refund':
            extra = collect(net.d(net.trade(m,b[s])), i[s])
        elif duty == 'direct':
            extra = collect(net.d(m), i[s]^b[s])
        else:
            raise ValueError(duty)
        loss = (bare-y[s]).square().mean() + (old-z[s]).square().mean() + (extra-y[s]).square().mean()
        opt.zero_grad(set_to_none=True)
        loss.backward()
        opt.step()


def needed(role):
    """The two additional one-step jobs. All others are common or withheld by both."""
    i = A
    b = INVERSE[i ^ role]
    m = torch.zeros((4,4),dtype=torch.bool)
    m[b,i^b] = True
    return m & ~table("red")


def demo_masks(role):
    i = A
    b = INVERSE[i ^ role]
    w = paths(2)
    return ((w[:,None,:] == torch.stack([b,b,i],1)).all(-1)).any(1)


def needs_at_front(role, n=3):
    w = paths(n)
    who, _ = suffix(w)
    later = access(n,'red')[0][:,1:].all(1)
    return later & needed(role)[w[:,0],who[:,0]]


def test_answers():
    assert all(int(needed(i).sum())==2 for i in (0,1))
    assert not (needed(0)&needed(1)).any()
    for role in [0,1]:
        pairs = paths(2)[demo_masks(role)]
        assert len(pairs) == 4
        for a,b,i in pairs.tolist():
            assert a==b and table('red')[b,i]
            assert table('red')[b,b^i] or needed(role)[b,b^i]
            assert i == (a^b^i)
        for n in range(2,5):
            m = needs_at_front(role,n)
            assert m.sum() == 2**n
            for row in paths(n)[m].tolist():
                # Forwards tracing in the physical order
                src = int(np.bitwise_xor.reduce(row))
                for idx, a in enumerate(row[:-1]):
                    src ^= a
                    assert (needed(role) if idx==0 else table('red'))[a,src]
                assert src == row[-1]


if __name__ == "__main__":
    test_answers()
    print('Matched identical payoffs and refund conditions')
