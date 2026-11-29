"""Signed recursive valuations: filing, tenure and the judge's own maximizing update."""
from fractions import Fraction as F
from itertools import product


def matrix_mul(a,b):
    return tuple(tuple(sum(a[i][k]*b[k][j] for k in range(2)) for j in range(2)) for i in range(2))


def power(a,n):
    result = ((1,0),(0,1))
    for _ in range(n):
        result = matrix_mul(a,result)
    return result


def scale_norm(a,h):
    return max(sum(abs(x)*w for x,w in zip(row,h))/h[i] for i,row in enumerate(a))


def next_state(point,local):
    x,y = point
    return (local+abs(x)-y/2,x)


def box(radius):
    return [(x*radius,y*radius) for x,y in ((-1,-1),(1,-1),(1,1),(-1,1))]


def push(boundary, local):
    """The image boundary is a polygon: split each edge on the sign-change line."""
    vertices = []
    for u,v in zip(boundary,boundary[1:]+boundary[:1]):
        vertices.append(u)
        if u[0]*v[0] < 0:
            fraction = -u[0]/(v[0]-u[0])
            vertices.append((F(0),u[1]+fraction*(v[1]-u[1])))
    return [next_state(p,local) for p in vertices]


def max_radius(boundary,center=F(0)):
    return max(abs(z-center) for pair in boundary for z in pair)


def main():
    A = ((F(1),F(-1,2)),(F(1),F(0)))
    B = ((F(-1),F(-1,2)),(F(1),F(0)))
    for mat in (A,B):
        assert power(mat,4)==((F(-1,4),0),(0,F(-1,4)))
        print("absolute weighted norms block 3--6", [scale_norm(power(mat,n),(1,2)) for n in range(3,7)])
    for d in (1,2):
        m = matrix_mul(power(B,d),power(A,d))
        print("opposite tenures",d,"trace and determinant",m[0][0]+m[1][1],m[0][0]*m[1][1]-m[0][1]*m[1][0])
    perimeter = box(F(1))
    radii = []
    for _ in range(5):
        perimeter = push(perimeter,F(0))
        radii.append(max_radius(perimeter))
    print("zero-return, exact radii through five",radii)
    assert radii[-1] == F(1,2)
    C = sum(F(3,2)**j for j in range(5))
    assert 2*C < 28
    for local,fixed,cap in [(1,F(2),14),(-1,F(-2,5),24)]:
        perimeter = box(F(28))
        for _ in range(cap):
            perimeter = push(perimeter,F(local))
        radius = max_radius(perimeter,fixed)
        print("local return, image after steps, vertices, distance to fixed value",local,cap,len(perimeter),radius)
        assert radius < abs(fixed)/2
    for cycle in [(F(1),F(-1)),(F(17,25),F(-13,5),F(69,25),F(39,25))]:
        monodromy = ((1,0),(0,1))
        for i,value in enumerate(cycle):
            rate = F(-5,2) if i%2==0 else F(1,2)
            assert next_state((value,cycle[i-1]),rate)[0] == cycle[(i+1)%len(cycle)]
            monodromy = matrix_mul(A if value>0 else B,monodromy)
        print("periodic orbit, return matrix",cycle,monodromy)
    M = ((F(3,5),F(3,5)),(F(-3,5),F(3,5)))
    for d in (1,10,25,50):
        net = sum(power(M,d)[0])
        total = F(6,5)**d
        positive,negative = (total+net)/2,(total-net)/2
        assert positive-negative==net and positive+negative==total
        print("depth, net signed, all positive, all negative magnitudes, width at 99% custody",
              d,*[float(x) for x in (net,positive,negative,total/100)])
        if d<=10:
            paths = []
            for path in product((0,1),repeat=d):
                value = F(1)
                source = 0
                for target in path:
                    value *= M[source][target]
                    source = target
                paths.append(value)
            assert sum(max(0,x) for x in paths)==positive


if __name__ == "__main__":
    main()
