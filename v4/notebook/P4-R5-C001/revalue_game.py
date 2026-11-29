"""Hidden payoff units under externally varied tickets on one frozen game."""

import argparse
import json
from pathlib import Path

import atlas
import frozen_boards as board
import numpy as np
import torch
from torch import nn
from torch.nn import functional as F


TICKETS = np.array([[1., -1.], [1., 0.], [0., -1.], [2., 1.], [-1., 2.], [.25, -1.75]])
TICKET_NAMES = ("net_X", "X_unit", "O_charge", "both_prizes", "favor_O", "high_O_charge")


def terminal_law(game):
    cells = game["x"][:, :9].reshape(-1, 3, 3).astype(int)
    orbit = [min(tuple(np.rot90(v, k).ravel()) for v in (b, b.T) for k in range(4)) for b in cells]
    term = np.flatnonzero(game["terminal"])
    keys = sorted({orbit[i] for i in term})
    where = {k: i for i, k in enumerate(keys)}
    row = np.zeros((len(cells), len(keys)))
    row[term, [where[orbit[i]] for i in term]] = 1.
    for s in reversed(range(len(cells))):
        edges = game["groups"].get(s)
        if edges:
            row[s] = row[game["child"][edges]].mean(axis=0)
    train, val, test = game["ids"]
    assert not ({orbit[i] for i in train} & {orbit[i] for i in np.r_[val, test]})
    assert np.max(abs(row.sum(axis=1)-1)) < 1e-12
    prize = np.zeros((len(keys), 2))
    for i in term:
        prize[where[orbit[i]]] = [game["winner"][i] == 1, game["winner"][i] == -1]
    true = row @ prize
    assert np.max(abs(true - board.returns(game, game["policies"]["uniform"])[:, :2])) < 1e-12
    return row, prize, true


def payments(ids, true, num, seed, mixed):
    rng = np.random.default_rng(seed)
    where = rng.integers(len(ids), size=num)
    w = rng.uniform(.25, 1.75, (num, 2)) if mixed else np.ones((num, 2))
    w[:, 1] *= -1
    p = true[ids[where]]
    draw = rng.uniform(size=num)
    value = w[:, 0] * (draw < p[:, 0]) + w[:, 1] * ((draw >= p[:, 0]) & (draw < p.sum(axis=1)))
    reported = value + rng.normal(0., .35, len(p))
    return where, w, reported


def logs(ids, true, num, seed, mixed):
    where, w, reported = payments(ids, true, num, seed, mixed)
    # Group the realized scalar squared loss by state. Nothing else is available to a fit.
    mom = np.zeros((len(ids), 6))
    per = np.column_stack((w[:, 0]**2, w.prod(axis=1), w[:, 1]**2,
                           w[:, 0]*reported, w[:, 1]*reported, reported**2))
    np.add.at(mom, where, per)
    return mom * (len(ids) / num)


def mse_by_state(pred, m):
    a, b = pred.T
    return ((m[:, 0]*a + 2*m[:, 1]*b-2*m[:, 3])*a
            + (m[:, 2]*b-2*m[:, 4])*b + m[:, 5])


class Ticket(nn.Module):
    def __init__(self, inputs, width, context, decoder, seed):
        super().__init__()
        torch.manual_seed(seed)
        self.context, self.decoder = context, decoder
        if context == "continued":
            self.terminal_units = nn.Parameter(torch.randn(inputs, width)*.15 - 1.)
        else:
            self.board_units = nn.Sequential(nn.Linear(inputs, 64), nn.ReLU(), nn.Linear(64, 64),
                                            nn.ReLU(), nn.Linear(64, width))
        self.mix = nn.Parameter(torch.randn(2, width)*.5)

    def hidden(self, x):
        if self.context == "continued":
            return x @ F.softplus(self.terminal_units)
        return F.softplus(self.board_units(x))

    def matrix(self):
        if self.decoder == "positive":
            return self.mix.softmax(dim=0)
        return self.mix

    def forward(self, x):
        return self.hidden(x) @ self.matrix().T


def fit(x, ids, train_m, val_m, config, steps, seed):
    train, val, _ = ids
    context, decoder, width = config
    model = Ticket(x.shape[1], width, context, decoder, seed)
    x = atlas.tensor(x)
    train_x, val_x = x[train], x[val]
    tr, va = atlas.tensor(train_m), atlas.tensor(val_m)
    opt = torch.optim.Adam(model.parameters(), lr=.012 if context == "continued" else .003)
    draw = torch.Generator().manual_seed(seed + 8157)
    best, checkpoint, selected = float("inf"), None, None
    for step in range(1, steps + 1):
        batch = torch.randint(len(tr), (256,), generator=draw)
        loss = mse_by_state(model(train_x[batch]), tr[batch]).mean()
        opt.zero_grad(set_to_none=True)
        loss.backward()
        opt.step()
        if step % 100 == 0 or step == steps:
            with torch.no_grad():
                val_loss = float(mse_by_state(model(val_x), va).mean())
            if val_loss < best:
                best = val_loss
                selected = step
                checkpoint = {k: v.detach().clone() for k, v in model.state_dict().items()}
    model.load_state_dict(checkpoint)
    with torch.no_grad():
        return model.hidden(x).numpy().astype(float), model.matrix().numpy().astype(float), selected


def choices(game, ids, values, true):
    # All options are scored from the purchaser's fixed ticket perspective.
    # One chosen move now, uniform play thereafter by both sides.
    edges_test = game["split"] == "test"
    result = []
    for j, ticket in enumerate(TICKETS):
        est, exact = values @ ticket, true @ ticket
        losses = []
        switches = []
        for edges in game["groups"].values():
            if not edges_test[edges[0]]:
                continue
            children = game["child"][edges]
            k = np.argmax(est[children].round(12))
            optimum = exact[children].max()
            losses.append(optimum - exact[children[k]])
            base = np.argmax((values[children] @ TICKETS[0]).round(12))
            switches.append(int(k != base))
        result.append(dict(ticket=TICKET_NAMES[j], value_rmse=board.rmse(est[ids] - exact[ids]),
                           mean_choice_loss=float(np.mean(losses)),
                           maximizing_choice=float(np.mean(np.array(losses) < 1e-10)),
                           switch_from_net_rate=float(np.mean(switches))))
    return result


def describe(game, true, h, D, width, selected, config, seed, mixed):
    train, _, test = game["ids"]
    estimate = h @ D.T
    # Match using only the frozen ticket decoder. Never fit axes from test outcomes.
    if width == 2:
        order = [0, 1] if D[0, 0]+D[1, 1] >= D[0, 1]+D[1, 0] else [1, 0]
    else:
        order = np.abs(D).argmax(axis=1).tolist()
    valid = len(set(order)) == 2
    unit = h[:, order]
    if config[1] == "signed":
        # Multiplying by its own readout coefficient removes scale for signed decoders.
        unit = unit * D[[0, 1], order]
    # In the positive case the normalized column fixes the scale; use the activation itself.
    accuracy = np.mean((unit[test]-true[test])**2, axis=0)**.5
    donors = np.random.default_rng(7131).permutation(test)
    patch = []
    for j, u in enumerate(order):
        effect = (h[donors, u]-h[test, u])[:, None] * D[:, u]
        wanted = true[donors, j] - true[test, j]
        patch.append(dict(intended_delta_rmse=board.rmse(effect[:, j]-wanted),
                          other_outcome_rms=board.rmse(effect[:, 1-j]),
                          ticket_delta_rmse=[board.rmse(effect @ w - w[j]*wanted) for w in TICKETS]))
    # Pick one best observed pure anchor of each type inside the fitting set, as in the theorem.
    err = abs(estimate - true).sum(axis=1)
    witnesses = [np.min(err[train][true[train, j] == 1.]) for j in range(2)]
    fixed = game["policies"]["uniform"]
    laws = [board.consistency(game, fixed, estimate[:, j], true[:, j]) for j in range(2)]
    eta = max(witnesses)/(1+max(witnesses))
    return dict(architecture=config[0], decoder=config[1], width=width, mixed_schedules=mixed, seed=seed,
                selected_step=selected, decoder_matrix=D.tolist(), assigned_units=order, distinct=valid,
                direct_unit_rmse=list(accuracy), pure_anchor_min_L1=witnesses, purity_bound_if_applicable=eta,
                laws=laws, patches=patch, tickets=choices(game, test, estimate, true))


def linear_reference(K, tr, moments):
    x = K[tr]
    cov00, cov01, cov11, b0, b1, _ = moments.T
    block00 = x.T @ (cov00[:, None]*x)
    block01 = x.T @ (cov01[:, None]*x)
    block11 = x.T @ (cov11[:, None]*x)
    gram = np.block([[block00, block01], [block01, block11]])
    b = np.r_[x.T@b0, x.T@b1]
    solution = np.linalg.lstsq(gram, b, rcond=1e-12)[0].reshape(2, -1).T
    return K @ solution


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache", required=True, type=Path)
    parser.add_argument("--steps", type=int, default=5000)
    parser.add_argument("--output", type=Path, default=Path("revalue_game.json"))
    args = parser.parse_args()
    torch.set_num_threads(1)
    board.acquire(args.cache)
    game = board.game(args.cache)
    K, _, true = terminal_law(game)
    tr, va, te = game["ids"]
    singular = np.linalg.svd(K[tr], compute_uv=False)
    out = dict(terminal_orbits=K.shape[1], rank=int(np.sum(singular > 1e-10)),
               least_singular=singular[-1], greatest_singular=singular[0], rows=[], references=[])
    for mixed in (True, False):
        tm = logs(tr, true, 262144, 563291, mixed)
        vm = logs(va, true, 65536, 563292, mixed)
        ols = linear_reference(K, tr, tm)
        out["references"].append(dict(mixed_schedules=mixed, tickets=choices(game, te, ols, true)))
        for seed in atlas.SEEDS:
            configs = [("continued", "positive", 2), ("board", "positive", 2)]
            if mixed:
                configs += [("continued", "signed", 2), ("continued", "positive", 4),
                            ("continued", "positive", 1)]
            for config in configs:
                x = K if config[0] == "continued" else game["x"]
                h, d, step = fit(x, game["ids"], tm, vm, config, args.steps, seed)
                out["rows"].append(describe(game, true, h, d, config[2], step, config, seed, mixed))
    out["exact_graph_and_rewards"] = choices(game, te, true, true)
    args.output.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
