"""Independent arithmetic and integral chain tests for referee B, Python 3.9+.
No imports from either the manuscript or its repository. Run python3 -B audit.py.
"""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations, permutations
from math import gcd
from sys import argv

def plus(*polys):
    v = [0] * max([len(a) for a in polys] + [1])
    for a in polys:
        for i, x in enumerate(a):
            v[i] += x
    while len(v) > 1 and v[-1] == 0:
        v.pop()
    return tuple(v)

def mul(*polys):
    ans = (1,)
    for a in polys:
        v = [0] * (len(a) + len(ans) - 1)
        for i, x in enumerate(a):
            for j, y in enumerate(ans):
                v[i + j] += x * y
        ans = plus(v)
    return ans

def mon(power, scalar=1):
    return (0,) * power + (scalar,)

def series(numer, denom, n):
    assert denom[0] == 1
    coeff = []
    for i in range(n + 1):
        z = numer[i] if i < len(numer) else 0
        coeff.append(z - sum(denom[k] * coeff[i-k] for k in range(1, min(i+1, len(denom)))))
    return tuple(coeff)

def det_Imx(B):
    n = len(B)
    ans = (0,)
    for p in permutations(range(n)):
        inv = sum(p[j] < p[i] for i,j in combinations(range(n), 2))
        ans = plus(ans, mul(((-1)**inv,), *((int(i == j), -B[i][j]) for i,j in enumerate(p))))
    return ans

def grid(n, snake=True):
    edges = []
    for j in range(n):
        rows = [2,1,0] if snake and j % 2 else [0,1,2]
        for a,r in enumerate(rows):
            v = 3*j + r
            if j:
                edges.append((v-3,v))
            if a:
                edges.append((3*j+rows[a-1],v))
    assert len(edges) == max(0,5*n-3)
    return edges

def match_poly(n):
    neighbors = defaultdict(list)
    for v,w in grid(n):
        neighbors[min(v,w)].append(max(v,w))
    @lru_cache(None)
    def rec(vertices):
        if not vertices:
            return (1,)
        least = vertices & -vertices
        v, rest = least.bit_length()-1, vertices ^ least
        return plus(rec(rest), *((0,) + rec(rest ^ (1<<w)) for w in neighbors[v] if (rest>>w)&1))
    return rec((1<<(3*n))-1)

def pc(x):
    return bin(x).count("1")

def division_and_transfer():
    def A(t,s):
        if t&s:
            return 0
        u = t|s
        return (-1)**(1+pc(t)) * (1 - int(u&3 == 0) - int(u&6 == 0))
    orbits = [[0],[1,4],[2],[3,6],[5],[7]]
    B = [[sum(A(O[0],s) for s in P) for P in orbits] for O in orbits]
    assert B == [[1,0,-1,-2,-1,-1],[0,1,1,1,0,0],[1,2,0,0,1,0],[-1,-1,0,0,0,0],[-1,0,-1,0,0,0],[1,0,0,0,0,0]]
    assert all(sum(A(t,s) for s in P) == B[i][j] for i,O in enumerate(orbits) for t in O for j,P in enumerate(orbits))
    L = mul((1,-1),(1,0,0,-1))
    D = (1,-2,0,-2,4,2,1)
    assert det_Imx(B) == D
    assert det_Imx([row[1:] for row in B[1:]]) == L
    print('B per-mask compression, determinant and principal minor verified')
    x = [1,0,0,0,0,0]
    unsigned = [(1,)]+[(0,)]*7
    a = []
    for n in range(41):
        poly = match_poly(n)
        assert unsigned[0] == poly
        signed = sum((-1)**(n+i) * z for i,z in enumerate(poly))
        assert signed == x[0]
        a.append(signed)
        if n == 16:
            assert x == [1369,-5739,-5151,1932,1371,1605]
        if n == 17:
            print('G_17 total and signed',sum(poly),signed)
            assert sum(poly) == 16841658983944 and signed == -320
        x = [sum(u*v for u,v in zip(row,x)) for row in B]
        unsigned = [plus(*(mul(unsigned[s],mon(pc(t)),(1,int(not ((s|t)&3))+int(not ((s|t)&6))))
                           for s in range(8) if not s&t)) for t in range(8)]
    assert tuple(a) == series(L,D,40)
    assert next(i for i,b in enumerate(a) if b<0) == 17
    print('n=0..40 vertex deletion and full column polynomial agree, a[0:18]',a[:18])
    P = mul(L,(1,0,1),(1,-2,1,0,3,-3,1,1,2))
    Q = mul(L,L,L,(1,-1,0,-1))
    R = mul(mon(10,2),(1,1,1,4,5,3,1))
    assert mul(P,D) == mul(L,plus(Q,R))
    # s = S/L, b = Bn/L, c = Cn/L
    S = (0,1,1)
    Bn = plus(S,(1,0,0,-1))
    Cn = mul(mon(1),S)
    assert series(S,L,100) == tuple((2*k+2)//3 for k in range(101))
    assert series(Bn,L,100) == tuple((2*k+2)//3+1 for k in range(101))
    assert series(Cn,L,100) == tuple(2*k//3 for k in range(101))
    assert P == plus(mul(L,L,plus(L,mul(mon(1),Bn)),(1,-1,0,-1)),
                     mul(mon(2,2),L,S,plus(mul(L,(1,0,1,1)),mul(mon(4),Bn))))
    assert R == mul(mon(7,2),S,Cn,plus(L,mul(mon(1,2),S)))
    assert series(P,plus(Q,R),40) == tuple(a)
    print('P, Q, R, specialization t=-1 verified')
    return P,Q,R

def series_checks(P,Q,R,through):
    rank = defaultdict(dict)
    pathcount = defaultdict(dict)
    numer,denom,ret = P,Q,(1,)
    for j in range(through//10+1):
        for n,m in enumerate(series(numer,denom,through)):
            assert (m>0) == (n>=10*j)
            if m:
                rank[n][n+j] = m
        assert rank[10*j][11*j] == 2**j
        if j:
            for n,m in enumerate(series(ret,mul(*([Q]*j)),through)):
                if m:
                    pathcount[n][n+j] = m
        numer,denom,ret = mul(numer,R),mul(denom,Q),mul(ret,R)
    def h(X,k):
        if X in 'AB': return 1, (2*k+2)//3+1
        if X in 'UJE': return 0,1
        if X == 'G': return 1,1
        return 0,0
    def transfers(X,k):
        s,c = (2*k+2)//3, (2*k)//3
        return {
            'J':[('A',0,0,1)],
            'A':[('A',k+1,1,1),('U',0,2,2*s)],
            'U':[('D',0,0,1),('U',0,1,1)],
            'D':[('E',0,2,1)],
            'E':[('G',0,0,1),('U',0,1,1)],
            'G':[('B',0,1,1),('C',0,2,1)],
            'B':[('B',k+1,1,1),('C',0,2,2*s)],
            'C':[('C',k+1,1,1),('J',0,2,c)]}[X]
    states = {('J',0,0):1}
    for n in range(through+1):
        res = Counter()
        returns = Counter()
        nxt = Counter()
        for (X,k,d),mult in states.items():
            deg,hn = h(X,k)
            if hn: res[d+deg] += mult * hn
            if n and X == 'J': returns[d] += mult
            for Y,l,shift,m in transfers(X,k):
                if m: nxt[Y,l,d+shift] += m*mult
        assert res == rank[n], (n,res,rank[n])
        assert returns == pathcount[n]
        states=nxt
        if n in (1,2,3,7,9,10,11,16,17,20):
            print('n',n,'size-graded ranks',dict(res),'sign',sum((-1)**(i-n)*z for i,z in res.items()))
    print('State recurrence and positive return counts agree through',through)
    return rank

def raw_counts():
    states=[[7],[3],[0,4,3,7],[5,6,7],[0,1,2,6,7]]
    for k in range(101):
        p,l,s=(2*k+1)//3,int(k%3==1),(2*k+2)//3
        states.append([0]*(p+1-l)+[2]*l+[3,6]*(p+1)+[5]*s+[7]*p)
        states.append([0,1,4]*(p+1-l)+[5]*l+[2]*s+[3,6]+[7]*(p+2))
        w = [1<<((k+1+i)%3) for i in range(k)]
        states.append(w+[u|v for u,v in zip(w,w[1:])]+[7] if k else [3,7])
    totals=sum(2**pc(((7^s)&(7^v))) for state in states for s in state for v in (0,3,6))
    print('Raw T-state counts', len(states),totals)
    assert (len(states),totals)==(308,288721)

def axpy(target,coeff,source):
    if not coeff: return
    for k,v in source.items():
        z = target.get(k,0) + coeff*v
        if z: target[k]=z
        else: target.pop(k,None)

def kseven():
    V = list(combinations(range(1,8),2))
    D = [ij for ij in combinations(V,2) if len(set(ij[0]+ij[1]))==4]
    triangles = [ijk for ijk in combinations(V,3) if len(set(ijk[0]+ijk[1]+ijk[2]))==6]
    # Projection away from a spanning tree identifies integral cycles with chord coordinates.
    components={v:v for v in V}
    tree, chords = [],[]
    for i,j in D:
        if components[i] == components[j]:
            chords.append((i,j))
        else:
            tree.append((i,j))
            a,b=components[i],components[j]
            components={v:a if c==b else c for v,c in components.items()}
    assert (len(V),len(D),len(triangles),len(tree),len(chords))==(21,105,105,20,85)
    def to_chords(row):
        return {k:row[e] for k,e in enumerate(chords) if e in row}
    rel=[to_chords({(j,k):1,(i,k):-1,(i,j):1}) for i,j,k in triangles]
    cycle={((1,2),(4,5)):1,((1,2),(5,6)):-1,((2,3),(4,5)):-1,((2,3),(5,6)):1}
    assert all(sum(x*(int(i==v)-int(j==v)) for (i,j),x in cycle.items())==0 for v in V)
    tracked=to_chords(cycle)
    active=set(range(len(chords)))
    while True:
        cand=[(len(r),a,k) for a,r in enumerate(rel) for k,x in r.items() if abs(x)==1]
        if not cand: break
        _,a,k=min(cand)
        pivot=rel.pop(a)
        eps=pivot[k]
        for r in rel+[tracked]:
            axpy(r,-eps*r.get(k,0),pivot)
        active.remove(k)
    assert len(active)==1
    last,=active
    g=gcd(*(r.get(last,0) for r in rel))
    print('K7 integral unit pivots',85-len(active),'residual gcd',g,'tracked cycle',tracked[last])
    assert g==3 and abs(tracked[last])==1

def nthree():
    G={tuple(sorted((1+(a%3)*3+a//3,1+(b%3)*3+b//3))) for a,b in grid(3)}
    edge=lambda x:divmod(x,10)
    known=[47,89,12,56]
    links={14:[89,56],23:[47,89,56,14],25:[47,89,14],36:[47,89,12,14,25],
           45:[89,12,23,36],58:[47,12,14,23,36],69:[47,12,14,23,25,45,58],
           78:[12,56,14,23,25,36,45,69]}
    compatible=lambda a,b: not set(edge(a)).intersection(edge(b))
    assert all(compatible(a,b) for a,b in combinations(known,2))
    for e,listed in links.items():
        found=[t for t in known if compatible(e,t)]
        assert found==listed, (e,found,listed)
        reached=set([found[0]])
        while True:
            extra={t for t in found if any(compatible(t,s) for s in reached)}
            if extra<=reached: break
            reached |= extra
        assert reached==set(found)
        known.append(e)
    assert set(map(edge,known))==G
    print('All eight n=3 link lists and connectedness verified')

def inequalities():
    for n in range(3,10000):
        assert 3*n//2-1<=2*n-3
    for ell in range(10,1000):
        m,h=3*ell//2,(3*ell+3)//2
        assert m>=ell+ell//10+2 and h<=2*ell and h<=m+2
        assert ell+(m-1)//2-m-2==(ell+3)//4-3>=0
        for r in range(6):
            a,c=ell+(r-1)//2,(m+r-1)//2-1
            assert ell+r+ell//10-1<=2*c+1
            assert h+r-1<=2*a+1
            assert a+c+2>=ell+r+(m-1)//2>=h+r
    print('Dimension inequalities spot-tested up to ell=999, r=0..5')

class Step:
    """A filtered chain complex stored by columns. The only operation
    removing cells is cancellation at a unit with identical active labels.
    """
    def __init__(self):
        self.d={0:{}}
        self.deg={0:0}
        self.mask={0:0}
        self.high=0

    def verify(self):
        for a,v in self.d.items():
            twice={}
            for b,z in v.items():
                assert z and self.deg[a]==self.deg[b]+1 and self.mask[b]&~self.mask[a]==0
                axpy(twice,z,self.d[b])
            assert not twice

    def append(self,edge,remaining):
        lift={}
        for a,mask in self.mask.items():
            if not (mask&edge):
                self.high+=1
                lift[a]=self.high
        for a,b in lift.items():
            self.d[b]={a:1,**{lift[k]:-z for k,z in self.d[a].items()}}
            self.deg[b]=self.deg[a]+1
            self.mask[b]=self.mask[a]|edge
        for a in self.mask: self.mask[a]&=remaining
        self.verify()
        self.cancel()
        self.verify()

    def cancel(self):
        up=defaultdict(set)
        for a,v in self.d.items():
            for b in v: up[b].add(a)
        # Local pivot search. Revisit a column whenever its entries change.
        candidates=list(self.d.keys())
        while candidates:
            a=candidates.pop()
            if a not in self.d: continue
            col=self.d[a]
            choices=[b for b,z in col.items() if abs(z)==1 and self.mask[a]==self.mask[b]]
            if not choices: continue
            b=min(choices,key=lambda b: (len(up[b]),b))
            eps=col[b]
            # Stable across Python versions. The optional mode reproduces
            # the set traversal in the referee's original version.
            for u in (list(up[b]) if '--native-order' in argv
                      else sorted(up[b], reverse=True)):
                if u==a: continue
                prior=self.d[u]
                oldkeys=set(prior)
                axpy(prior,-eps*prior[b],col)
                for k in oldkeys-prior.keys(): up[k].discard(u)
                for k in prior.keys()-oldkeys: up[k].add(u)
                candidates.append(u)
            for u in up[a]:
                del self.d[u][a]
            for u in (a,b):
                for k in self.d[u]: up[k].discard(u)
                del self.d[u],self.deg[u],self.mask[u]
                up.pop(u,None)
        assert all(self.mask[a]!=self.mask[b] or abs(z)!=1 for a,v in self.d.items() for b,z in v.items())

def independent_grid(n,snake,extra=()):
    edge_list=[(1<<i)|(1<<j) for i,j in grid(n,snake)+list(extra)]
    remaining=0
    ordered=[]
    for e in reversed(edge_list):
        ordered.append((e,remaining))
        remaining|=e
    chain=Step()
    high=1
    for e,remaining in reversed(ordered):
        chain.append(e,remaining)
        high=max(high,len(chain.d))
    counts = Counter(chain.deg.values())
    residual = {j: c for j, c in chain.d.items() if c}
    if residual:
        # A terminal unit-only reduction can leave a rank-one matrix
        # without a unit entry. Test every column against one nonzero
        # column by 2-by-2 minors and certify its single Smith divisor.
        # No labels remain. This branch is only for the attachment tests.
        assert extra and not any(chain.mask.values())
        a = min(residual)
        b = min(residual[a])
        pivot = residual[a][b]
        assert all(chain.deg[j] == chain.deg[a] for j in residual)
        for col in residual.values():
            assert all(pivot * col.get(i, 0) ==
                       col.get(b, 0) * residual[a].get(i, 0)
                       for i in col.keys() | residual[a].keys())
        assert gcd(*(z for col in residual.values() for z in col.values())) == 1
        counts[chain.deg[a]] -= 1
        counts[chain.deg[b]] -= 1
        print('Terminal rank-one block, Smith divisor 1, size',
              chain.deg[a], 'to', chain.deg[b])
    return +counts,high

if __name__=='__main__':
    P,Q,R=division_and_transfer()
    rank=series_checks(P,Q,R,150)
    raw_counts()
    kseven()
    nthree()
    inequalities()
    for n in range(1,13):
        counts,peak=independent_grid(n,True)
        assert rank[n]==counts
        print('Direct edge cancellation n=%d, peak after reduction %d, terminal integral ranks %s' % (n,peak,sorted(counts.items())))
    for n in (9,10,11,12):
        counts,peak=independent_grid(n,False)
        assert rank[n]==counts
        print('Different edge order n=%d, peak %d, terminal integral ranks %s' % (n,peak,sorted(counts.items())))
    for H,links,target,count in [
        ([],[(27,30),(28,30),(29,30)],11,2),
        ([(30,31),(31,32)],[(27,30),(27,32),(28,31),(29,30)],12,2),
        ([(30,31),(31,32),(30,32)],[(27,31),(28,31),(29,31)],12,4),
        ([(30,31),(31,32),(30,32)],[(27,30),(28,31),(29,32)],12,4),
    ]:
        counts,peak=independent_grid(10,True,links+H)
        print('G10 extension',H,links,'size ranks',sorted(counts.items()),'required lower bound',(target,count))
        assert counts[target]>=count
    print('All assertions passed')
