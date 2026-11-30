"""Paid project choice and the out-of-context cash value of each induced lottery."""

from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path

import numpy as np
import pandas as pd


HASHES = {
    "Value_BFH.dta": "1778b3b2a5de982b44f40ae141a4384348f94a75d6f4660b901b1b0652df1258",
    "intrinsic_team.dta": "8e0020f8bf364e55199355b7a3ffd0572a726fed61fd7323289fe9466298e8dd",
}


def records(root, filename):
    path = root / filename
    if sha256(path.read_bytes()).hexdigest() != HASHES[filename]:
        raise ValueError("Unexpected source " + filename)
    fields = ["situation","type", "IV", "offeraccept", "offeracceptd"]
    original = filename == "Value_BFH.dta"
    fields += ["sessionid", "subject", "maecontrol"] if original else ["groupid", "team", "keepobs"]
    d = pd.read_stata(path, columns=fields, convert_categoricals=False)
    if original:
        d = d[(d.maecontrol == 0) & (d.type == 1)].copy()
        d["unit"] = d.groupby(["sessionid", "subject"]).ngroup()
        d["cohort"] = "original single"
    else:
        d = d[(d.keepobs == 1) & (d.type == 1)].copy()
        d["unit"] = d.groupid
        d["cohort"] = np.where(d.team == 1, "replication team", "replication single")
    assert (d.offeraccept > 0).all()
    assert np.allclose(d.IV, d.offeracceptd - d.offeraccept)
    d["premium"] = d.IV / d.offeraccept
    return d


def action(margin):
    return np.where(margin > 1e-10, 1., np.where(margin < -1e-10, 0., .5))


def transfer(table, fee):
    source = table.drop(columns=[5, 10]).mean(axis=1)
    destination = table[[5, 10]]
    n = len(table)
    common = (destination.sum() - destination) / (n-1)
    others_source = (source.sum()-source)/(n-1)
    personal = pd.DataFrame({game:source for game in destination})
    partial = common.add((source-others_source)/2, axis="index")
    net = destination - fee
    policies = [common, personal, partial]
    losses = [np.maximum(net,0) - net*action(p-fee) for p in policies]
    return [round(float(x.to_numpy().mean()), 4) for x in losses]


def external_comparison(table, prior, fee):
    """Hold fixed the common policy trained in a separate original or replication cohort."""
    test = table[[5, 10]]
    net = test - fee
    grant_loss = np.maximum(-net, 0)
    decline_loss = np.maximum(net, 0)
    common_oracle = np.minimum(grant_loss.mean(), decline_loss.mean()).mean()
    probability = action(prior[[5,10]].mean() - fee)
    external = (decline_loss - net*probability).to_numpy().mean()
    return round(float(external),4), round(float(common_oracle),4)


def personal_gain(table, fee):
    source = table.drop(columns=[5,10]).mean(axis=1)
    net = table[[5,10]] - fee
    private_loss = (np.maximum(net,0) - net.mul(action(source-fee),axis="index")).mean().mean()
    common = np.minimum(np.maximum(net,0).mean(),np.maximum(-net,0).mean()).mean()
    return float(common - private_loss)


def summarize(d):
    table = d.pivot(index="unit",columns="situation",values="premium")
    assert table.notna().all().all() and list(table.columns) == list(range(1,11))
    low, high = table.loc[:,1:5].mean(axis=1), table.loc[:,6:10].mean(axis=1)
    means = table.mean(axis=1)
    print("n; mean/median personal average; positive average",
          len(table), round(means.mean(),4), round(means.median(),4),sum(means > 1e-10))
    print("positive at both stakes / negative at both / both signs across games",
          sum((low>1e-10)&(high>1e-10)),sum((low < -1e-10)&(high < -1e-10)),
          sum((table.min(axis=1)<-1e-10)&(table.max(axis=1)>1e-10)))
    for label,games in [("low",list(range(1,6))),("high",list(range(6,11))),
                        ("aligned",[5,10]),("conflict",[1,2,3,4,6,7,8,9])]:
        group=table[games].mean(axis=1)
        print(label, "mean, median, strictly positive units", round(group.mean(),4),
              round(group.median(),4),sum(group>1e-10))
    print("range of raw ratios",round(table.min().min(),3),round(table.max().max(),3))
    for fee in (0,.1,.25):
        print("transfer loss for fee",fee,"common/personal/half",
              transfer(table,fee), "capped [-1,1]", transfer(table.clip(-1,1),fee))
    print("personal advantage vs best common at .25: raw / capped / worst one-unit deletion",
          round(personal_gain(table,.25),4), round(personal_gain(table.clip(-1,1),.25),4),
          round(min(personal_gain(table.drop(i),.25) for i in table.index),4))
    return table


if __name__ == "__main__":
    p = ArgumentParser(description=__doc__)
    p.add_argument("directory",type=Path)
    root = p.parse_args().directory
    tables = {}
    for filename in HASHES:
        for cohort,d in records(root,filename).groupby("cohort"):
            print(cohort)
            tables[cohort] = summarize(d)
    for name, table in tables.items():
        prior = tables["replication single" if name == "original single" else "original single"]
        for fee in (0,.1,.25):
            print(name, "fee / other-cohort common / best hindsight common",
                  fee, *external_comparison(table, prior, fee))
