"""Post-screen sensitivity: beneficiaries, controls, and freedom to disagree."""
from report import *


def selector(data):
    picks,v,w,n=grade(data)
    u=np.concatenate([data["ctl"][:,:,:,1],data["diag"][:,:,:,DIAG.index("pair")]],2)
    early_cash=data["cash"][:SPLIT,:,:,:-1].mean((0,3))
    early_B=u[:SPLIT].mean(0)
    y=w.mean(0)
    any_A=early_cash.argmax(1)
    any_B=early_B.argmax(1)
    for label,ix in (("any play",any_A),("any forecast",any_B)):
        z=choose(w,ix)
        print(label,data["names"][ORD,ix],trip(z),"against early control",
              trip(z-choose(w,picks["control"])))
    print("early B including controls",rho(early_B,y).mean())
    print("early B among first 96",rho(early_B[:,C:C+96],y[:,C:C+96]).mean())
    r=rho(early_B[:,C:].reshape(G,8,16),y[:,C:].reshape(G,8,16))
    print("early B within teaching family",r.mean(),"means",tab(r.mean(0),3))
    print("early B across tested task recipes")
    r=rho(early_B[:,None,C:],v[:,:,C:,:].mean(0).transpose(0,2,1))
    print(tab(r.mean(0),3))
    print("early B when signed pairs are combined",rho(early_B[:,C:].reshape(G,64,2).mean(2),
          y[:,C:].reshape(G,64,2).mean(2)).mean())

    for k in ("seven","forecast","both","control"):
        rez=n[k]-n["pool" if k!="both" else "shuffle"]
        print(k,"family premiums relative to",("pool" if k!="both" else "shuffle"),tab(rez.mean((0,1)),6),
              "positive cells",np.sum(rez.mean(0)[:,:7]>0),"of 56")
    d=n["both"]-n["shuffle"]
    exotic=d[:,:,7].mean(1)
    structured=d[:,:,:-1].mean((1,2))
    # Estimate sensitivity to independent lotteries vs equal structured families.
    t0=-exotic.mean()/(structured.mean()-exotic.mean())
    samples=np.random.default_rng(53187).integers(len(d),size=(5000,len(d)))
    ratios=-exotic[samples].mean(1)/(structured[samples]-exotic[samples]).mean(1)
    print("switch at structured mass",t0,np.quantile(ratios,[.025,.975]))


def prospects(data):
    p,v,w,n=grade(data)
    z=w[:,:,C:]
    plate=z.mean(0)
    denom=(n["optimal"]-n["uniform"])[:,:,:-1].mean((0,2))
    regret=(plate.max(1)[:,None]-plate)/denom[:,None]
    print("count within 1% available gain, at least one complete opposite pair?")
    for j,g in enumerate(NAMES):
        near=regret[j]<=.01
        print(g,int(near.sum()),int(near.reshape(64,2).all(1).sum()),"pairs; winner regret",
              tab(regret[j,:2],4))
    print("Convergence of choice with early block count. Mean of all contiguous windows.")
    for r in (1,2,4,8,16):
        ix=np.stack([data["cash"][i:i+r,:,C:,:-1].mean((0,3)).argmax(1) for i in range(SPLIT-r+1)])
        print(r, "available gap",regret[ORD[None],ix].mean(),"relative to pool",
              (plate[ORD[None],ix]-plate.mean(1)).mean(),"exact first",np.mean(regret[ORD[None],ix]<1.e-12))
    a=data["cash"][:SPLIT,:,C:,:7].mean(0)
    z=v[:,:,C:,:7].mean(0)
    # Worst regret versus a single best teacher for each prior. A linear
    # function on a simplex is largest at a vertex, so use all pure recipes.
    robust=C+np.argmin((a.max(1)[:,None,:]-a).max(2),axis=1)
    print("robust early",data["names"][ORD,robust])
    for label,k in (("seven",p["seven"]),("family-minimax",robust),
                    ("forecast",p["forecast"]),("win",np.repeat(C,G))):
        regret=z.max(1)-z[ORD,k-C]
        print(label,"mean per game worst pure family gap",regret.max(1).mean(),
              tab(regret.max(1),4),"uniform",regret.mean())
    print("teaching group means",tab(plate.reshape(G,8,16).mean((0,2)),6))
    # How well does a changed exam predict the seven-family value?
    for k in (1,2,4,8,16):
        cash=data['cash'][:k,:,C:,:-1].mean((0,3))
        print(k,"early rank agreement",rho(cash,plate).mean())


if __name__=="__main__":
    data=read()
    selector(data)
    prospects(data)
    # Describe the selected reward in the same standardized dictionary
    # used by the generator. Drop constant terminal columns.
    from prizes import basis,unit
    from levels import selected
    from solve import Game
    for name,field in [('bids',0),('claims',1),('delivery',0),('draw',3)]:
        g=Game(name)
        x,r,m=basis(g)
        Y=np.arctanh(selected(g)[:,1])
        Z=(x,r,m,np.column_stack([unit(g.W),x,r]))[field]
        z=np.linalg.lstsq(Z,Y,rcond=None)[0]
        assert np.linalg.norm(Z@z-Y)<1.e-8
        print(name,"coefficients",tab(z,3))
