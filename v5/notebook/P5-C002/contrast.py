"""Which contrast is compelled by accurate scoring in the archived game? P5-C002."""
from itertools import combinations
from teaching import np, argparse, Path, Game, hidden, block_inputs
from teaching_size import factual


def center(values):
    return values-values.mean(0,keepdims=True)


def unit(x):
    return x/np.maximum(np.linalg.norm(x,axis=0,keepdims=True),1e-12)


def fraction(x,v):
    return (unit(x).T @ unit(v))**2


def certificate(ideal, stored, v):
    eps = np.clip(((ideal-stored)**2).sum(0)/(ideal**2).sum(0),0.,1.)
    r = fraction(ideal,v).clip(0,1)
    g = np.maximum(0.,np.sqrt(r*(1-eps[:,None]))-np.sqrt((1-r)*eps[:,None]))**2
    h = fraction(stored,v)
    assert np.all(g<=h+1e-9)
    return g,h,r,eps


def contrasts(g, test, table):
    out = []
    for i,j in combinations(range(9),2):
        ids = test[g.legal[test,i]&g.legal[test,j]]
        assert len(ids)>1
        out.append(center(table[ids,i]-table[ids,j]))
    z = np.concatenate(out)
    return z,z.shape[0]


def run(root,g,k,stuff):
    _,test,_,net = block_inputs(root,g,k)
    raw = []
    for i in [0,1,14]:
        raw.append(hidden(g,net,i)[-1]@net["w4"][i]+net["b4"][i])
    win,lose,rnd = raw
    teaching = np.stack((win,lose,(win-lose)/2,(win+lose)/2),axis=2)
    truth = np.stack([stuff[a] for a in ("win","lose","mid","width")],axis=2)
    bonus = g.rewards(k)
    prizes = np.column_stack((bonus,-bonus[:,1::3]))
    aims,_,_ = g.labels(prizes)
    options = (aims[:,:,1:12:3]+aims[:,:,12:])/2
    names = ["random_head","uniform","continue","struct_control","shuf_control"]
    more = np.dstack([rnd, stuff["uniform"], stuff["continue2"],
                      options[:,:,::2].mean(2),options[:,:,1::2].mean(2)])
    z,n = contrasts(g,test,np.concatenate([truth,teaching,more,aims[:,:,:12]],axis=2))
    old,pred = z[:,:4],z[:,4:8]
    val = np.column_stack((old,z[:,8:]))
    g0,h,r,eps = certificate(old,pred,val)
    # Prizes are in the source role's units. Group labels have two panels of draws.
    stats = dict(guarantee=g0,actual=h,ideal=r,eps=eps,variance=(val*val).mean(0),n=n)
    stats["controls"] = fraction(z[:,8:11],val)
    return names,stats


def main():
    p=argparse.ArgumentParser()
    p.add_argument("root",type=Path)
    args=p.parse_args()
    g = Game()
    stuff = factual(g)
    output = []
    for b in range(100,132):
        names,ans = run(args.root,g,b,stuff)
        output.append(ans)
    means = {key:np.mean([o[key] for o in output],axis=0) for key in output[0]}
    print("mean cases, normalized source MSE",means["n"],means["eps"])
    labels = ["win","lose","mid","width", *names,
              "lose+pattern","pattern","win+pattern","lose+shuffle","shuffle","win+shuffle"]
    print("columns win, lose, center, control. Rival columns are arbitrary, uniform, chance")
    for j,name in enumerate(labels):
        cols = [j] if j<9 else [j,j+6]
        def fmt(k):
            return " ".join("%.4f"%v for v in means[k][:,cols].mean(1))
        print(name, "var %.5f"%means["variance"][cols].mean(),
              fmt("guarantee"),"|",fmt("actual"),"|",fmt("ideal"),"|",fmt("controls"))


if __name__=="__main__":
    main()
