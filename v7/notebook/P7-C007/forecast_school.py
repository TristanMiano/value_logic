"""C007 plan 12. Block-level simultaneous forecasts. No filtering by competence."""
import numpy as np

TARGET = 64
SIZES = (12,16)
FORMS = ('clear','straight','usual')
PRIMARY = 'clear'
WIDTHS = (32,64)


def tests(n,series):
    """series(style,topic,width,step,measure) -> 80 block summaries."""
    def x(key,name,style=PRIMARY,width=TARGET,step=2048):
        return series(style,key,width,step,name)
    def school(key,g,base='turn',prefix='',style=PRIMARY,step=2048):
        return x(base,prefix+g,style,step=step)-x(key,prefix+g,style,step=step)
    def both(key,style=PRIMARY):
        return .5*(x(key,'own',style)+x(key,'reverse',style))
    out = [
        ('respond',x('turn','switch'),'>',.55),
        ('linear',x('turn','switch','straight'),'<',.001),
        ('skill',both('turn'),'>',.45),
        ('gap',both('turn')-both('turn','straight'),'>',.075),
        ('heads',both('turn')-both('dual'),'>',-.03),
        ('know',x('turn','neutral'),'>',.54),
        ('interpret',x('turn','signed'),'>',.43),
        ('clock',x('turn','tomorrow'),'>',.46),
        ('sham',x('turn','neutral')-x('static','neutral'),'>',.45),
        ('control',x('turn','neutral')-x('unskilled','neutral'),'>',.45),
        ('publicly',x('unsettled','neutral')-x('turn','neutral'),'>',0.),
        ('use',school('win','expert'),'>',.035),
        ('negative',school('static','expert'),'>',.035),
        ('mute',school('coin','expert'),'>',.005),
        ('better_play',school('partial','expert'),'>',.015),
        ('switchlaw',school('unskilled','expert'),'>',.09),
        ('edge',school('turn','expert','dual'),'>',.01),
        ('near',school('turn','expert','dual',prefix='home_'),'>',0.),
        ('wide',school('turn','expert','dual',prefix='far_'),'>',0.),
        ('independent',school('shuffled','expert'),'>',.1),
        ('relu',x('turn','expert')-x('turn','expert','usual'),'>',.07),
        ('linear_gain',x('turn','expert')-x('turn','expert','straight'),'>',0.),
        ('late',school('turn','wait','count'),'>',.01),
        ('sign',school('count','random'),'>',.06),
        ('specialist',school('turn','price','delay'),'>',.005),
        ('certainty',school('turn','expert','noisy'),'>',0.),
        ('certainty_cost',school('noisy','random'),'>',0.),
        ('affine',school('turn','expert','affine'),'>',-.02),
        ('tactic',school('tactic','expert'),'>',0.),
        ('dual_pay',school('tactic','expert','dual'),'>',.01),
        ('deeper',school('win','expert',prefix='home_'),'>',.03),
        ('future',school('win','expert',prefix='far_'),'>',.02),
        ('new_data',x('turn','adapt_expert')-x('turn','far_expert'),'>',0.)]
    return [(f'{n}_{label}',s,d,k) for label,s,d,k in out]
