"""What does a reward teach on positions where the same outcome is possible?"""
from pathlib import Path
import numpy as np
import sys
import time
from learn import tensor, Class, fit, ridge, diff, earn, torch
from endgame import Board, TEACHERS, RECIPIENTS, KINDS
from fortress import Compressed, FIELDS
from stability import moments, cka, compare, cosine

LENSES = ('output','h1','h2','h3')
AGE = (0,128,1024)
BUDGET = (64,1024)
LENGTH = 96
TASKS = ('fit','correct','utility')
REPEAT = ('board','move','reader','heavy','price','output','cosine','reverse','translated')
ACTIONS = ('native','pupil64','pupil1024')


def train(board, ix, init, batch, swap):
    # Exact absolute outcome loss, no paired-label information.
    x = tensor(board.view[ix].reshape(len(ix)//2,2,-1))
    z = board.train[ix].copy()
    z[:,-1] = z[np.random.default_rng(swap).permutation(len(z)),-1]
    mu = z.mean(0,dtype=float)
    sd = z.std(0,dtype=float)
    assert np.all(sd>1.e-6)
    y = tensor(((z-mu)/sd).T.reshape(len(TEACHERS),-1,2,1)).contiguous()
    model = Class(x.size(-1), [LENGTH]*3,len(TEACHERS),1,init)
    for step in fit(model,x,y,AGE,batch,weight=.8):
        yield model


def decode(code, pupils, y, length):
    # Normalize labels on this pupil's data, center the features.
    x, z = code[:,pupils[:length]], y[pupils[:length]]
    centered = x.mean(1,True)
    scale = z.std(0,unbiased=False).clamp(min=1.e-6)
    label = (z-z.mean(0))/scale
    return ridge(x-centered,label,code-centered)


def stats(y, pred, test, move):
    # Normalize gains by the attainable gain from perfect information, per job.
    a,b = y[test],pred[:,test]
    aa,bb = a-a.mean(0),b-b.mean(1,True)
    r = cosine(aa.T[None],bb.transpose(1,2))
    value,choice = diff(y[move]),diff(pred[:,move])
    choose = compare(value,choice).mean(1)
    ceiling = .5*value.abs().mean(0)
    assert (ceiling>0).all()
    q = earn(choice,value).mean(1)/ceiling
    return torch.stack((r,choose,q),2)


def agreement(code, prediction, output, lookup, test, move, y):
    ca,cb = code
    u,v = ca[:,test[:4096]],cb[:,test[:4096]]
    m1,m2 = diff(ca[:,move]),diff(cb[:,move])
    x1,x2 = [diff(p[:,move]) for p in prediction]
    a,b = [diff(z[:,move]) for z in output]
    price = diff(y[move])
    rate = compare(x1,x2)
    w = price.abs()/price.abs().sum(0)
    gap = (earn(x1,price)-earn(x2,price)).sum(1).abs()
    # Reconstruct each code from the other with and without fitting a translation.
    translated = []
    for src,dst in ((ca,cb),(cb,ca)):
        m = src[:,lookup]
        n = dst[:,lookup]
        mi,ni = m.mean(1,True),n.mean(1,True)
        # Teacher-specific responses require batched right sides here.
        h = (n-ni).double()
        k = (m-mi).double()
        g = h.transpose(1,2)@h
        scale = h.square().sum((1,2))/h.size(-1)
        eye = torch.eye(h.size(-1),device=h.device,dtype=h.dtype)
        slope = torch.linalg.solve(g+.15*scale.clamp(min=1.e-10)[:,None,None]*eye,h.transpose(1,2)@k)
        query = diff(dst[:,move])
        target = diff(src[:,move])
        out = query@slope.float()
        def r2(x):
            return 1-(x-target).square().sum((1,2))/target.square().sum((1,2)).clamp(min=1.e-8)
        translated.append(torch.stack([r2(query),r2(out)],1))
    h = torch.stack(translated).mean(0)
    return torch.stack((cka(moments(u),moments(v)),cka(moments(m1),moments(m2)),
                        rate.mean((1,2)),(w*rate).sum(1).mean(-1),
                        (gap/(.5*price.abs().sum(0))).mean(-1),compare(a,b).mean((1,2)),
                        cosine(a.squeeze(-1),b.squeeze(-1)),h[:,0],h[:,1]),1)


def assess(board, other, k, work):
    # Index all predictions by black-to-move orbit. Both endings have the same orbit set.
    work = Path(work)/'palace'/board.name
    work.mkdir(exist_ok=True,parents=True)
    v = Compressed(board)
    a,b,pupil,translate,check,pair = board.split(k)
    p,t,test,move = [v.index[i] for i in (pupil,translate,check,pair)]
    x = tensor(board.view[board.canon])
    y = tensor(board.jobs[board.canon])
    z = tensor(other.jobs[other.canon])
    assert np.array_equal(board.canon,other.canon)
    native = tensor(board.train[board.canon])
    base,raw = [],[]
    for count in BUDGET:
        pred = decode(x[None],p,y,count)
        base.append(stats(y,pred,test,move).cpu().numpy()[0])
        raw.append(pred[0,:,1].cpu().numpy())
    direct = v.play(np.stack(raw),pair)
    rng = np.random.default_rng([41573,k,int(board.name=='queen')])
    tutors = [train(board,idx,*rng.integers(2**32,size=3).tolist()) for idx in (a,b)]
    prices, change, stable, play, quality = [],[],[],[],[]
    nextmove = other.split(k)[-1]
    original = []
    for step in AGE:
        nets = [next(source) for source in tutors]
        both = [h.features(x,(0,1,2)) for h in nets]
        out = [m[0] for m in both]
        decision, switching, memory = [],[],[]
        readout = []
        for l in range(4):
            ca,cb = [m[l] for m in both]
            first = []
            second = []
            for count in BUDGET:
                pred = [decode(r,p,y,count) for r in (ca,cb)]
                first.append(torch.stack([stats(y,r,test,move) for r in pred]))
                # Cross-piece transfer. Same positions, other outcomes, no new teacher.
                alt = [decode(r,p,z,count) for r in (ca,cb)]
                second.append(torch.stack([stats(z,r,test,v.index[nextmove]) for r in alt]))
                if l==3:
                    readout.append(torch.stack([r[:,:,1] for r in pred]))
            if l:
                memory.append(agreement([ca,cb],pred,out,t,test,move,y))
            decision.append(torch.stack(first))
            switching.append(torch.stack(second))
        prices.append(torch.stack(decision).cpu().numpy())
        change.append(torch.stack(switching).cpu().numpy())
        stable.append(torch.stack(memory).cpu().numpy())
        # Scalar output in the teacher's original direction, plus pupils of the final layer.
        bank = torch.stack([torch.stack(out).squeeze(-1),*readout])
        values = bank.cpu().numpy()
        play.append(v.play(values.reshape(-1,len(board.canon)),pair).reshape(
            len(ACTIONS),2,len(TEACHERS),-1))
        # Teacher ability on held-out boards. Permuted teacher graded against true winning.
        truth = native[test].T
        fitted = bank[0,:,:,test]
        quality.append(cosine(truth-truth.mean(-1,True),fitted-fitted.mean(-1,True)).cpu().numpy())
        # Store policy scores for targeted tests on the same world.
        original.append(values)
    assert all(next(g,None) is None for g in tutors)
    np.savez(work/f'{k}.npz',prices=prices, change=change, stable=stable, play=play,
             quality=quality, base=base, direct=direct, original=original)


if __name__=='__main__':
    work, *jobs = sys.argv[1:]
    games = [Board(work,n) for n in KINDS]
    for i in map(int,jobs):
        mark = time.time()
        for j,board in enumerate(games):
            assess(board,games[1-j],i,work)
        print(i,round(time.time()-mark,1),flush=True)
