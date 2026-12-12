"""P5-C001. Exact tests of outcome payments on a binary correction."""
from fractions import Fraction as F
from math import comb


def check(d, stop):
    U = mu = r = F(1,2)
    s = F(3,4)
    low, high = mu-d, mu+d
    avg, seller, buyer, info, mass = [F(0)]*5
    private_client, public_client, pub_s, pub_b, dp = [F(0)]*5
    for k in range(stop+1):
        h = high**k * low**(stop-k)
        l = low**k * high**(stop-k)
        m = (low*l + high*h)/(l+h)
        w = comb(stop,k)*(l+h)/2
        var = (m-low)*(high-m)
        later = (low*low*l+high*high*h)/(low*l+high*h)
        fail = (low*l*high+high*h*low)/(l*high+h*low)
        inc = m*(later-m)**2+(1-m)*(fail-m)**2
        assert inc == var**2/(m*(1-m)) <= 4*d**4
        price = (U-r*(m-mu))/2
        take = 1-price/U
        avg += w*take
        seller += w*take*(price+r*(m-mu))
        buyer += w*take*(s*m-r*(m-mu))
        info += w*(m-mu)**2
        private_client += w*(m*(take-take**2/2)-price*take)
        if d <= F(1, 8):
            fee = (m-r*(m-mu))/2
            Q = 1-fee/m
            dp += w*(m-mu)**2/m
            pub_s += w*Q*(fee+r*(m-mu))
            pub_b += w*Q*(s*m-r*(m-mu))
            public_client += w*(m*(Q-Q**2/2)-fee*Q)
        mass += w
    assert mass == 1 and avg == F(1,2) and info <= 4*d**4*stop
    assert seller-U/4 == r*r*info/(4*U)
    assert buyer-s*mu/2 == (s-r)*r*info/(2*U)
    if stop:
        assert private_client > U/8
    if d <= F(1, 8):
        assert public_client-U/8 == r*r*dp/8
        assert pub_s-U/4 == r*r*dp/4
        assert pub_b-s*mu/2 == -r*r*dp/2
    if stop == 1 and d == F(1,8):
        assert pub_s-U/4 == F(1,8160) and public_client-U/8 == F(1,16320)
        assert seller-U/4 == buyer-s*mu/2 == F(1,8192)
        good, bad = F(17,32), F(15,32)
        price_g, price_b = F(31,128), F(33,128)
        rev = lambda p, perceived: (p+r*(bad-mu))*(1-p/perceived)
        print("Bad signal when interpreted, honest and imitation",
              rev(price_b, bad), rev(price_g, good))
        assert rev(price_g,good) > rev(price_b,bad)


if __name__ == "__main__":
    for gap in (F(1,128), F(1,8), F(3,10), F(49,100)):
        for size in range(65):
            check(gap, size)
    print("260 exact horizons and spreads checked")
