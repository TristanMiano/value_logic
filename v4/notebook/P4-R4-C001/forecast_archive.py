"""Freeze an Elo archive on earlier seasons and value it at later decision prices."""
import csv
import io
import sys
from dataclasses import dataclass
from itertools import combinations
from pathlib import Path

import numpy as np
from scipy.optimize import minimize
from scipy.special import expit, logit

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"P4-R3-C001"))
from source_cache import read_source

REVISION = "6d880e939ad3d11d94c137c911681b3cf718fd74"
URL = f"https://raw.githubusercontent.com/fivethirtyeight/data/{REVISION}/nba-elo/nbaallelo.csv"
SHA = "d46ed3540ee8d9eca31b3e94cc8c777e0be5156173d814ebf65b8195e8d616bc"


def games():
    raw = read_source("nbaallelo-w4.csv", URL, SHA)
    seen, neutral = set(), set()
    year, forecast, outcome = [], [], []
    leagues = {}
    for row in csv.DictReader(io.StringIO(raw.decode("ascii"))):
        if row["game_location"] == "N":
            neutral.add(row["game_id"])
        if row["game_location"] != "H":
            continue
        game = row["game_id"]
        assert game not in seen
        seen.add(game)
        season = int(row["year_id"])
        year.append(season)
        forecast.append(float(row["forecast"]))
        winner = row["game_result"] == "W"
        assert winner == (int(row["pts"]) > int(row["opp_pts"]))
        outcome.append(float(winner))
        group = (row["lg_id"], "training" if season <= 1999 else "test")
        leagues[group] = leagues.get(group,0)+1
    assert seen.isdisjoint(neutral)
    print("home games, neutral games excluded, leagues", len(year), len(neutral), leagues)
    return np.array(year), np.array(forecast), np.array(outcome)


@dataclass
class Codebook:
    cuts: np.ndarray
    centers: np.ndarray

    def decode(self, p):
        return self.centers[np.searchsorted(self.cuts, p, side="right")]


class SortedForecasts:
    def __init__(self, p):
        self.x, weights = np.unique(p, return_counts=True)
        self.weight = np.r_[0,weights.cumsum()]
        self.first = np.r_[0.,np.cumsum(weights*self.x)]
        self.second = np.r_[0.,np.cumsum(weights*self.x**2)]
        self.n = len(self.x)

    def mean(self, i, j):
        return (self.first[j]-self.first[i])/(self.weight[j]-self.weight[i])

    def square(self, i, j):
        count = self.weight[j]-self.weight[i]
        total = self.first[j]-self.first[i]
        return self.second[j]-self.second[i]-total**2/count

    def worst(self, i, j):
        # Peak of the stop-loss difference is attained at this cell's mean.
        middle = self.mean(i,j)
        start = np.searchsorted(self.x, middle, side="right")
        start = min(j,max(i,start))
        return (self.first[j]-self.first[start]-(self.weight[j]-self.weight[start])*middle)/self.weight[-1]

    def book(self, ends):
        edges = [0]+list(ends)
        cuts = np.array([(self.x[i-1]+self.x[i])/2 for i in edges[1:-1]])
        centers = np.array([self.mean(i,j) for i,j in zip(edges,edges[1:])])
        return Codebook(cuts,centers)

    def squared_books(self, max_k):
        # Sorted least-squares interval cost is Monge; optimal predecessors are monotone.
        previous = np.full(self.n+1,np.inf)
        previous[0] = 0.
        back = np.zeros((max_k+1,self.n+1),dtype=int)
        books = {}
        for k in range(1,max_k+1):
            current = np.full(self.n+1,np.inf)
            def fill(lo,hi,left,right):
                if lo>hi:
                    return
                j = (lo+hi)//2
                low, high = max(k-1,left), min(j-1,right)
                if low == high:
                    cut = low
                else:
                    candidates = np.arange(low,high+1)
                    cut = low+int(np.argmin(previous[candidates]+self.square(candidates,j)))
                current[j] = previous[cut]+self.square(cut,j)
                back[k,j] = cut
                fill(lo,j-1,left,cut)
                fill(j+1,hi,cut,right)
            fill(k,self.n,k-1,0 if k==1 else self.n-1)
            ends = [self.n]
            for row in range(k,1,-1):
                ends.append(back[row,ends[-1]])
            books[k] = self.book(reversed(ends))
            previous = current
        return books

    def minimax_book(self, k):
        # Greedily extend each interval at a fixed allowed worst-threshold loss.
        def runs(tol):
            ends = []
            i = 0
            while i<self.n and len(ends)<=k:
                low,high = i+1,self.n
                while low<high:
                    j = (low+high+1)//2
                    if self.worst(i,j)<=tol:
                        low = j
                    else:
                        high = j-1
                ends.append(low)
                i = low
            return ends
        lo,hi = 0.,max(0.,self.worst(0,self.n))+1e-12
        for _ in range(44):
            mid = (lo+hi)/2
            if len(runs(mid))<=k:
                hi = mid
            else:
                lo = mid
        return self.book(runs(hi))


def fixed_book(train,cuts):
    cuts = np.array(cuts)
    cells = np.searchsorted(cuts,train,side="right")
    boundaries = np.r_[0.,cuts,1.]
    means = [np.mean(train[cells==j]) if np.any(cells==j)
             else (boundaries[j]+boundaries[j+1])/2 for j in range(len(cuts)+1)]
    return Codebook(cuts,np.array(means))


def uniform_return(y, report):
    return y*report-report**2/2


def fee_return(y, report, fee):
    return (y-fee)*(report>=fee)


def season_interval(diff,season):
    years = np.unique(season)
    sums = np.array([diff[season==y].sum() for y in years])
    counts = np.array([(season==y).sum() for y in years])
    ix = np.random.default_rng(416).integers(0,len(years),size=(12000,len(years)))
    draws = sums[ix].sum(axis=1)/counts[ix].sum(axis=1)
    return tuple(np.round(np.quantile(draws,[.025,.975]),6))


def calibrate(p,y,test):
    x = np.column_stack([np.ones(len(p)),logit(p)])
    def fun(b):
        linear = x@b
        return np.mean(np.logaddexp(0,linear)-y*linear), x.T@(expit(linear)-y)/len(y)
    fit = minimize(fun,[0.,1.],jac=True,method="BFGS",tol=1e-8)
    assert np.max(np.abs(fit.jac))<1e-7
    print("training recalibration offset and slope", fit.x)
    return expit(fit.x[0]+fit.x[1]*logit(p)), expit(fit.x[0]+fit.x[1]*logit(test))


def small_checks():
    p = np.array([.03,.11,.11,.27,.37,.53,.7,.83,.96])
    data = SortedForecasts(p)
    derived = data.squared_books(4)
    for k in range(1,5):
        ss,peak = np.inf,np.inf
        for cuts in combinations(range(1,data.n),k-1):
            bounds = (0,)+cuts+(data.n,)
            ss = min(ss,sum(data.square(i,j) for i,j in zip(bounds,bounds[1:])))
            peak = min(peak,max(data.worst(i,j) for i,j in zip(bounds,bounds[1:])))
        assert abs(np.sum((derived[k].decode(p)-p)**2)-ss)<1e-9
        book = data.minimax_book(k)
        at_centers = [np.maximum(p-t,0).mean()-np.maximum(book.decode(p)-t,0).mean()
                      for t in book.centers]
        assert abs(max(at_centers)-peak)<1e-9


def evaluate(train,test,y,season):
    data = SortedForecasts(train)
    optimal = data.squared_books(8)
    labels = {"one forecast":optimal[1], "favorite bit":fixed_book(train,[.5])}
    for k in (2,4,8):
        labels[f"average {k}"] = optimal[k]
        labels[f"equal width {k}"] = fixed_book(train,np.arange(1,k)/k)
        labels[f"worst {k}"] = data.minimax_book(k)
    reports = {name:book.decode(test) for name,book in labels.items()}
    reports["full"] = test
    base = uniform_return(y,reports["one forecast"])
    full = uniform_return(y,test)
    for name,pp in reports.items():
        actual = uniform_return(y,pp)
        implied = uniform_return(test,pp)
        fixed = [np.mean(fee_return(y,pp,t)) for t in (.4,.6,.8)]
        print(name, "model, realized, gain over constant, gain over full",
              *np.round([implied.mean(),actual.mean(),(actual-base).mean(),(actual-full).mean()],6),
              "95% paired seasons vs full", season_interval(actual-full,season),
              "fixed",np.round(fixed,5))
    for k in (2,4,8):
        mean,peak = labels[f"average {k}"],labels[f"worst {k}"]
        print(k,"average-trained cuts",np.round(mean.cuts,5),"worst-trained cuts",np.round(peak.cuts,5))
        # An exact test-set worst-case loss need only consider quotes and threshold-side limits.
        for name,book in (("average",mean),("worst",peak)):
            report = book.decode(test)
            t = np.unique(np.r_[test,report])
            order = np.argsort(report)
            s = report[order]
            pref = np.r_[0.,np.cumsum(test[order])]
            sorted_p = np.sort(test)
            ps = np.r_[0.,np.cumsum(sorted_p)]
            supremum = 0.
            for side in ("left","right"):
                i,j = np.searchsorted(sorted_p,t,side=side),np.searchsorted(s,t,side=side)
                regret = (ps[-1]-ps[i]-pref[-1]+pref[j]+(i-j)*t)/len(test)
                supremum = max(supremum,float(regret.max()))
            print("test worst implied regret",name,k,round(supremum,6))
    return reports


def main():
    small_checks()
    years,p,y = games()
    fit = years<=1999
    print("train and test games", sum(fit),sum(~fit),"seasons",min(years),max(years))
    print("test average forecast and win",p[~fit].mean(),y[~fit].mean())
    evaluate(p[fit],p[~fit],y[~fit],years[~fit])
    a,b = calibrate(p[fit],y[fit],p[~fit])
    print("recalibrated training probabilities")
    evaluate(a,b,y[~fit],years[~fit])


if __name__ == "__main__":
    main()
