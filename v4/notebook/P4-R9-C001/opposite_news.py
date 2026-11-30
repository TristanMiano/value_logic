"""Test contrasting held-out bids across market valence and cursor direction."""

from argparse import ArgumentParser
from pathlib import Path

import numpy as np
import pandas as pd

from early_info import source


def summarize(data):
    f = pd.DataFrame({"person":data[:,0],"later":data[:,1]>100,"market":np.sign(data[:,3]),
                      "cursor":np.sign(data[:,15]),"bid":data[:,8]})
    d = f[f.bid.notna() & (f.market!=0) & (f.cursor!=0)]
    by = d.groupby(["person","later","market","cursor"]).bid
    rates = by.mean().unstack(["later","market","cursor"])
    size = by.size().unstack(["later","market","cursor"]).reindex_like(rates)
    eligible = (size.fillna(0)>=5).all(axis=1)
    train, test = rates.loc[eligible,False], rates.loc[eligible,True]
    print("omitted answered trials with neutral market or cursor", f.bid.notna().sum()-len(d))
    print("eligible participants", len(train), "of", f.person.nunique(), "cells", train.columns.to_list())
    for margin in (5,0):
        for sign in (1,-1):
            prior, held = sign*train, sign*test
            strict = (prior >= margin).all(axis=1) if margin else (prior>0).all(axis=1)
            pooled = d[~d.later].groupby("person").bid.mean().reindex(train.index)*sign
            pooled = pooled>=margin if margin else pooled>0
            for name,selected in (("four cells",strict),("pooled",pooled)):
                follow = held.loc[selected]
                retained = (follow>=margin).all(axis=1) if margin else (follow>0).all(axis=1)
                direction = (follow>0).all(axis=1)
                print("margin, sign, screen; n, later beyond same margin, later signed in every cell",
                      margin,sign,name, len(follow), int(retained.sum()), int(direction.sum()),
                      "later cell means in original pence", (sign*follow.mean()).round(2).tolist())
                if margin == 5 and name == "four cells":
                    later = d[d.later & d.person.isin(follow.index)].copy()
                    later["capped"] = later.bid.clip(-20,20)
                    clipped = sign*later.groupby(["person","market","cursor"]).capped.mean().unstack(["market","cursor"])
                    print("later positive direction in four cells with 20p cap",
                          int((clipped>0).all(axis=1).sum()), "of", len(clipped))
                    receipts = later[later.person.isin(follow.index[retained])]
                    shares = receipts.groupby("person").bid.agg(
                        agreed=lambda s:(sign*s>0).mean(), opposed=lambda s:(sign*s<0).mean())
                    print("people passing 5p again, mean share of later bids agreeing or opposing",
                          shares.mean().round(4).to_dict())


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("mat",type=Path)
    summarize(source(parser.parse_args().mat))
