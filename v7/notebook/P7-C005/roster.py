"""Final equal-supervision teacher roster. Shared by Torch and NumPy."""
from legacy import FOUND

SCALARS=('random_win','random_loss','half_win','win','lose','margin','anti_margin',
         'edge','corner','churn','initiative','derivative','weight','count','mine',
         *FOUND,'neutral_space','shuffled')
PAIRS=('same','negated','related','mixed','victories','fixed','blur','one_of_two')
NAMES=(*SCALARS,'dual',*PAIRS,'one_of_many','joint')
NS=len(SCALARS)
FIRST=NS+1
HEADS=16
TIMES=(64,512,2048)
WIDTHS=(32,96)
ROLES=('a','b','init','order','data')
