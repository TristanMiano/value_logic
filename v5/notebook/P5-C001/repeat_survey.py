"""P5-C001. Fixed rule and schedules in repeat_plan.md. Codex (GPT-6.3 Astra)."""
from aging_test import N, D, REP, LENGTHS, A, B, K, np, clean, sign, risk, balanced

SCHEDULES = ["stable", "swap8", "fade24", "half", "swap2",
             "swap5", "swap13", "fade12", "fade40", "quarter", "reverse"]


def copied(rng, jobs, mode):
    """Each line is one worker. Add a common final assessment and recover products."""
    w, h = jobs.shape
    labels = np.column_stack((jobs, np.zeros(w, dtype=int)))
    position = np.arange(1, h+2)
    def draw(basis):
        col = rng.integers(0, D, (w, 1))
        return rng.choice([-.5, .5], (w, 1)) * basis[labels, col]
    first, later = draw(A), draw(B)
    if mode == "stable":
        p = 0
    elif mode == "reverse":
        p, later = position > 2, -first
    elif mode == "half":
        p = (position > 8) & (labels < N//2)
    elif mode == "quarter":
        p = (position > 5) & (labels < N//4)
    elif mode.startswith("swap"):
        p = position > int(mode[4:])
    else:
        assert mode.startswith("fade")
        p = np.clip((position-2)/(int(mode[4:])-2), 0., 1.)
    grades = sign(rng, (1-p)*first + p*later)
    desk = grades[:, -1:] * sign(rng, np.full((w, 1), .5))
    role = rng.choice([-1., 1.], size=jobs.shape)
    changed = (role * grades[:, :-1]) != desk
    record = role * (1.-2.*changed)
    assert np.array_equal(record, grades[:, :-1]*desk)
    return record


def choose(rng, t, mode):
    tests = N*t//4
    jobs = np.repeat(rng.integers(0, N, (tests//N, 1)), N, axis=1)
    assert jobs.size == tests
    x = copied(rng, jobs, mode)
    deficit = np.zeros(len(LENGTHS))
    for idx, h in enumerate(LENGTHS[1:], 1):
        repeat = (x[:, :2].mean(axis=1) * x[:, 2:h].mean(axis=1)).mean()
        deficit[idx] = (.25 - repeat)*(h-2)/h
    score = 2*D/(.75*t*(np.array(LENGTHS)-1)) + 4*np.maximum(deficit, 0)**2
    return np.argmin(score)


def surveys(rng, t, mode, h):
    jobs = np.argsort(rng.random((t, N)), axis=1).reshape(-1, h)
    x = copied(rng, jobs, mode)
    ids = (N * jobs[:, :, None] + jobs[:, None, :]).ravel()
    prod = (x[:, :, None] * x[:, None, :]).ravel()
    out = []
    for end in [3*t//4, t]:
        pos = end * N * h
        counts = np.bincount(ids[:pos], minlength=N*N)
        totals = np.bincount(ids[:pos], weights=prod[:pos], minlength=N*N)
        raw = (totals/np.maximum(counts, 1)).reshape(N, N)
        out.append(risk(K, clean(raw, D)))
    return out


def replicate(rng, t, mode):
    idx = choose(rng, t, mode)
    short, full = np.array([surveys(rng, t, mode, h) for h in LENGTHS]).T
    fresh = risk(K, balanced(K, t, D, rng))
    direct = risk(K, balanced(K, 3*t//4, D, rng)) if idx == 0 else short[idx]
    return [fresh, *full, short[idx], direct], idx


def main():
    rng = np.random.Generator(np.random.PCG64(92408))
    print("t mode fresh 2 4 8 16 32 check rawcheck | se check rawcheck 8-check fresh-raw | choices")
    for t in [320, 1280]:
        for mode in SCHEDULES:
            vals, sel = zip(*(replicate(rng, t, mode) for _ in range(REP)))
            a = np.array(vals)
            v = np.column_stack([a[:, 6:], a[:, 3]-a[:, 6], a[:, 0]-a[:, 7]])
            print(t, mode, " ".join("%.5f" % x for x in a.mean(0)), "|",
                  " ".join("%.5f" % x for x in v.std(0, ddof=1)/np.sqrt(REP)), "|",
                  *np.bincount(sel, minlength=5))


if __name__ == "__main__":
    main()
