"""Rebuild the Phase 5 figures from the entropy equations and the original dynamic program."""
import math
from pathlib import Path
import sys
import matplotlib
matplotlib.use("Agg")
from matplotlib import pyplot as plt
from matplotlib.ticker import FuncFormatter
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "notebook" / "P5-C005"))
from marker_finite import run

INK, TEAL, OCHRE = "#173750", "#006f69", "#a04417"
plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 9.0, "pdf.fonttype": 42,
    "text.color": INK, "axes.labelcolor": INK, "axes.edgecolor": "#a4b3bf",
    "xtick.color": INK, "ytick.color": INK, "axes.linewidth": .7,
    "axes.spines.right": False, "axes.spines.top": False,
})


def frame(label):
    fig, ax = plt.subplots(figsize=(6.35, 2.76))
    fig.subplots_adjust(left=.092, bottom=.204, top=.857, right=.96)
    ax.text(0, 1.085, label, transform=ax.transAxes, weight="bold", fontsize=9.6)
    ax.set_axisbelow(True)
    ax.grid(axis="y", color="#dae1e3", linewidth=.64)
    ax.tick_params(length=2.5, color="#a4b3bf", pad=5)
    return fig, ax


def save(fig, name):
    fig.savefig(HERE / (name + ".png"), dpi=260)
    fig.savefig(HERE / (name + ".pdf"), metadata={"CreationDate": None, "ModDate": None})
    plt.close(fig)


def H(p):
    return -p*math.log(p)-(1-p)*math.log1p(-p)


def erasure():
    # Invert equation (8) for the contrast between the two other specialties.
    r = H(1/3)-H(1/6)
    lo, hi = 0, 2/9
    for _ in range(64):
        w = (lo+hi)/2
        if 2/3*(math.log(2)-H((1+3*math.sqrt(w/2))/2)) < r:
            lo = w
        else:
            hi = w
    kappa = 1-(8*w)**2
    assert .19829608 < kappa < .19829609
    assert abs(37.5*(1-.01/kappa)-35.61) < .005
    fig, ax = frame("Membership variance saved in each school")
    ax.set(xlim=(75, 100.45), ylim=(-.6, 40.7), xticks=range(75,101,5),
           yticks=range(0,41,10), xlabel="Required share of the best pair saving")
    ax.xaxis.set_major_formatter(FuncFormatter(lambda x, _: f"{x:g}%"))
    ax.yaxis.set_major_formatter(FuncFormatter(lambda y, _: f"{y:g}%"))
    for share, color, ls in [(.1, OCHRE, "--"), (.5, TEAL, "-")]:
        x0 = 100*(1-2*share*kappa)
        ax.plot([75,x0,100],[0,0,37.5], color=color, lw=2, ls=ls, zorder=3)
        ax.plot(x0,0,"o",color=color,ms=4,clip_on=False)
    ax.plot(99, 37.5*(1-.01/kappa), "o", ms=4.5, color=TEAL)
    ax.annotate("99% requires 35.61%", (99,35.61), xytext=(92.8,37.1),
                ha="right", va="center", color=TEAL,
                arrowprops={"arrowstyle":"-", "lw":.7, "color":TEAL})
    ax.text(80.3, 21.4, "Equal demand\nexact minimum", color=TEAL, weight="bold")
    ax.text(95.1, 10.0, "90 / 10 split\nlower bound", color=OCHRE,
            va="center", ha="right", weight="bold")
    ax.annotate("80.17%",(100*(1-kappa),0), xytext=(76.4,6.4), color=TEAL,
                arrowprops={"arrowstyle":"-", "color":TEAL, "lw":.7})
    save(fig, "erasure")


def learning():
    tab = run()
    gap = tab["review"][:,0] - tab["control"][:,0]
    assert np.flatnonzero(gap < 0)[0] == 36375
    assert abs(1-tab["review"][-1,0]/tab["control"][-1,0]-.3092) < .00005
    t = 2**np.arange(9,19)
    fig, ax = frame("Mean regret to date, millionths of one case stake per visit")
    ax.set_xscale("log", base=2)
    ax.set(ylim=(21.7,39.6), xlim=(440,318000), yticks=[22,26,30,34,38],
           xlabel="Visits to date")
    ticks = t[[0,2,4,6,8,9]]
    ax.set_xticks(ticks, [f"{x:,}" for x in ticks], fontsize=8)
    ax.axvline(36375, color="#89999f", lw=.75, ls=":")
    for key, color, marker, ls in [("separate", OCHRE, "s","--"),
                                  ("control", INK,"^",":"),
                                  ("review", TEAL, "o","-")]:
        ax.plot(t, 1e6*tab[key][t,0]/t, color=color, lw=1.8, linestyle=ls,
                marker=marker, ms=3.7, markeredgecolor="white", markeredgewidth=.38)
    ax.text(600,38.12,"Review, separate records",color=OCHRE,fontsize=8.4,weight="bold")
    ax.text(600,32.46,"Neutral work (control)",color=INK,fontsize=8.4,weight="bold")
    ax.annotate("Review, shared records",(131072,1e6*tab["review"][131072,0]/131072),
                xytext=(26500,24.9), ha="right", color=TEAL, fontsize=8.6, weight="bold",
                arrowprops={"arrowstyle":"-", "color":TEAL, "lw":.75})
    ax.text(39200,30.4,"36,375",fontsize=8)
    save(fig, "learning")


if __name__ == "__main__":
    erasure()
    learning()
