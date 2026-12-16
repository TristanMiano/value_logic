"""Independent checks of the rating and offer calculations."""
import numpy as np
from reporters import init, predict, weights, update, data, Y, BOOK
from reporter_market import offers

assert np.array_equal(BOOK, [
    [-1,-1,-1,-1],
    [ 1, 1,-1,-1],
    [ 1,-1, 1,-1],
    [ 1, 1, 1,-1],
    [ 1, 1, 1, 1]])
for width in (0,4,16):
    x = data("surgery")
    m = init((8327,8328),width)
    test = np.random.default_rng(837)
    m = tuple(v+test.standard_normal(size=v.shape)*.1 for v in m)
    p,l,eta = weights(.73),.02,.08
    d = tuple(test.standard_normal(size=v.shape) for v in m)
    def loss(scale):
        pert = tuple(v+scale*u for v,u in zip(m,d))
        delta = predict(pert,x)-.30*Y
        return .5*((delta**2*p).sum()+l*sum((v**2).sum() for v in pert))
    gradient = (loss(1e-6)-loss(-1e-6))/2e-6
    next_m = tuple(a.copy() for a in m)
    update(next_m,x,p,l,eta)
    product = sum(np.sum((v-u)*h) for v,u,h in zip(m,next_m,d))/eta
    assert abs(gradient-product) < 1e-8
# Values known by construction. Isolate a reliable outcome benefit
# and then a pure, private premium.
a = np.tile(.30*Y.reshape(1,2,5,2),(4,1,1,1))
for z in (0,.01,.05,.25,1):
    stats = offers(a,"risk",z,90)
    assert np.array_equal(stats["buy"],stats["belief"])
    assert np.all(stats["exact"] == (.6*z>.10))
a[:,:,1] += .15
b = offers(a,"risk",0.,91)
assert np.allclose(b["bid"],.15) and np.allclose(b["outside_gain"],-.10)
assert np.allclose(b["private_gain"],.05) and np.allclose(b["blind"],0)
assert np.all(offers(a,"reversal",0.,92)["buy"]==0)
print("Reporter tests, gradients and ticket-price controls passed.")
