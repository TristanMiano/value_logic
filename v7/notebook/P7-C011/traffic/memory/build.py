"""Variable measurements under the same truncation competition."""
from tell import *
A=[1,-1,0,3,-3]
ORIGIN2=128801
B2=40


def develop(a,folder):
    from breed import train
    from states import markets
    fields=markets()
    for p in fields.values():
        p.centered=1-a
    train(folder,B2,4,ORIGIN2,768,items=fields)


if __name__=='__main__':
    for a in A:
        develop(a,Path(sys.argv[1])/str(a))
