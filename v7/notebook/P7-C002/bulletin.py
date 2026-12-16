"""A diagnostic subscription, before users see their own prices to act.

All scores use features available by 10 on complete days. A message may affect
two decisions in opposite ways. Each user updates an existing public forecast.
"""
from dataclasses import dataclass
from pathlib import Path
import sys
import numpy as np

from rentals import PUBLIC, PRIVATE, daily, frame, hourfile
from forecasters import FORMS, LEVEL, features, targets, boundaries, ridge
from news import load


@dataclass
class Market:
    names: tuple
    scores: np.ndarray                  # time, bulletin
    y: np.ndarray                       # time, role
    public: np.ndarray                  # time, role
    a: int                             # start of calibration period
    b: int                             # start of subscription period

    def get(self, name):
        return self.scores[:,self.names.index(name)]


def market(df, alternative="default", source=None):
    a,b = boundaries(len(df))
    x, outcomes = features(df,a), targets(df)
    y = outcomes[:,:2]
    if source is not None:
        # Applying a trained forecaster is distinct from training a new one.
        fit = boundaries(len(source))[0]
        z, response = features(source,fit), targets(source)
        both = np.vstack([z[:fit],x])
        trained = ridge(both,response,fit)[fit:]
    else:
        trained = ridge(x,outcomes,a)
    u = len(PUBLIC)
    public = ridge(x[:,:u],y,a)
    # Level rewards equally weight the two different uses. Contrast (=joint)
    # favors a busy midday AND a busy evening, the two buyers need opposite actions.
    level = ridge(x,y.mean(axis=1,keepdims=True),a)
    pubjoint = ridge(x[:,:u],outcomes[:,3:4],a)
    names = FORMS[2:14]+("level","public_joint")
    scores = np.column_stack([x[:,u:],trained,level,pubjoint])
    assert len(names)==scores.shape[1]
    if alternative=="forest":
        from sklearn.ensemble import ExtraTreesRegressor
        public = ExtraTreesRegressor(n_estimators=192,max_features=.8,
             min_samples_leaf=4,random_state=783).fit(x[:a,:u],y[:a]).predict(x[:,:u])
    elif alternative=="constant":
        public = np.zeros_like(y)
    else:
        assert alternative=="default"
    return Market(names,scores,y,public,a,b)


def noise_free_benefit(y,reference,action):
    """Integrate independent uniform deployment prices for each date."""
    return ((y-reference)**2-(y-action)**2)*.5


def calibrate(score,y,public,a,b,levels=LEVEL,shrink=4):
    """Consider one cutoff at each of nine quantiles. Four pseudo days per cell.
    Returns reference forecast, question, action forecast, change after a yes.
    """
    diff = y[a:b]-public[a:b]
    raw = public+diff.mean(axis=0)
    resid = diff-diff.mean(axis=0)
    reference = raw.clip(0.,1.)
    q = np.quantile(score[a:b],levels)
    yes = score[:,None]>q[None,:]
    count = yes[a:b].sum(axis=0)[:,None]
    up = yes[a:b].T@resid
    dy = up/(count+shrink)
    dn = -up/(b-a-count+shrink)
    update = np.where(yes[:,:,None],dy[None],dn[None])
    action = (raw[:,None,:]+update).clip(0.,1.)
    return reference,q,action,dy-dn


def value(y,base,act):
    return noise_free_benefit(y[:,None,:],base[:,None,:],act)


def continuous(score,y,public,a,b):
    """Recalibrate a full scalar score with a slope shrunk toward zero."""
    resid = y[a:b]-public[a:b]
    raw = public+resid.mean(axis=0)
    x = score-score[a:b].mean()
    size = x[a:b]@x[a:b]
    d = x[a:b]@resid/max(size,1.e-20)*(b-a)/(b-a+8.)
    return (raw+x[:,None]*d).clip(0.,1.)


def trial(s,source):
    """Read a single bit or receive the actual score. Fit on period two."""
    a,b,y,p = s.a,s.b,s.y,s.public
    z = s.get(source)
    base,q,act,jump = calibrate(z,y,p,a,b)
    change = value(y,base,act)
    fit = change[a:b].mean(0)
    selected = fit.round(12).argmax(0)
    common = fit.sum(1).round(12).argmax()
    raw = continuous(z,y,p,a,b)
    return dict(base=base,q=q,answer=z[:,None]>q[None,:],cut=act,change=change,
                jump=jump,self=selected,sum=common,raw=raw,
                full=noise_free_benefit(y,base,raw))


def attach_net(s,scores,names=FORMS[14:]):
    return Market(s.names+names,np.column_stack([s.scores,scores]),s.y,s.public,s.a,s.b)


def pilot(tmp):
    df=frame(daily(hourfile(tmp)))
    net,pub=load(tmp,32)
    for alternative in ("default","forest","constant"):
        s=attach_net(market(df,alternative),net[0,:,14:])
        a,b=s.a,s.b
        if alternative=="default":
            assert np.allclose(s.public,pub[:,:2])
            assert np.allclose(s.scores[:,:12],net[0,:,2:14])
        print(alternative,len(s.y)-b)
        for tag in s.names:
            o=trial(s,tag)
            d=o["self"]
            tests=o["change"][b:].mean(0)
            print(tag,*d, o["sum"],np.round(np.r_[tests[1],tests[d,[0,1]],
                  o["full"][b:].mean(0)]*1000,2))


if __name__=="__main__":
    pilot(Path(sys.argv[1]))
