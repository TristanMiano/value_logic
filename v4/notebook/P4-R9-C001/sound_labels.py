"""First-use and second-word choices with real nonce-word/shape assignments."""

from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path

import numpy as np
import pandas as pd


def summarize(path):
    if sha256(path.read_bytes()).hexdigest() != "27cc041f11bcdbb949970e8e04c74fa9a06dce4d3ffdf02518e2a14292d58157":
        raise ValueError("Unexpected source")
    data = pd.read_csv(path, usecols=["ID","Language","Family","trial","Condition","match"])
    assert data.match.isin([True,False]).all()
    first = data[data.trial == 1].copy()
    second = data[data.trial == 2][["ID", "Condition", "match"]]
    df = first.merge(second,on="ID",suffixes=("_first","_second"),validate="one_to_one")
    assert (df.Condition_first != df.Condition_second).all()
    by_word = first.groupby("Condition").match.mean()
    by_language = first.pivot_table(index=["Family","Language"],columns="Condition",values="match")
    assert by_language.notna().all().all()
    local = by_language.mean(axis=1)
    size = first.groupby(["Language","Condition"]).size()
    print("people / languages / families / first-word sample-size range",
          len(df),len(local),first.Family.nunique(),size.min(),size.max())
    print("first, participant / equal word / equal language & word / equal family-language-word",
          round(first.match.mean(),4),round(by_word.mean(),4),round(local.mean(),4),
          round(local.groupby(level=0).mean().mean(),4))
    print("first by word",by_word.to_dict(), "equal-language by word",by_language.mean().to_dict())
    print("language first-use balanced above/equal/below half",
          sum(local>.5+1e-10),sum(abs(local-.5)<1e-10),sum(local<.5-1e-10))
    print("negative language margins",local[local<.5-1e-10].round(4).to_dict())
    df["common"] = df.match_second.astype(float)
    df["own"] = (df.match_first == df.match_second).astype(float)
    inferred = pd.Series(index=df.index,dtype=float)
    for language in df.Language.unique():
        train, held = df[df.Language != language], df[df.Language == language]
        probs = train.groupby(["Condition_first","match_first"]).match_second.mean()
        for (word,prior),rows in held.groupby(["Condition_first","match_first"]):
            p=probs[word,prior]
            response = float(p>.5) if p != .5 else .5
            inferred.loc[rows.index] = np.where(rows.match_second,response,1-response)
    df["transfer"] = inferred
    # Expected match to the first choice of another person with the same
    # language and word order. Exclude the actual respondent from the pool.
    peers = df.groupby(["Language", "Condition_first"]).match_first
    p_peer = (peers.transform("sum") - df.match_first.astype(int)) / (peers.transform("size") - 1)
    df["matched_peer"] = np.where(df.match_second, p_peer, 1 - p_peer)
    balanced = df.groupby(["Language", "Condition_first"])[["own", "matched_peer"]].mean()
    own_gain = (balanced.own - balanced.matched_peer).groupby(level=0).mean()
    print("matched-peer accuracy, own advantage, languages with positive advantage",
          round(balanced.matched_peer.mean(), 4), round(own_gain.mean(), 4), (own_gain > 1e-10).sum())
    print("own minus matched peer by first word",
          (balanced.own - balanced.matched_peer).groupby(level=1).mean().round(4).to_dict())
    for holdout in ("Language", "Family"):
        for group, test in df.groupby(holdout):
            train = df[df[holdout] != group]
            for name, columns in (("common_bits", ["Condition_first"]),
                                  ("conditional_bits", ["Condition_first", "match_first"])):
                cells = train.groupby(columns).match_second.agg(["sum", "size"])
                probs = test[columns].merge(cells.reset_index(), on=columns, how="left",
                                            validate="many_to_one")
                estimate = (probs["sum"].to_numpy() + .5) / (probs["size"].to_numpy() + 1)
                assert np.isfinite(estimate).all()
                observed = np.where(test.match_second, estimate, 1-estimate)
                df.loc[test.index, name] = -np.log2(observed)
        risks = df.groupby(["Language", "Condition_first"])[["common_bits", "conditional_bits"]].mean()
        gains = (risks.common_bits - risks.conditional_bits).groupby(level=0).mean()
        print(holdout, "held out, log losses, gain in bits, languages with gains",
              risks.mean().round(4).to_dict(), round(gains.mean(), 4), (gains > 0).sum())
    print("second accuracy by first word")
    print(df.groupby("Condition_first")[["common","own","transfer"]].mean().round(4))
    panel = df.groupby(["Language","Condition_first"])[["common","own","transfer"]].mean()
    print("second equal language/word",panel.mean().round(4).to_dict())
    word_gain = (panel.transfer - panel.common).groupby(level=1).mean()
    print("held-out gain from reading first response by first word", word_gain.round(4).to_dict())
    fee = .012
    print("net gain read everyone, read only bouba-first, fee", round(word_gain.mean()-fee, 5),
          round((word_gain["bouba"]-fee)/2, 5), fee)
    print("two matches / no matches / same shape in both",
          sum(df.match_first & df.match_second),sum(~df.match_first & ~df.match_second),
          sum(df.match_first != df.match_second))
    # A public policy with a known legacy code versus a first-use mapping.
    q = local.mean()
    for legacy, new, cost in [(.1,.3,.02),(.2,.3,.02)]:
        print("fraction legacy, new, transition cost, net gain from switching",
              legacy,new,cost,round(new*(2*q-1)-legacy-cost,4))


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("data",type=Path)
    summarize(parser.parse_args().data)
