"""Complete-roster response and sharp completion bounds for migrant choice slots."""

from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
import warnings

import pandas as pd
import rdata

from migration import load


ROSTER_HASH = "a9b4f61336f9e1ac539fa783e722a72ef05c772bf0d1817e6259802a1a0f06f4"


def observations(solves, roster):
    if sha256(roster.read_bytes()).hexdigest() != ROSTER_HASH:
        raise ValueError("Unexpected bird roster")
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", UserWarning)
        birds = rdata.read_rda(roster)["df_birds"]
    birds = birds[(birds.immigrant == 1) & (birds.tutor == 0)].copy()
    # The event archive uses the final seven characters of the longer band ID.
    birds["ID"] = birds.ID.astype(str).str[-7:]
    assert birds.ID.is_unique and birds.new_population.notna().all()
    birds["calendar"] = pd.to_datetime(birds.date_in_aviary).dt.year
    # The roster restarts its numbering in the second experimental year.
    birds["destination"] = (birds.new_population + 12*(birds.calendar-2021)).astype(int)
    public = solves.groupby("population", observed=True).condition_payoff
    assert public.nunique().max() == 1
    food = public.first().to_dict()
    surroundings = solves.groupby("population", observed=True).condition_environment
    assert surroundings.nunique().max() == 1
    habitat = surroundings.first().to_dict()
    events = solves[(solves.immigrant == "Immigrant") & (solves.tutor == 0)
                    & solves.post_immigration].sort_values("full_timestamp")
    assert set(events.ID).issubset(set(birds.ID))
    rows = []
    for b in birds.itertuples():
        bird = events[events.ID == b.ID]
        assert all(bird.population == b.destination), (b.ID, b.destination, set(bird.population))
        for name, start in (("early", 0), ("late", 10)):
            ten = bird[bird.exp_day_post_immigration.between(start, start+3)].head(10)
            local = int(ten.res_solve.sum())
            rows.append(dict(bird=b.ID, dest=b.destination, year=b.calendar, payoff=str(food[b.destination]).split()[0],
                             habitat=str(habitat[b.destination]).split()[0],
                             window=name, local=local, old=len(ten)-local, missing=10-len(ten),
                             any_local=int(local > 0), full=int(len(ten) == 10)))
    return pd.DataFrame(rows)


def summarize(rows):
    for year, panel in (("both", rows), ("2022", rows[rows.year == 2022])):
        sums = panel.groupby(["payoff", "window"]).agg(n=("bird", "size"), local=("local", "sum"),
                old=("old", "sum"), missing=("missing", "sum"), ever=("any_local", "sum"),
                full=("full", "sum"))
        sums["lower"] = sums.local / (10*sums.n)
        sums["upper"] = (sums.local+sums.missing) / (10*sums.n)
        print(year, sums.round(4).to_string())
        for name, x, y in (("late A-S", ("Asymmetric", "late"), ("Symmetric", "late")),
                           ("A late-early", ("Asymmetric", "late"), ("Asymmetric", "early")),
                           ("S late-early", ("Symmetric", "late"), ("Symmetric", "early"))):
            a, b = sums.loc[x], sums.loc[y]
            print(name, "completion difference interval",
                  round(a.lower-b.upper, 4), round(a.upper-b.lower, 4))
        for condition, panel_rows in panel.groupby("payoff"):
            early = panel_rows[panel_rows.window == "early"].set_index("bird")
            late = panel_rows[panel_rows.window == "late"].set_index("bird").reindex(early.index)
            e0, e1 = early.local, early.local + early.missing
            l0, l1 = late.local, late.local + late.missing
            print(condition, "increased, possible; strictly crossed midpoint, possible",
                  int((l0 > e1).sum()), int((l1 > e0).sum()),
                  int(((e1 < 5) & (l0 > 5)).sum()), int(((e0 < 5) & (l1 > 5)).sum()))
        def robust_gain(frame):
            a = frame[frame.payoff == "Asymmetric"]
            s = frame[frame.payoff == "Symmetric"]
            return min((2*a.local-10).sum(), (2*s.old-10).sum())/(10*len(frame))
        late = panel[panel.window == "late"]
        print("minimum late gain over best uniform", round(robust_gain(late), 4),
              "leave-one-destination min/max", [round(f, 4) for f in
              (min(robust_gain(late[late.dest != d]) for d in late.dest.unique()),
               max(robust_gain(late[late.dest != d]) for d in late.dest.unique()))])
        for name, group in late.groupby("habitat"):
            print(name, "habitat, min gain", round(robust_gain(group), 4))


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("solves", type=Path)
    parser.add_argument("roster", type=Path)
    args = parser.parse_args()
    summarize(observations(load(args.solves), args.roster))
