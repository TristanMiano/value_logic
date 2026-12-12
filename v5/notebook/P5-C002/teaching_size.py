"""Exploratory follow-up after the main Phase IX intervention. P5-C002, Codex (GPT-6)."""
from teaching import Game, archive, block_inputs, hidden, parts, reader, np, argparse, Path


def factual(g):
    """Direct labels for winning, losing and future control."""
    q, _, _ = g.labels(np.column_stack([g.winner,-g.winner]))
    win, lose = q.transpose(2,0,1)
    play = np.zeros(len(g.codes))
    play[g.end] = g.winner
    for ids in g.level[::-1]:
        play[ids] = (play[g.child[ids]]*g.legal[ids]).sum(1)/g.legal[ids].sum(1)
    uniform = g.legal*play[g.child]*g.raw[:,9:10]
    assert np.all(win+lose >= -1e-12)
    assert np.all((win+1e-12 >= uniform) & (uniform+1e-12 >= -lose))
    width = (win+lose)/2
    middle = (win-lose)/2
    # Probability of at least two legal choices the next time one can play.
    # All observations are from the exact game, not a trained policy.
    cont = np.zeros_like(win)
    ii,jj = np.where(g.legal)
    child = g.child[ii,jj]
    can_act = (g.legal.sum(axis=1)>=2).astype(float)
    cont[ii,jj] = ((g.legal[child]*can_act[g.child[child]]).sum(1)
                   / np.maximum(1,g.legal[child].sum(1)))
    return dict(win=win,lose=lose,uniform=uniform,width=width,mid=middle,continue2=cont,
                both=np.column_stack((win,lose)))


def run(g, direct, root, block):
    ids,test,train,weights = block_inputs(root, g, block)
    more = np.random.default_rng([5012,block,6]).permutation(np.setdiff1d(ids,train))
    order = np.r_[train,more]
    tasks = g.labels(g.rewards(block))
    matrices = {**direct, "cells":g.raw, "constant":np.zeros((len(g.codes),1)),
                "geometry":g.direct}
    proj = np.random.default_rng([5012,block,3]).normal(size=(64,9))
    for i in [0,1]:
        layers = hidden(g,weights,i)
        h = layers[-1]
        keep,rest,_,_ = parts(h,ids,weights["w4"][i])
        fake,res,_,_ = parts(h,ids,proj)
        for name,x in zip(["first","fourth","kept","rest","rand_kept","rand_rest"],
                          [layers[0],h,keep,rest,fake,res]):
            matrices[f"{name}{i}"] = x
    # The first comparison is the mean across the two signs and two panels.
    # The next two are the structured and shuffled zero-sign tasks.
    out = {}
    for k,X in matrices.items():
        values = []
        for budget in [32,128,512,len(order)]:
            acts = reader(g,order[:budget],tasks[0],X)
            scores = g.score(tasks,test,acts)[0].reshape(2,2,3).mean(0)
            values.append([scores[:,[0,2]].mean(), *scores[:,1]])
        out[k] = np.array(values)
    for key in [k[:-1] for k in out if k.endswith("0")]:
        out[key] = (out.pop(key+"0")+out.pop(key+"1"))/2
    return out


def main():
    p = argparse.ArgumentParser()
    p.add_argument("root", type=Path)
    p.add_argument("--out",type=Path)
    args = p.parse_args()
    g = Game()
    direct = factual(g)
    blocks = [run(g,direct,args.root,b) for b in range(100,132)]
    data = {k: np.array([b[k] for b in blocks]) for k in blocks[0]}
    for key,values in data.items():
        print(f"{key:12s}", ' '.join(" ".join(f"{v:.5f}" for v in row)+" |"
                                      for row in values.mean(0).T))
    for a,b in [("rest","kept"),("rest","rand_rest"),("kept","rand_kept"),
                ("kept","constant"),("fourth","kept"),("both","kept")]:
        y = data[a]-data[b]
        print(a,b,"paired SEs",np.round(y.std(axis=0,ddof=1).T/np.sqrt(len(y)),5).tolist())
    if args.out:
        np.savez_compressed(args.out,**data)


if __name__=="__main__":
    main()
