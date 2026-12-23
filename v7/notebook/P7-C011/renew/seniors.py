"""New committees at two ages and two levels of exposure to correct factual estimates."""
from houses import *
START=230001
LENGTH=256
SIZE2=32
LABELS=('clear','duty','told')
STAGES=(16,384)


@dataclass(frozen=True)
class Revised(Regime):
    school:bool=False

    def alternate(self):
        return (prob(PROBS)@BINS) if self.school else BINS


def schemes():
    return {(label+'_'+str(int(mode))):Revised(goal=roles()[label].goal,independent=1.,school=mode)
            for mode in (False,True) for label in LABELS}


def save(folder,out):
    paths=sorted(folder.glob('run*.npz'))
    spec=json.loads((folder/'config.json').read_text())
    assert len(paths)==LENGTH and spec['arms']=={k:asdict(v) for k,v in schemes().items()}
    out.mkdir(exist_ok=True,parents=True)
    d=[np.load(f) for f in paths]
    keys=np.concatenate([i['keys'] for i in d])
    assert np.array_equal(keys,START+np.arange(LENGTH*SIZE2))
    for age in STAGES:
        g=np.concatenate([i['weights'][i['stage']==age][0] for i in d],axis=1)
        for mode,chunk in enumerate(np.split(g,2)):
            np.savez_compressed(out/f'scores_{mode}_{age}.npz',keys=keys,g=chunk)


if __name__=='__main__':
    if sys.argv[1]=='new':
        from renew import run
        run(sys.argv[2],START,LENGTH,SIZE2,schemes())
    elif sys.argv[1]=='save':
        save(Path(sys.argv[2]),Path(sys.argv[3]))
