"""Check fitness, calibration and projection against literal lotteries. Codex (GPT-6)."""
import numpy as np
import transfer as t


def score(b,c,K,pay,u,v):
    left,right = np.eye(t.N)[t.L],np.eye(t.N)[t.R]
    x = left*(.5+b[:,None])+right*(.5-b[:,None])
    y = left*(.5+c[:,None])+right*(.5-c[:,None])
    w = v-u
    table = pay+u[:,None]+(w[:,None]-w[None,:])
    return np.sum(K*(x@table@y.T))/t.M-.5*np.mean(b*b)


def main():
    rng = np.random.default_rng(169214)
    check = np.array([.63,.43,.605,.671,.531,.577])
    M = t.contest(check)
    np.testing.assert_allclose([M[0,1],M[0,2],M[2,4],M[4,0]],
                               [-.10,.105,.5-.605*.531,.031])
    np.testing.assert_allclose(M,-M.T,atol=1e-15)
    tests = 0
    largest = 0.
    for i in range(t.BLOCKS):
        pay,u,v,_,trials = t.world(i)
        eq = []
        for arm,r in enumerate(t.RATES):
            h,A = t.response(pay,u,v,arm)
            p = t.interior(h,A)
            largest = max(largest,np.max(abs(p)))
            eq.append(p)
            b,c = rng.uniform(-.45,.45,(2,t.M))
            K = np.eye(t.M) if arm>=4 else np.ones((t.M,t.M))/t.M
            s = -1. if arm in (4,6) else 1.
            matrix = -pay if arm==6 else pay
            def objective(x):
                return ((1-r)*score(x,c,K,matrix,s*u,s*v)+r*score(x,x,K,matrix,s*u,s*v))
            actual = objective(b)-objective(np.zeros(t.M))
            model = (b@(h+A@c)-.5*(b@b))/t.M
            assert abs(actual-model)<1e-13
            tests += 1
        eq = np.stack(eq)
        eq_answer = t.predictions(eq,pay,trials,eq[4])
        for j in (0,6,7,8,9):
            np.testing.assert_allclose(eq_answer[j],t.D.T@u,atol=1.e-13)
        # Removing or retaining only the cycles of a teacher preserves respectively
        # its crop frequencies or its entire adjustment to the recipient's prices.
        noisy = eq+rng.normal(size=eq.shape)*.03
        base = t.predictions(noisy,pay,trials,noisy[4])
        score_only = noisy.copy()
        score_only[4] = t.P@noisy[4]
        residual = noisy.copy()
        residual[4] -= score_only[4]
        np.testing.assert_allclose(t.D@score_only[4],t.D@noisy[4],atol=1e-13)
        np.testing.assert_allclose(t.predictions(score_only,pay,trials,noisy[4])[0],
                                   base[1],atol=1e-13)
        np.testing.assert_allclose(t.predictions(residual,pay,trials,noisy[4])[0],
                                   base[0],atol=1e-13)
    assert largest<.45
    print(f'Passed {tests} fitness contrasts in {t.BLOCKS} blocks. '
          f'Largest absolute equilibrium price {largest:.8f}.')


if __name__=='__main__':
    main()
