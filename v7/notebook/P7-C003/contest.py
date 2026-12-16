"""Seat probabilities from finite mixtures, independent of the sampled simulator.
Codex (GPT-6), P7-C003. Use Fraction arguments for exact answers."""
from fractions import Fraction as F
from itertools import product
from math import factorial
from functools import lru_cache


def prob(x0,x1,y0,y1,noise):
    # X - Y + U with all three independent, uniform or degenerate
    shift=x0-y1-noise
    widths=[z for z in (x1-x0,y1-y0,2*noise) if z>0]
    n=len(widths)
    if n==0:
        return 1 if shift>0 else (0 if shift<0 else F(1,2))
    if shift>=0:
        return 1
    if shift+sum(widths)<=0:
        return 0
    v=0
    for bits in product([0,1],repeat=n):
        jump=-shift-sum(q*z for q,z in zip(bits,widths))
        if jump>0:
            v+=(-1)**sum(bits)*jump**n
    b=factorial(n)
    for w in widths:
        b*=w
    return 1-v/b


def personal(b):
    return [(0,0,F(1,2)),(-b,1,(1+b)/4),(b,1,(1-b)/4)]


def incoming(b):
    return [(0,F(1,2)),(1,(1+b)/4),(-1,(1-b)/4)]


def global_score(b,partner):
    return [(x0+y,x1+y,p*q) for x0,x1,p in personal(b)
            for y,q in incoming(partner)]


def duel_score(b):
    return [(0,0,F(1,2)),(-1-b,0,(1+b)/4),(1+b,2,(1-b)/4)]


def versus(left,right,eta=0):
    return sum(p*q*prob(x,y,z,w,eta) for x,y,p in left
               for z,w,q in right if p and q)


@lru_cache(maxsize=20000)
def pieces(mutant,incumbent,noise):
    duel=versus(duel_score(mutant),duel_score(incumbent),noise)
    base=global_score(incumbent,incumbent)
    linked=versus(global_score(mutant,mutant),base,noise)
    separate=versus(global_score(mutant,incumbent),base,noise)
    return duel,linked,separate


def rare(b,h,r,q,noise=0):
    duel,linked,separate=pieces(b,h,noise)
    half=F(1,2)
    return q*((1-r)*duel+r*half)+(1-q)*(r*linked+(1-r)*separate)-half


def linear(b,h,r,q):
    return (-(b*b-h*h)*(1-r*q)+2*(b-h)*(r-q))/32
