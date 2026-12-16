"""Exercise both bounds and computational order on synthetic states before training."""
from match import *


@torch.no_grad()
def test():
    torch.manual_seed(801)
    cal, (x,x1) = files(105)
    t = targets(x)
    net = Trader(12,'shared.deep')
    for book in ['red','full']:
        needed, dst = access(3,book)
        score, facts, _, _ = trial(net,x,book,cal)
        assert abs(float(score[0,1]-errors(net,x)[3].mean())) < 1e-5
        assert np.max(facts[:,3]) < 1e-9
        assert abs(score[0,0]-float(errors(net,x)[3][needed.all(1)].mean())) < 1e-5
        h = net.e(x)
        p, out, _ = rms_attained(net,x,book,{})
        for key in p:
            loss = []
            for a,b,c,j in product(range(4),repeat=4):
                y = net.d(net.trade(h[p[key][b][p[key][a]]],c))[:,j]
                loss.append(((y.clip(-5,5)-t[:,a^b^c^j])**2).mean()*SCALE)
            assert abs(float(np.mean(loss))-score[METHODS.index(key),1]) < 1e-5
        trial(net,x1,book,cal)  # irregular coverage
    # An intentionally ungrounded extension with exact short answers.
    nn = Trader(12)
    nn.e.weight.zero_()
    nn.e.weight[:4] = torch.cat([H/2,-H/2],1)
    nn.d.weight.zero_()
    nn.d.weight[:,:4] = EYE
    for a in range(4):
        nn.f[a].zero_()
        nn.f[a,:4,:4]=EYE[A^a]
        nn.f[a,:4,4:8]=EYE
        nn.f[a,4:8,:4]=-EYE
    y, info, proof, _ = trial(nn,x,'full',cal)
    assert y[0,0] > 1 and proof < 1e-10
    assert max(y[METHODS.index(k),0] for k in ('bid','nearest','physical','ols')) < 1e-7
    print("Explicit orders, moment and assignment checks OK.")


if __name__ == '__main__':
    test()
