"""The same three illustrations in screen and vector editions."""
from pathlib import Path
import csv
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from matplotlib.ticker import PercentFormatter

HERE = Path(__file__).resolve().parent
INK = "#15344F"
TEAL = "#00746B"
SLATE = "#516579"
AMBER = "#AB4818"
PALE = "#E5EDF1"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10,
                     "text.color": INK, "axes.labelcolor": INK, "axes.edgecolor": PALE,
                     "xtick.color": SLATE, "ytick.color": SLATE, "pdf.fonttype": 42,
                     "axes.spines.right": False, "axes.spines.top": False,
                     "axes.spines.left": False, "xtick.major.size": 0, "ytick.major.size": 0})


def save(fig, name):
    fig.savefig(HERE/(name+".png"), dpi=220, facecolor="white")
    fig.savefig(HERE/(name+".pdf"), metadata={"CreationDate": None, "ModDate": None})
    plt.close(fig)


def cards():
    fig, ax = plt.subplots(figsize=(7.45, 2.32))
    fig.subplots_adjust(left=.008, right=.993, bottom=.01, top=.99)
    ax.set(xlim=(-5.8, 18.05), ylim=(-.35, 5.9))
    ax.axis("off")
    ax.text(-5.7, 5.34, "Delivery chance", weight="bold")
    ax.text(0, 5.34, "Each square is one offer, from cheapest to dearest", weight="bold")
    for i, v in enumerate([-7.5, -3.5, .5, 4.5, 7.5]):
        ax.text(v+8, 4.79, f"{v:g}".replace("-", "−"), ha="center", fontsize=9, color=SLATE)
    for y, title, caption in [(4.1, "Original bet", "Both accept 8"),
                               (1.48, "Event reversed", "Terms unchanged")]:
        ax.text(-5.7, y+.1, title, color=INK, weight="bold", va="center")
        ax.text(-5.7, y-.55, caption, color=SLATE, fontsize=8.5, va="center")
        for j, b in enumerate((3, -3)):
            u = -b
            price = b+u if y>2 else -b+u
            rate = 2**(b if y>2 else -b)
            assert round(9*rate/(1+rate)) in (1, 8)
            yy = y-.74*j
            ax.text(-.3, yy, f"{round(9*rate/(1+rate))}/9", ha="right", va="center")
            for i in range(16):
                take = i-7.5 < price
                ax.add_patch(FancyBboxPatch((i+.075, yy-.25), .85, .50,
                             boxstyle="round,pad=0.01,rounding_size=.08", lw=0,
                             fc=TEAL if take else PALE))
            ax.text(16.45, yy, str(price+8), va="center", weight="bold", color=TEAL)
    ax.axhline(2.61, color=PALE, lw=1.1)
    ax.text(0, -.13, "Filled squares and counts show accepted offers.", color=TEAL, fontsize=9)
    save(fig, "offers")


def rows(path, name):
    with path.open(encoding="utf8") as f:
        return [r for r in csv.DictReader(f) if r["arm"] == name]


def reuse():
    fig, (a, b) = plt.subplots(1, 2, figsize=(7.45, 3.22), gridspec_kw={"width_ratios":[1.45,1]})
    fig.subplots_adjust(left=.082, bottom=.18, right=.94, top=.825, wspace=.43)
    a.set_title("A   Reversals alone", loc="left", weight="bold", fontsize=11, color=INK, pad=12)
    b.set_title("B   With other signals", loc="left", weight="bold", fontsize=11, color=INK, pad=12)
    a.set(xlim=(-.13,9.25), ylim=(-.03,1.035), xticks=[0,1,3,5,7,9], yticks=np.arange(0,1.01,.25))
    a.set_xlabel("Number of reversals", labelpad=7)
    a.yaxis.set_major_formatter(PercentFormatter(1,decimals=0))
    a.grid(axis="y",color=PALE)
    b.set(xlim=(0,.75),ylim=(-.6,3.68),yticks=[],xticks=[0,.25,.5,.75])
    b.xaxis.set_major_formatter(PercentFormatter(1,decimals=0))
    for i,(key,name,color,style,shape) in enumerate([
        ("long","Long practice",INK,"-","s"), ("own","Two answers",TEAL,"-","o"),
        ("first","One answer",AMBER,"--","^"), ("direct","Direct",SLATE,":","D")]):
        r=rows(HERE/"reuse.csv",key)
        assert len(r)==32
        vals=np.mean([[float(x["n"+str(j)]) for j in range(10)] for x in r],axis=0)
        a.plot(range(10),vals,linestyle=style,lw=2,marker=shape,ms=4,color=color,zorder=5-i)
        if i<2:
            a.text(9.52,vals[-1],f"{vals[-1]:.0%}",fontsize=9,color=color,va="center",weight="bold")
        score=np.mean([float(x["interspersed"]) for x in r])
        y=3-i
        b.text(.003,y+.23,name, color=color,fontsize=9,weight="bold")
        b.barh(y-.09,score,height=.31,color=color)
        b.text(score+.015,y-.09,f"{score:.1%}",fontsize=9,color=color,va="center")
    b.set_xlabel("Pass the full set",labelpad=7)
    save(fig,"reuse")


def moves():
    fig = plt.figure(figsize=(7.45,2.82))
    a,b=[fig.add_axes([.01+i*.225,.235,.2,.52]) for i in range(2)]
    for i,ax in enumerate([a,b]):
        ax.set(xlim=(0,3),ylim=(3,0),aspect="equal")
        ax.axis("off")
        for j in [1,2]:
            ax.axvline(j,color="#A6B8C1",lw=1.1)
            ax.axhline(j,color="#A6B8C1",lw=1.1)
        ax.plot([.33,2.67],[2.67,.33],color="#F5D5C3",lw=8,solid_capstyle="round",zorder=0)
        idx=[4,0][i]
        for k,v in enumerate("..OX..O.X"):
            if k==idx or v!=".":
                ax.text(k%3+.5,k//3+.5,"X" if k==idx else v,ha="center",va="center",
                        fontsize=21,weight="bold",color=TEAL if k==idx else INK)
        ax.set_title(["Center","Upper left"][i],fontsize=11,weight="bold",color=INK,pad=11)
        ax.text(1.5,3.52,["Forced win","Forced loss"][i],ha="center",color=[TEAL,AMBER][i])
    import sys
    sys.path.insert(0,str(HERE.parent/"notebook"/"P6-C004"))
    from replay import Game,Player
    g=Game()
    p=Player(g,"free")
    start=next(i for i in g.order if g.show(i)=="..O/X../O.X")
    i,j=g.children[start,[4,0]]
    values=np.array([p.p[[i,j]],p.edit(i,j,1,53)])
    a=fig.add_axes([.53,.22,.43,.53])
    a.set(xlim=(-1.4,1.4),ylim=(-.55,2.05),yticks=[],xticks=[-1,0,1])
    a.set_title("Score of each move",loc="left",fontsize=11,weight="bold",color=INK,pad=11)
    a.axvline(0,color="#A6B8C1",lw=1,zorder=0)
    for n, pair in enumerate(values):
        y=1.24-n*1.30
        a.text(-1.4,y+.49,["Original","Swap neuron 53"][n],fontsize=9,weight="bold")
        for k,val in enumerate(pair):
            col=[TEAL,AMBER][k]
            a.barh(y+.13-.28*k,val,height=.225,color=col)
            a.text(val+np.sign(val)*.04,y+.13-.28*k,f"{val:+.2f}".replace("-","−"),
                   ha="right" if val<0 else "left",va="center",color=col,fontsize=8.5)
    save(fig,"moves")


if __name__=="__main__":
    cards()
    reuse()
    moves()
