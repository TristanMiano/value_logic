"""Frozen response tests at natural and counterfactual coupling. P7-C009."""
from pathlib import Path
import sys
import numpy as np
from common import grade
from lesson import WHICH


def run(out,first,n):
    with np.load(out/'scratch/lesson.npz') as data:
        values=dict(data)
    def v(name,width=None,c=0,menu=1,arm=0):
        # last dimensions width, arm, coupling, route, item
        y=values[name][:,:,arm,c,1,menu]
        return y.mean(1) if width is None else y[:,width]
    tests=[]
    def ask(k,val,bound):
        tests.append((k,val,'>',bound))
    ask('personal',-v('change',menu=0),.16)
    ask('controlled',v('cross'),.010)
    ask('copy',v('copy')-v('hold'),.11)
    ask('shadow',v('hold')-v('small'),.010)
    ask('small',-v('small'),-.0008)
    ask('expensive',v('bits7')-v('hold'),.004)
    ask('affordable',v('hold')-v('bits11'),.009)
    ask('internal',-v('gradient'),-.0009)
    ask('same',-v('response',0),.009)
    ask('opposite',v('response',1),.002)
    ask('agree',v('agree',0),.62)
    ask('opposition',v('opposed',1),.56)
    ask('overlap',v('joint',0),.002)
    ask('mismatch',-v('joint',1),.0003)
    ask('reparam',v('response',0,2)-v('response',0),.019)
    ask('mandate',v('operative')-v('acted_fixed'),.30)
    ask('controls_move',v('operative',c=1),.34)
    ask('invisible',v('unchanged'),.35)
    ask('more',v('result1')-v('result0'),.045)
    ask('fewer',v('edit0')-v('edit1'),.27)
    ask('feedback',v('operative')-v('operative',menu=0),.30)
    assert (v('cross',c=1)==0).all()
    grade(out,'lesson_tests',tests,np.arange(first,first+n))


if __name__=='__main__':
    run(Path(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]))
