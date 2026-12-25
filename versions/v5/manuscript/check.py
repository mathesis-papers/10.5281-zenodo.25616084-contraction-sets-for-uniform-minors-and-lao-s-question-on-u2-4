"""Exhaustive tests of the matching criteria. Python 3.9+."""
from itertools import product

def subsets(s):
    t = s
    while t:
        yield t
        t = (t-1) & s
    yield 0

def bits(s):
    while s:
        yield s & -s
        s &= s-1

def size(s):
    return bin(s).count("1")

def data(rows):
    # Recursively assign unused right vertices or skip a left vertex.
    def rank(s, used=0):
        if not s:
            return 0
        a = s & -s
        return max([rank(s-a,used)] + [1+rank(s-a,used+b) for b in bits(rows[a.bit_length()-1] & ~used)])
    def nb(s):
        union=0
        for a in bits(s):
            union |= rows[a.bit_length()-1]
        return union
    return [(rank(s),nb(s)) for s in range(1<<len(rows))]

def witnesses_for(d, outside, x, r, parts):
    # The same c must work for every r-subset of x.
    return [c for c in outside if size(d[c|x][1]) == size(c)+r and
            all(d[c|p][0] == size(c)+r for p in parts)]

def nonunique_witnesses():
    d = data([0b111]*6)
    x, u, v = 15, 16, 32
    pairs = [p for p in subsets(x) if size(p) == 2]
    assert len(pairs) == 6
    assert set(witnesses_for(d, subsets(u|v), x, 2, pairs)) == {u,v}
    assert d[x][0] == 3 and d[u|v|x][0]-d[u|v][0] == 1
    print("K6,3 witnesses for {1,2,3,4} are {5} and {6}")

def minors(l,m,focus=False):
    count=positive=0
    e=(1<<l)-1
    for rows in product(range(1<<m),repeat=l):
        d=data(rows)
        for x in range(1,e+1):
            if focus and size(x)!=4:
                continue
            sub=list(subsets(x))
            outside=list(subsets(e-x))
            for r in ([2] if focus else range(size(x))):
                direct=any(all(d[k|j][0]-d[k][0]==min(r,size(j)) for j in sub) for k in outside)
                pairs=[p for p in sub if size(p)==r]
                witnesses=witnesses_for(d, outside, x, r, pairs)
                assert direct==bool(witnesses)
                for c in witnesses:
                    assert all(d[c|j][0]-d[c][0]==min(r,size(j)) for j in sub)
                    for b in witnesses:
                        if d[c|b|pairs[0]][0]==size(c|b)+r:
                            assert (b&c) in witnesses
                count+=1
                positive+=direct
    print(l,m,count,positive)

def deletions(l,m):
    e=(1<<l)-1
    count=positive=0
    D={g:data(g) for g in product(range(1<<m),repeat=l)}
    for g,dg in D.items():
        for h in product(*(subsets(a) for a in g)):
            dh=D[h]
            equal=all(a[0]==b[0] for a,b in zip(dh,dg))
            test=True
            for b in bits((1<<m)-1):
                s=sum(1<<i for i in range(l) if not (h[i]&b))
                for a in bits(s):
                    if g[a.bit_length()-1]&b and dh[s][0]==dh[s-a][0]:
                        test=False
            assert test==equal
            count+=1
            positive+=equal
    print("deletions",l,m,count,positive)

def contraction_tests(l,m):
    count=equal=tight=0
    e=(1<<l)-1
    for rows in product(range(1<<m),repeat=l):
        d=data(rows)
        for x in range(e+1):
            for k in subsets(e-x):
                if d[k][0]!=size(k):
                    continue
                count+=1
                s=k|x
                cyclic=sum(i for i in bits(s) if d[s-i][0]==d[s][0])
                core=cyclic&k
                y=cyclic&x
                r=d[k|y][0]-size(k)
                # Choose a maximum matching by deleting redundant vertices.
                left=s
                for i in bits(x):
                    if d[left-i][0]==d[left][0]:
                        left-=i
                mates={}
                available=(1<<m)-1
                def assign(t,a):
                    if not t:
                        return True
                    i=t&-t
                    for j in bits(a&rows[i.bit_length()-1]):
                        if assign(t-i,a-j):
                            mates[j]=i
                            return True
                    return False
                assert assign(left,available)
                seen=s-left
                while True:
                    nxt=seen
                    for j in bits(d[seen][1]):
                        nxt|=mates[j]
                    if nxt==seen:
                        break
                    seen=nxt
                assert seen==cyclic and size(d[seen][1])==size(core)+r
                assert (s-left) & ~y == 0
                family=set()
                for c in subsets(k):
                    same=all(d[c|j][0]-size(c)==d[k|j][0]-size(k) for j in subsets(x))
                    assert same==(c&core==core)
                    equal+=same
                    closed=all(j in mates and mates[j]&(c|y) for j in bits(d[c|y][1]))
                    assert closed==(size(d[c|y][1])==size(c)+r)
                    if closed:
                        assert same
                        family.add(c)
                assert core in family
                assert all((a|b) in family and (a&b) in family for a in family for b in family)
                tight+=len(family)
    print("contractions",l,m,count,equal,tight)

if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Run Python with assertions enabled.")
    for l in range(1,5):
        for m in range(4):
            minors(l,m)
    minors(5,3,True)
    nonunique_witnesses()
    deletions(4,3)
    for m in range(4):
        contraction_tests(4,m)
