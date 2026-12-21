"""Independent exact checks of Proposition 209. P7-C009."""
from sympy import Matrix, Rational as F, ones


def estimate(m, g, u, d):
    # Each sign has probability (1 + sign*k*g)/2 conditional on the case.
    design = []
    responses = []
    weight = []
    for i in range(len(u)):
        for sign in (1,-1):
            p = (1 + sign*F(4,5)*g[i])/2
            design.append(list(m.row(i))+[sign])
            weight.append(p)
            responses.append(u[i]+d[i]*sign)
    x = Matrix(design)
    wx = x.multiply_elementwise(Matrix(weight)*ones(1,x.cols))
    return ((wx.T*x).inv() * wx.T * Matrix(responses))[-1]


def run():
    c = ones(4,1)
    g = Matrix([1,1,0,0])
    case = Matrix([0,0,0,1])
    h = c-c/2
    pg = (c-case)*F(2,3)
    for sign in [-1,1]:
        u = h + sign*F(3,100)*(g-pg)
        d = sign*Matrix([0,0,51,-67])/1000
        v = sum(d)/4
        for name,m in [('blind',c),('fourth',c.row_join(case)),('aware',c.row_join(g))]:
            p = m*(m.T*m).inv()*m.T
            first = estimate(m,g,u,d)
            second = estimate(m,c-g,u,d)
            if name=='fourth':
                assert first==second==0
            else:
                assert first+second==2*v
            print(name,first,second,estimate(m,h,u,d),v)
            assert estimate(m,h,u,d)==v
            y = []
            for bias in [F(1,3),F(2,3),1]:
                schedule = h+bias*(g-h)
                q = p*schedule
                y.append((1-F(16,25)*q.dot(q)/4)*estimate(m,schedule,u,d))
            assert (3*y[0]-3*y[1]+y[2])/(1-F(4,25))==v


if __name__=='__main__':
    run()
