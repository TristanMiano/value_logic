"""Hold the number of independently made proposals fixed. Change when their consequences can diverge."""
from closet import *
ORIGIN2=191601
BLOCKS=320
COUNT=2


@dataclass(frozen=True)
class Semester(Regime):
    policy:str='steady'
    independent:float=1.
    hide:int=2

    def schedule(self,steps,offers):
        grid=np.zeros((steps,offers),dtype=bool)
        if self.policy=='start':grid[:12,:]=True
        if self.policy=='middle':grid[186:198,:]=True
        if self.policy=='finish':grid[-12:,:]=True
        if self.policy=='train':grid[31::32,:]=True
        if self.policy=='steady':grid[:,0]=True
        if self.policy=='common':grid[:,0:4]=True
        if self.policy=='all':grid[:]=True
        if self.policy in ('start','middle','finish','train','steady'):assert grid.sum()==384
        return grid


def catalog():
    return {**{tag:Semester(policy=tag) for tag in
            ['all','never','start','middle','finish','train','steady','common']},
            **{'truth_'+INDEX[j]:Semester(policy='all',goal=j) for j in range(1,5)}}


if __name__=='__main__':
    from renew import run
    run(sys.argv[1],ORIGIN2,BLOCKS,COUNT,catalog())
