"""Enumerate paired percentile bootstrap bounds from binary marginals."""
def interval(n, wins, losses):
    if n <= 0 or min(wins, losses) < 0 or wins + losses > n:
        raise ValueError("invalid counts")
    p = (losses/n, 1-(wins+losses)/n, wins/n)
    a = [1.]
    for _ in range(n):
        b = [0.] * (len(a)+2)
        for j, x in enumerate(a):
            for k, y in enumerate(p):
                b[j+k] += x*y
        a = b
    def quantile(t):
        c = 0.
        for i,x in enumerate(a):
            c += x
            if c >= t-1e-12:
                return (i-n)*100/n
        raise ArithmeticError("CDF did not reach quantile")
    return quantile(.025), quantile(.975)

def bounds(n, routed, fixed):
    if not 0 <= routed <= n or not 0 <= fixed <= n:
        raise ValueError("invalid marginals")
    return [(routed-b, fixed-b, interval(n,routed-b,fixed-b))
            for b in range(max(0,routed+fixed-n),min(routed,fixed)+1)]

if __name__ == "__main__":
    for name,n,r,f in [("UR trained",100,75,74),("UR rules",100,73,74),
                       ("SR KNN",100,75,74),("Jiuwen",100,79,74)]:
        rows = bounds(n,r,f)
        passed = [w+l for w,l,ci in rows if ci[0]>=-3]
        print(name,len(rows),len(passed),max(passed,default=None))
    print("Jev",interval(74,9,3))
    assert interval(74,9,3)==(0,13*100/74)
    assert sum(ci[0]>=-3 for _,_,ci in bounds(100,75,74))==3
