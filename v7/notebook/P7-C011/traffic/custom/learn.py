from pipeline import *


if __name__=='__main__':
    from breed import train
    from states import markets
    for a in CODES:
        options=markets()
        for s in options.values():
            s.centered=1.-a
        train(Path(sys.argv[1])/str(a),64,SIZE0,160601,768,items=options)
