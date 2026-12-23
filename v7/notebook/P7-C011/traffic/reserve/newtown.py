from states import *

FURTHER=list(product([.24,.36,.48],[4.75,6.5,9.25],[-1.,1.],[.2,1.]))
STARTING=131201


if __name__=='__main__':
    from breed import train
    items={f'm{j:02d}':Market(weight=L,beta=b,link=e*a) for j,(L,b,e,a) in enumerate(FURTHER)}
    train(sys.argv[1],32,4,STARTING,768,items=items)
