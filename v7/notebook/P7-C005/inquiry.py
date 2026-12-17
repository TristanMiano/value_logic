"""Choose new trials by their ability to expose a limitation of a current judge."""
from school import columns
import random


def exposed(m):
    # Compare an extended history to the representative of the predicted state.
    # They already agree on all bought questions by construction.
    edges=[]
    words=set(m.words)
    for i,w in enumerate(m.words):
        for a,j in enumerate(m.go[i]):
            z=w+bytes([a])
            if z not in words:
                edges.append((z,m.words[j]))
    return edges


def learn(letters,ask,criterion,limit,seed,sample=64):
    """Propose one-letter elaborations of the questions we already ask.
    Inspect a sample of disagreements. The fixed sample can miss rare cases.
    """
    alphabet=[bytes([a]) for a in range(letters)]
    tails=[b'']
    rng=random.Random(seed)
    for step in range(limit+1):
        m=columns(letters,tails,ask)
        yield m,ask.cost,ask.length,step,tuple(tails)
        if step==limit:
            break
        edges=exposed(m)
        if sample and sample<len(edges):
            edges=rng.sample(edges,sample)
        options=[x+t for t in tails for x in alphabet if x+t not in tails]
        active=[]
        rng.shuffle(options)
        if criterion=='guess':
            if not options:
                break
            tails.append(options[0])
            continue
        for t in options:
            hits=0
            for u,v in edges:
                distinct=ask(u+t)!=ask(v+t)
                hits+=distinct
                if distinct and criterion=='first':
                    break
            if hits:
                active.append((t,hits))
                if criterion=='first':
                    break
        if not active:
            break
        tails.append(max(active,key=lambda t:t[1])[0])


def extend(letters,ask,limit,seed,all_letters=False):
    """Choose a first discriminating direction using only the empty bill.
    Repeat every useful one-event change. No meaning is attached to a letter.
    """
    chosen=[bytes([x]) for x in range(letters) if ask(bytes([x]))!=ask(b'')]
    random.Random(seed).shuffle(chosen)
    tails=[b'']
    for step in range(limit+1):
        if step:
            tails.extend(x*step for x in (chosen if all_letters else chosen[:1]))
        m=columns(letters,tails,ask)
        yield m,ask.cost,ask.length,step,tuple(tails)
