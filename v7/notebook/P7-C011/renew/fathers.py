"""New judges for the voluntary restrictions experiment."""
from seniors import *
SEED=261001
TOTAL=128


def compress(src,out):
    f=sorted(src.glob('run*.npz'))
    assert len(f)==TOTAL
    stock=[np.load(i) for i in f]
    keys=np.concatenate([q['keys'] for q in stock])
    assert np.array_equal(keys,np.arange(TOTAL*SIZE2)+SEED)
    assert all(q['stage'][-1]==384 for q in stock)
    g=np.concatenate([q['weights'][-1] for q in stock],axis=1)
    out.mkdir(exist_ok=True,parents=True)
    np.savez_compressed(out/'families.npz',keys=keys,g=g)


if __name__=='__main__':
    from renew import run
    run(sys.argv[1],SEED,TOTAL,SIZE2,{k:roles()[k] for k in LABELS})
    compress(Path(sys.argv[1]),Path(sys.argv[2]))
