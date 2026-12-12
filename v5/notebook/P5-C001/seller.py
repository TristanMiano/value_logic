"""P5-C001. Fees chosen by a seller. Calculations for results 52-54."""
import numpy as np
from scipy.optimize import minimize_scalar, brentq
from scipy.integrate import quad


def payments():
    rng = np.random.default_rng(67626)
    for _ in range(512):
        a = np.exp(rng.uniform(-1.5, 2))
        c = (1+a)**(-1/a)
        v = rng.uniform(.49*c+.01, .5, size=5)
        assert c*max(v) < min(v)
        weights = rng.dirichlet(np.ones(5))
        m, h = weights@v, (weights@v**(-a))**(-1/a)
        prices = [c*m, c*h, c*v]
        def revenue(p):
            return p*(weights@np.maximum(1-(p/v)**a, 0))
        opt = minimize_scalar(lambda p: -revenue(p), bounds=(0, max(v)),
                              method='bounded', options={'xatol':1e-13})
        assert abs(prices[1]-opt.x) < 1e-7
        profits, surplus, volume = [], [], []
        for i, p in enumerate(prices):
            p = np.broadcast_to(p, v.shape)
            w = p/(v if i else m)
            accept = 1-w**a
            # Integrate each payoff over the buying region in original stake units.
            benefits = [quad(lambda x: a*x**(a-1)*(x*y-z), t, 1)[0]
                        for y, z, t in zip(v, p, w)]
            profits.append(weights@(p*accept))
            surplus.append(weights@benefits)
            volume.append(weights@accept)
        J = c*a/(1+a)*(m-h)
        assert np.max(abs(np.array(volume)-a/(1+a))) < 1e-10
        assert max(abs(profits[i]-profits[1]-J) for i in (0,2)) < 1e-10
        assert max(abs(surplus[1]-surplus[i]-J*(a+2)/(a+1)) for i in (0,2)) < 1e-9
        p = prices[1]
        pooled = quad(lambda x: a*x**(a-1)*(x*m-p), p/m, 1)[0]
        assert abs(surplus[1]-pooled-p*(1-(h/m)**a)/(1+a)**2) < 1e-9
    print("512 markets, optima, uptake, participation and welfare verified")


def curvature(m, spread):
    def f(x):
        return 1+(np.cos(2*np.pi*m*(x-.5))-np.cos(2*np.pi*(x-.5)))/(10*m)
    def sale(x):
        return quad(f, x, 1, epsabs=1e-13)[0]
    def surplus(x):
        return quad(lambda w:w*f(w), x, 1, epsabs=1e-13)[0]
    V = 1+spread*np.array([-1, 1])
    p = brentq(lambda u: sum(sale(u/v)-(u/v)*f(u/v) for v in V),
               .5*min(V), .5*max(V))
    W = sum(v*surplus(p/v) for v in V)/2-surplus(.5)
    J = .25-p*sum(sale(p/v) for v in V)/2
    return p, J, W, W/J


def learn():
    # Two types of values observed separately. The parameter limits do
    # not locate the two prices exactly. The same feedback stream is
    # shared by two experiments until they take different decisions.
    rng = np.random.default_rng(42423)
    value = np.array([.375,.625])[None,:,None]
    target = np.broadcast_to(value, (3, 2, 4096))
    perceived = target.copy()
    perceived[1:] += np.array([.025,-.025])[None,:,None]
    p = np.full_like(perceived, .25)
    regret = np.zeros_like(p)
    assert np.min(value) > .34 and np.max(value) < .66
    for t in range(1,4097):
        if t == 257:
            perceived[2] = value
        w = rng.random((1, 2, p.shape[2]))
        buy = (w*perceived>=p)
        regret += (p-value/2)**2/value
        p = np.clip(p+2*.66/(t+2)*(buy-.5), .17, .33)
        if t in (64,256,1024,4096):
            mse = ((2*p-value)**2).mean(1)
            avg = regret.mean(1)
            print(t, "price-inferred V RMSE", np.sqrt(mse.mean(1)).round(6),
                  "cum. regret", avg.mean(1).round(6), "SE",
                  (avg.std(1, ddof=1)/np.sqrt(p.shape[2])).round(6))
    # Check the asymptotic variance scale for the stable interior update.
    # A proposed tenfold inflation at T=4096 did not hold. The fixed bias
    # contributes .025^2 to the squared error and the sampling term is not zero.
    stationary = 4*.66**2/(4*.66/perceived[:, :, 0]-1)/t
    prediction = (stationary+(perceived[:, :, 0]-value.reshape(2))**2).mean(1)
    print("MSE divided by honest, measured", mse.mean(1)/mse.mean(1)[0],
          "variance approximation", prediction/prediction[0])
    assert np.allclose(mse.mean(1), prediction, rtol=.1, atol=0.)


if __name__ == "__main__":
    payments()
    for m in (1, 2, 5, 10):
        limit = .5-np.pi**2*(m*m-1)/(40*m)
        for spread in (.1,.03,.01,.001):
            r = curvature(m, spread)
            print(m, spread, "p J W ratio", np.round(r,10), "limit", round(limit, 6))
        assert abs(r[-1]-limit)<.002
    learn()
