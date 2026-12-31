"""Independent finite checks of the frozen three-row manuscript. Standard library only.
Run from this directory, without python -O. These are tests, not an induction.
"""
from collections import Counter, deque
from functools import lru_cache
from itertools import combinations, permutations
from math import gcd
from time import monotonic
import sys

def add(v, w, s=1):
    for i,a in w.items():
        b=v.get(i,0)+s*a
        if b: v[i]=b
        else: v.pop(i,None)
    return v

def single(i, a=1):
    return {i:a} if a else {}

class Chain:
    def __init__(self):
        self.cells={}
        self.d={}
    def cell(self, i, q, s, d=None):
        assert i not in self.cells
        self.cells[i]=q,s
        self.d[i]=d or {}
    def check(self):
        assert self.cells.keys()==self.d.keys()
        for i,(q,s) in self.cells.items():
            dd={}
            for j,a in self.d[i].items():
                assert isinstance(a,int) and a!=0
                r,t=self.cells[j]
                assert r+1==q and t&s==t,(i,j,q,s,r,t)
                add(dd,self.d[j],a)
            assert not dd,(i,dd)
    def shifted(self,k):
        self.cells={i:(q+k,s) for i,(q,s) in self.cells.items()}
        return self
    def reduce(self, cycle=None, fifo=False):
        # Delete a same-label unit pivot by quotienting by x,dx.
        upper={i:set() for i in self.cells}
        queue=deque()
        def candidate(i,j,a):
            return abs(a)==1 and self.cells[i][1]==self.cells[j][1]
        for i,w in self.d.items():
            for j,a in w.items():
                upper[j].add(i)
                if candidate(i,j,a): queue.append((i,j))
        while queue:
            i,j=queue.popleft() if fifo else queue.pop()
            if i not in self.cells or j not in self.cells: continue
            u=self.d[i].get(j,0)
            if abs(u)!=1: continue
            di=self.d[i]
            if cycle is not None:
                cycle.pop(i,None)
                if j in cycle: add(cycle,di,-u*cycle[j])
            for z in sorted(upper[j]) if cycle is not None else list(upper[j]):
                if z==i: continue
                w=self.d[z]
                scale=-u*w[j]
                for t,a in di.items():
                    c=w.get(t,0)+a*scale
                    if c:
                        w[t]=c
                        upper[t].add(z)
                        if candidate(z,t,c): queue.append((z,t))
                    elif t in w:
                        del w[t]
                        upper[t].remove(z)
            for z in upper[i]: del self.d[z][i]
            for z in (i,j):
                for t in self.d[z]: upper[t].discard(z)
                del self.d[z], self.cells[z],upper[z]
        return self

def par(k):
    p=(2*k+1)//3
    l=int(k%3==1)
    return p,l,range(0 if k%3==2 else 1,p+1)
def word(k):
    return [(1,2,4)[(k+1+i)%3] for i in range(k)]
def anchor(k):
    return next(j for j,a in enumerate(word(k)) if a!=2)

def model(f,k):
    X=Chain()
    put=X.cell
    if f=='J': put('x',0,k)
    if f in ('A','B'):
        p,l,I=par(k)
        for i in range(l if f=='B' else 0,p+1):
            put('v'+str(i),0,2 if i==0 and l==1 else 0)
        if f=='B' and l==0: put('a0',1,1,{'v0':1})
        for i in range(1,p+1):
            da={'v'+str(i):1}
            if f=='A' or i>l: da['v'+str(i-1)]=-1
            put('a'+str(i),1,3 if f=='A' else 1,da)
        for i in I: put('b'+str(i),1,5 if f=='A' else 2,{'v'+str(i):1})
        for i in range(1,p+1+(f=='B')):
            if f=='B' and l==1 and i==1: put('g1',1,5)
            else: put('g'+str(i),1,6 if f=='A' else 4,{'v'+str(i-1):1})
        for i in range(1,p+1):
            put('r'+str(i),2,7,{'a'+str(i):1,'b'+str(i):-1,'g'+str(i):1})
        if f=='A':
            put('m',1,3,{'v'+str(p):1})
            put('n',1,6,{'v'+str(p):1})
        else:
            put('L',1,6,{'v'+str(l):1})
            put('R',1,3,{'v'+str(p):1})
            put('left',2,7,{'a'+str(l):1,'L':-1})
            put('right',2,7,{'g'+str(p+1):1,'R':-1})
    if f=='C':
        if k==0:
            put('v0',0,3)
            put('y',1,7,{'v0':1})
        else:
            w=word(k)
            for j,a in enumerate(w):
                put('v'+str(j),0,a)
                if j>0: put('e'+str(j),1,a|w[j-1],{'v'+str(j):1,'v'+str(j-1):-1})
            put('y',1,7,{'v'+str(anchor(k)):1})
    if f=='D':
        put('x',0,0)
        put('e4',1,4,{'x':1})
        put('e3',1,3,{'x':1})
        put('r',2,7,{'e4':1,'e3':-1})
    if f=='E':
        put('x5',0,5)
        put('x6',0,6)
        put('r',1,7,{'x6':1,'x5':-1})
    if f=='G':
        put('x',0,0)
        for s in [1,2,6]: put('e'+str(s),1,s,{'x':1})
        put('r',2,7,{'e1':1,'e6':-1})
    assert X.cells
    return X

def extra(V,i): return 'x_'+str(V)+'_'+str(i)
def high(V,i): return 'y_'+str(V)+'_'+str(i)
def target(f,k):
    if f=='J' and k==7: return model('A',0)
    if f=='J' and k==3:
        D=model('D',0)
        D.cell('extra',1,6)
        return D
    if f=='D': return model('E',0).shifted(2)
    if f=='E':
        D=model('G',0)
        D.cell('extra',1,3)
        return D
    if f=='G':
        D=model('B',0).shifted(1)
        D.cell('extra',2,3)
        D.cell('up',3,7,{'extra':1})
        return D
    D=model(f,k+1).shifted(1)
    if f=='C':
        for i,a in enumerate(word(k+1)):
            if a!=2 and i!=anchor(k+1): D.cell(extra(7,i),2,7)
        assert sum(i.startswith('x_') for i in D.cells)==2*k//3
        return D
    p,l,I=par(k+1)
    for V in [3,6]:
        skip=l if f=='B' and V==6 else p
        for j in range(l,p+1):
            if j==skip: continue
            D.cell(extra(V,j),2,V)
            if f=='B': D.cell(high(V,j),3,7,{extra(V,j):1})
        assert sum(i.startswith('x_'+str(V)+'_') for i in D.cells)==(2*k+2)//3
    return D

def erase(H):
    sign=1
    for bit in (1,2,4):
        if H&bit:
            yield H^bit,sign
            sign=-sign

def raw(X):
    Z=Chain()
    for g,(q,S) in X.cells.items():
        for H in range(8):
            if S&H: continue
            w={(H,0,y):a for y,a in X.d[g].items()}
            for J,s in erase(H): w[J,0,g]=s*(-1)**q
            n=q+bin(H).count('1')
            Z.cell((H,0,g),n,H,w)
            for V in (3,6):
                if H&V: continue
                v={(H,0,g):1}
                v.update({(J,V,y):-a for (J,_,y),a in w.items()})
                Z.cell((H,V,g),n+1,H|V,v)
    return Z

def formula(f,k,X):
    # The direct map from the raw complex to the proposed small sum.
    # At a B surplus pair use an explicit telescoping expansion, not the pair lemma.
    p,l,I=par(k)
    P,L,_=par(k+1)
    off=int(k%3!=1)
    def represent(V,H,j):
        if f=='A':
            assert H==0
            if V==0: return single('v'+str(j))
            if V==3:
                w={'m':1}
                for i in range(j+1,P+1): w['a'+str(i)]=-1
            else:
                w=single('g'+str(j+1) if j<P else 'n')
            if j!=P: w[extra(V,j)]=1
            return w
        if f=='B':
            if V==0:
                if H==0: return single('v'+str(j))
                if H==1: return {'a'+str(i):1 for i in range(L,j+1)}
                if H==2: return single('b'+str(j))
                if H==4: return single('g'+str(j+1))
            if V==6:
                assert H in (0,1)
                w={'left' if H else 'L':1}
                for i in range(L+1,j+1):
                    if H: w['r'+str(i)]=1
                    else: w.update({'b'+str(i):1,'g'+str(i):-1})
                if j!=L: w[high(V,j) if H else extra(V,j)]=-1 if H else 1
                return w
            if V==3:
                assert H in (0,4)
                if j==P: return single('right' if H else 'R')
                if H: return {'r'+str(j+1):1,high(V,j):-1}
                return {'b'+str(j+1):1,'a'+str(j+1):-1,extra(V,j):1}
        if f=='G':
            return single({(0,0):'v0',(1,0):'a0',(4,0):'g1',(0,3):'R',(0,6):'L',(1,6):'left',(4,3):'right'}[H,V])
        raise AssertionError((f,k,V,H,j))
    def cls(g):
        if f=='G': return single(0,-1) if g=='e2' else {}
        if g[0] in ('g','b'): return single(int(g[1:])-1+off)
        if g in ('R','n'): return single(p+off)
        return {}
    def fill(H,g):
        if f=='G':
            return single({0:'e1',1:'e6',2:'e1',4:'e1',5:'e2',6:'e1'}[H]) if H not in (3,7) else {}
        i=int(g[1:])
        if f=='A':
            if H in (0,4): return {'m':1,**{'a'+str(t):-1 for t in range(i+1,p+1)}}
            if H==1: return single('g'+str(i+1) if i<p else 'n')
            if H==2 and i in I: return single('b'+str(i))
        if f=='B':
            if H in (0,2,4,6): return {'a'+str(t):1 for t in range(l,i+1)}
            if H in (1,3):
                if H==1 and i==0 and k%3==0: return single('L')
                return single('g'+str(i+1))
            if H==5 and i in I: return single('b'+str(i))
        return {}
    @lru_cache(None)
    def image(H,V,g):
        q=X.cells[g][0]
        if f=='J':
            if k==7: return single({0:'v0',3:'m',6:'n'}[V])
            if V==6: return {'e4':1,'extra':1}
            return single({(0,0):'x',(4,0):'e4',(0,3):'e3',(4,3):'r'}[H,V])
        if f=='D':
            return single({5:'x5',6:'x6',7:'r'}[H]) if H in (5,6,7) else {}
        if f=='E':
            if q==1: return {}
            if V==3: return {'e1':1,'extra':1}
            return single({(0,0):'x',(1,0):'e1',(2,0):'e2',(0,6):'e6',(1,6):'r'}[H,V])
        if f=='C':
            if q or H==0: return {}
            i=int(g[1:])
            w=word(k+1)
            if H in (3,5,6):
                assert H==(w[i]|w[i+1])
                return single('e'+str(i+1),1 if w[i+1]>w[i] else -1)
            j=i if H==w[i] else i+1
            assert w[j]==H
            if not V: return single('v'+str(j))
            t=anchor(k+1)
            r={'y':1}
            if j!=t:
                r[extra(7,j)]=1
                for a in range(t+1,j+1): r['e'+str(a)]=1
            return r
        if q==2: return {}
        if q==1:
            if H not in {'A':(0,), 'B':(0,1,2,4), 'G':(0,1,4)}[f]: return {}
            b=cls(g)
            for v,s in X.d[g].items():
                for h,a in fill(H,v).items(): add(b,cls(h),-s*a)
            r={}
            for j,a in b.items(): add(r,represent(V,H,j),-a if H else a)
            return r
        r={}
        if f=='A':
            if H in (3,5,6,7):
                r=single({3:'a',5:'b',6:'g',7:'r'}[H]+str(int(g[1:])+off),-1)
            if H==2 and k%3==0 and g=='v0': r={'v0':1}
        if f=='B':
            if H==7: r=single('r'+str(int(g[1:])+off))
            if H==5 and k%3==0 and g=='v0': r={'g1':-1}
        if f=='G':
            if H==3: r={'extra':1,'a0':-1,'R':1}
            if H==7: r={'up':1,'right':-1}
        for J,s in erase(H):
            for h,a in fill(H,g).items(): add(r,image(J,V,h),s*a)
        return r
    return image

def verify_transition(f,k):
    X=model(f,k)
    D=target(f,k)
    Z=raw(X)
    for K in (X,D,Z): K.check()
    image=formula(f,k,X)
    cone=Chain()
    # Split the mapping cone by its label diagonal. Each layer must contract integrally.
    for g,(r,t) in D.cells.items():
        cone.cell(g,r,t,{i:b for i,b in D.d[g].items() if D.cells[i][1]==t})
    maximum=0
    for g,(r,t) in Z.cells.items():
        check={}
        diagonal={i:-a for i,a in Z.d[g].items() if Z.cells[i][1]==t}
        for i,a in image(*g).items():
            degree,mask=D.cells[i]
            assert degree==r and mask&t==mask
            if mask==t: diagonal[i]=a
            add(check,D.d[i],a)
        for i,a in Z.d[g].items(): add(check,image(*i),-a)
        assert not check,(f,k,g,check)
        cone.cell(g,r+1,t,diagonal)
        maximum=max(maximum,len(image(*g)))
    image.cache_clear()
    cone.check()
    cone.reduce()
    assert not cone.cells,(f,k,len(cone.cells))
    return len(Z.cells),maximum

def transitions(n):
    args=[('J',7),('J',3),('D',0),('E',0),('G',0)]
    args.extend((f,k) for k in range(n+1) for f in 'ABC')
    total=0
    top=0
    subtot=Counter()
    for f,k in args:
        s,v=verify_transition(f,k)
        total+=s
        top=max(top,v)
        subtot[f]+=s
    print('Transitions',len(args),'raw generators',total,dict(subtot),'max support',top)
    if n==100: assert total==288721

def grid(n):
    # Add a new cell's horizontal before the vertical at its bottom.
    # The numbering is column-major and has no fictitious boundary.
    for j in range(n):
        for i in range(3):
            u=3*j+i
            if j: yield u-3,u
            if i: yield u-1,u

def graph_chain(n, reverse=False):
    edges=list(grid(n))
    if reverse: edges.reverse()
    masks=[(1<<u)|(1<<v) for u,v in edges]
    M=Chain()
    M.cell(0,0,0)
    count=1
    peak=0
    for j,e in enumerate(masks):
        new={}
        for v,(r,s) in M.cells.items():
            if not s&e:
                new[v]=count
                count+=1
        for v,y in new.items():
            r,s=M.cells[v]
            w={v:1}
            w.update({new[t]:-a for t,a in M.d[v].items()})
            M.cell(y,r+1,s|e,w)
        active=0
        for f in masks[j+1:]: active|=f
        M.cells={v:(r,s&active) for v,(r,s) in M.cells.items()}
        peak=max(peak,len(M.cells))
        M.check()
        M.reduce()
    M.check()
    assert all(not w for w in M.d.values())
    assert all(s==0 for _,s in M.cells.values())
    return dict(sorted(Counter(q-1 for q,s in M.cells.values()).items())),peak

def k7(k):
    edges=list(combinations(range(1,8),2))
    X=Chain()
    for r in (1,2,3):
        for f in list(combinations(edges,r))[::k]:
            if len(set(sum(f,())))==2*r:
                w={}
                if r>1:
                    for j in range(r): w[f[:j]+f[j+1:]]=(-1)**j
                X.cell(f,r-1,0,w)
    X.check()
    assert Counter(q for q,s in X.cells.values())=={0:21,1:105,2:105}
    cycle={((1,2),(4,5)):1,((1,2),(5,6)):-1,((2,3),(4,5)):-1,((2,3),(5,6)):1}
    dz={}
    for e,a in cycle.items(): add(dz,X.d[e],a)
    assert not dz
    X.reduce(cycle)
    X.check()
    ranks=Counter(q for q,s in X.cells.values())
    nonzero=[a for w in X.d.values() for a in w.values()]
    assert ranks=={0:1,1:1,2:21},(ranks,nonzero)
    assert gcd(*nonzero)==3 and gcd(*cycle.values(),3)==1
    print('K7 terminal dimensions',dict(ranks),'nonzero entries',nonzero,'cycle',cycle)

def check3():
    seen='47 89 12 56'.split()
    table=[('14','89 56'),('23','47 89 56 14'),('25','47 89 14'),('36','47 89 12 14 25'),
           ('45','89 12 23 36'),('58','47 12 14 23 36'),('69','47 12 14 23 25 45 58'),('78','12 56 14 23 25 36 45 69')]
    assert len(set(''.join(seen)))==8
    for e,row in table:
        L=[t for t in seen if set(t).isdisjoint(e)]
        assert L==row.split()
        reach={L[0]}
        while True:
            rr=reach|{t for t in L if any(set(t).isdisjoint(a) for a in reach)}
            if rr==reach: break
            reach=rr
        assert len(reach)==len(L)
        seen.append(e)
    assert set(seen)=={str(i+1)+str(j+1) for i,j in grid(3)}
    print('Three-column attaching links and all eight connectivity checks OK')

class Poly(tuple):
    def __new__(cls, args=()):
        if isinstance(args,int): args=[args]
        a=list(args)
        while a and not a[-1]: a.pop()
        return super().__new__(cls,a)
    def __add__(a,b):
        b=Poly(b)
        return Poly(a.at(i)+b.at(i) for i in range(max(len(a),len(b))))
    __radd__=__add__
    def __neg__(a): return Poly(-v for v in a)
    def __sub__(a,b): return a+(-Poly(b))
    def __rsub__(a,b): return Poly(b)+(-a)
    def __mul__(a,b):
        b=Poly(b)
        c=[0]*(len(a)+len(b))
        for j,u in enumerate(a):
            if u:
                for i,v in enumerate(b): c[i+j]+=u*v
        return Poly(c)
    __rmul__=__mul__
    def __pow__(a,n):
        b=Poly(1)
        for _ in range(n): b=b*a
        return b
    def at(a,i): return a[i] if 0<=i<len(a) else 0
    def alt(a): return sum(a[::2])-sum(a[1::2])
    def over(a,b,n):
        assert b[0]==1
        c=[]
        for i in range(n+1):
            c.append(a.at(i)-sum(b[j]*c[i-j] for j in range(1,min(i+1,len(b)))))
        return Poly(c)

def det(A):
    n=len(A)
    total=Poly(0)
    for p in permutations(range(n)):
        product=Poly((-1)**sum(p[i]>p[j] for i in range(n) for j in range(i+1,n)))
        for i,j in enumerate(p): product=product*A[i][j]
        total=total+product
    return total

def grid_polynomial(n):
    nb=[0]*(3*n)
    for i,j in grid(n):
        nb[i]|=1<<j
        nb[j]|=1<<i
    @lru_cache(None)
    def solve(vertices):
        if not vertices: return Poly(1)
        u=vertices & -vertices
        rest=vertices-u
        total=solve(rest)
        partners=nb[u.bit_length()-1]&rest
        while partners:
            w=partners & -partners
            partners-=w
            total+=Poly((0,)+tuple(solve(rest-w)))
        return total
    z=solve((1<<(3*n))-1)
    solve.cache_clear()
    return z

def signed(x,L):
    def a(s,t):
        if s&t: return 0
        return (-1)**(1+bin(t).count('1'))*(1-int((s|t)&3==0)-int((s|t)&6==0))
    orbits=[[0],[1,4],[2],[3,6],[5],[7]]
    B=[[sum(a(s,t[0]) for s in r) for r in orbits] for t in orbits]
    assert B==[[1,0,-1,-2,-1,-1],[0,1,1,1,0,0],[1,2,0,0,1,0],
               [-1,-1,0,0,0,0],[-1,0,-1,0,0,0],[1,0,0,0,0,0]]
    A=[[int(i==j)-x*a for j,a in enumerate(row)] for i,row in enumerate(B)]
    assert det([row[1:] for row in A[1:]])==L
    den=det(A)
    assert den==Poly([1,-2,0,-2,4,2,1])
    az=L.over(den,150)
    v=[1]+[0]*5
    polys=[Poly(1)]+[Poly()]*7
    for n in range(41):
        assert v[0]==az[n]
        if n==16: assert v==[1369,-5739,-5151,1932,1371,1605]
        v=[sum(a*b for a,b in zip(row,v)) for row in B]
        z=grid_polynomial(n)
        assert z==polys[0] and z.alt()*(-1)**n==az[n]
        if n==17:
            assert sum(z)==16841658983944
            print('G17 matching polynomial low to high',z,'sum',sum(z))
        nxt=[Poly()]*8
        for s,t in ((s,t) for s in range(8) for t in range(8) if not s&t):
            r=bin(t).count('1')
            verts=int((s|t)&3==0)+int((s|t)&6==0)
            nxt[t]+=Poly([0]*r+[1,verts])*polys[s]
        polys=nxt
    assert list(az[:18])==[1,1,2,5,9,16,31,55,94,163,271,432,673,993,1346,1605,1369,-320]
    print('Signed transfer, determinant and independent deletion recurrence through 40 OK')
    return den,az

def series(n):
    x=Poly([0,1])
    L=(1-x)*(1-x**3)
    D=1-x-x**3
    P=L*(1+x**2)*Poly([1,-2,1,0,3,-3,1,1,2])
    Q=L**3*D
    R=2*x**10*Poly([1,1,1,4,5,3,1])
    S=x+x**2
    B=S+1-x**3
    C=x*S
    assert P==L*((L+x*B)*D*L+2*x**2*S*((1+x**2+x**3)*L+x**4*B))
    assert R==2*x**7*S*C*(L+2*x*S)
    assert list(S.over(L,n))==[(2*k+2)//3 for k in range(n+1)]
    assert list(C.over(L,n))==[2*k//3 for k in range(n+1)]
    assert list(B.over(L,n))==[(2*k+2)//3+1 for k in range(n+1)]
    den,az=signed(x,L)
    assert P*den==L*(Q+R)
    starts=P.over(Q,n)
    back=R.over(Q,n)
    power=Poly(1)
    ranks=[{} for _ in range(n+1)]
    returns=[{} for _ in range(n+1)]
    for j in range(n//10+1):
        cur=starts*power
        for i in range(n+1):
            assert (cur.at(i)>0)==(i>=10*j)
            if cur.at(i): ranks[i][i+j-1]=cur.at(i)
            if power.at(i): returns[i][j]=power.at(i)
        power=Poly((power*back)[:n+1])
    for i in range(n+1):
        assert sum((-1)**(q-i+1)*v for q,v in ranks[i].items())==az[i]
        if i%10==0: assert ranks[i][i+i//10-1]==2**(i//10)
    table={3:(5,0,0),7:(55,0,0),9:(163,0,0),10:(273,2,0),11:(444,12,0),
           16:(4191,2822,0),17:(6352,6672,0),20:(21394,68696,4)}
    for i,row in table.items():
        assert tuple(ranks[i].get(i+j-1,0) for j in range(3))==row
        assert az[i]==row[0]-row[1]+row[2]
    print('Polynomial identities, sample table, sign and support through',n,'OK')
    return ranks,returns

def paths(n,ranks,returns):
    current={('J',7,0):1}
    for i in range(n+1):
        nxt=Counter()
        hom=Counter()
        visited=Counter()
        for (f,k,u),count in current.items():
            def go(family,index,shift,mult=1):
                if mult: nxt[family,index,u+shift]+=mult*count
            if f=='J':
                hom[u-1]+=count
                if k==7:
                    visited[u-i]+=count
                    go('A',0,0)
                else:
                    go('D',0,0)
                    go('J',3,1)
            if f=='D': go('E',0,2)
            if f=='E':
                hom[u-1]+=count
                go('G',0,0)
                go('J',3,1)
            if f=='G':
                hom[u]+=count
                go('B',0,1)
                go('C',0,2)
            if f in ('A','B'):
                s=(2*k+2)//3
                hom[u]+=(s+1)*count
                go(f,k+1,1)
                if f=='A': go('J',3,2,2*s)
                else: go('C',0,2,2*s)
            if f=='C':
                go('C',k+1,1)
                go('J',7,2,2*k//3)
        assert dict(hom)==ranks[i] and dict(visited)==returns[i]
        current=nxt
    print('Transition paths including all terminal J7 shifts through',n,'OK')

def inequalities():
    for l in range(10,500):
        m,h=3*l//2,(3*l+3)//2
        assert l+(m-1)//2-m-2==(l+3)//4-3>=0
        for r in range(200):
            c=(m+r-1)//2-1
            a=l+(r-1)//2
            assert l+r+l//10-1<=2*c+1 and h+r-1<=2*a+1 and h+r-1<a+c+2
            assert a+c+2>=l+r+(m-1)//2>=h+r
    print('Continuation inequalities, including edgeless tails, for l=10..499 and r=0..199 OK')

if __name__=='__main__':
    time=monotonic()
    transitions(100)
    ranks,returns=series(150)
    paths(150,ranks,returns)
    check3()
    k7(1)
    k7(-1)
    inequalities()
    nmax=int(sys.argv[1]) if len(sys.argv)>1 else 17
    for n in range(1,nmax+1):
        a,peak=graph_chain(n)
        b,peak_rev=graph_chain(n,True)
        assert a==b==ranks[n]
        print('Graph n =',n,'ranks by reduced degree',a,'peak sizes',peak,peak_rev,flush=True)
    print('All finite checks passed. Seconds',round(monotonic()-time,2))
