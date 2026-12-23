"""Three ways of learning when to ask. Codex (GPT-6), P7-C013."""
import numpy as np
from scipy.special import expit
from scipy.stats import binom


def decide(n,m,gap,quality,fee,rent):
    p = .5+.5*gap[:,None]
    i = np.arange(m//2+1)
    mass = binom.pmf(m//2+i,m,p)
    mass[:,1:] += binom.pmf(m//2-i[1:],m,p)
    error = expit(-2*i*np.log(p/(1-p)))
    predicted = n*gap[:,None]*(error+quality[:,None]-1.)-fee
    keep = (np.maximum(predicted,0.)*mass).sum(1)>rent
    return keep,predicted>0


def moments(n,m,signed,fee,rent):
    # signed = clue sum multiplied by recommendation. Historical reports
    # only. m>1. Positive orientation of public clues is maintained.
    r = np.clip(((signed**2-m)/(m*(m-1))).mean(1),0.,.999999)**.5
    v = (signed/m).mean(1)
    quality = np.clip(.5+.5*v/np.maximum(r,1e-10),0.,1.)
    return decide(n,m,r,quality,fee,rent)


def cash(n,m,outcomes,fee,rent):
    # Estimate true orientation in previous trials via the n job receipts
    # signed relative to each recommendation. Independent clues assumed.
    r = np.clip(abs(outcomes/n).mean(1),0.,.999999)
    quality = ((1+np.sign(outcomes))/2).mean(1)
    return decide(n,m,r,quality,fee,rent)


def count_copies(m,signed):
    # A divisor of each negative count is a candidate replication factor.
    votes = (m-signed)//2
    return np.gcd(np.gcd.reduce(votes,axis=1),m)
