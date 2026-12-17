"""Assert legal play, full scoring and seat orientation independently."""
import numpy as np
from disc import setup, candidates, place
from arena import evaluate, select, play, orbits, motifs
from motifs import local
from checks import alternatives


def cross(n):
    rng = np.random.default_rng(480+n)
    z = setup(n)[0]
    board, dirs = setup(n)
    w = n+2
    moves = np.empty(n*n, np.int32)
    h = rng.normal(size=(2*orbits(n)[1]+motifs()[1]+10))
    skips = checks = 0
    p = 1
    for _ in range(n*n+10):
        own = board.reshape(w,w)[1:-1,1:-1].copy()*p
        scores = alternatives(own)
        k = select(board, p, dirs, moves, h, *orbits(n), *motifs())
        if k < 0:
            assert not scores
            skips += 1
            if skips == 2:
                break
        else:
            skips = 0
            val = local(np.stack(list(scores.values()))) @ h
            site = (k//w-1)*n+k%w-1
            assert site in scores and abs(val.max()-val[list(scores).index(site)]) < 1.e-7
            for key, after in scores.items():
                j = (key//n+1)*w + (key%n+1)
                u = board.copy()
                place(u, j, p, dirs)
                a = evaluate(u, w, p, h, *orbits(n), *motifs())
                assert abs(val[list(scores).index(key)]-a) < 1.e-7
                checks += 1
            place(board, k, p, dirs)
        p = -p
    assert skips == 2
    z, t, other = play(n, np.stack((h, h)), [-1,-1], 1, 8, n)
    assert all(np.array_equal(a[0], a[1]) for a in (z,t,other))
    for x in z[0]:
        assert not alternatives(x) and not alternatives(-x)
    return checks


if __name__ == '__main__':
    print([(n,cross(n)) for n in (6,8,10,12)])
