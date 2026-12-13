"""Exploratory comparisons supplementing the specified contrasts in T203."""
from teach_report import read, ci, np, Path


def select(data, forecast):
    i = forecast.argmax(-1)
    return np.take_along_axis(data,i[...,None],axis=-1)[...,0], i


if __name__ == '__main__':
    z = read(Path(__file__).with_name('teaching.npz'))
    y = z['reward'].mean(4)
    a = y[...,1,:7,0].mean(-1)
    s = z['skill'].mean(4)
    f = z['fitted'].mean(4)
    b = z['baselines'][...,1,:7,0].mean(-1)
    print("full", y[:,:,:,0,1,:7,3].mean())
    print("old",s[:,:,:,:,0].mean((0,1)).round(5))
    print("deep last less raw in game order", (a[:,:,2,0]-b[:,:,1]).mean(0))
    for v in (6,7,1,3,9):
        print(z['variants'][v],"first regret improvement and MSE improvement deep last",
              *[ci((y[:,:,2,v,1,:7,i]-y[:,:,2,0,1,:7,i]).mean((1,2))) for i in (1,2)])
    control = z['baseforecast']
    base,_ = select(b,control)
    print("using only direct features",base.mean())
    for i in range(4):
        for j in (1,8):
            menu = np.concatenate([b,a[:,:,i,:j]],axis=-1)
            forecast = np.concatenate([control,f[:,:,i,:j]],axis=-1)
            x,k = select(menu,forecast)
            print(z['methods'][i],j,'return',x.mean(),'gain',ci((x-base).mean(1)),
                  "using lessons by game",(k>=7).sum(0))
