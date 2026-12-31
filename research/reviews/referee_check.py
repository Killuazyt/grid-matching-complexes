"""Independent finite checks for the two proofs. No repository imports.

The full cone construction uses a new edge first. We cancel elementary
integral pairs in equal masks, retaining the quotient map. For each claimed
transition we construct a basis of the quotient satisfying its proposed
differential, then check every diagonal label block for unimodularity.
The grid test uses a different, row-interleaved ordering of edge additions.
"""
from collections import Counter, defaultdict
from heapq import heappush, heappop
from math import comb
from time import monotonic

def add(u, v, t=1):
    for a, b in v.items():
        z = u.get(a,0)+t*b
        if z:
            u[a]=z
        else:
            u.pop(a,None)
    return u

def minus(u,v):
    return add(u.copy(),v,-1)

def scale(u,c):
    return {a:b*c for a,b in u.items() if c*b}

def lin(f,v):
    w={}
    for a,b in v.items():
        add(w,f[a],b)
    return w

def one(x):
    return {x:1}

def refl(j):
    return 4*(j&1)+(j&2)+((j&4)>>2)

def inside(i,j):
    return i&~j==0

def solve(cols,target):
    """Integer preimage by unit pivots. Fails loudly on a stuck pivot."""
    if not target:
        return {}
    rem=target.copy()
    cols=[(col.copy(),one(i)) for i,col in enumerate(cols)]
    out={}
    while rem:
        p=next(((k,j,t) for k,(v,b) in enumerate(cols) for j,t in v.items() if abs(t)==1),None)
        assert p is not None, ('no unit preimage',rem,cols)
        k,j,t=p
        v,b=cols.pop(k)
        for w,c in cols:
            a=t*w.get(j,0)
            if a:
                add(w,v,-a)
                add(c,b,-a)
        a=t*rem.get(j,0)
        if a:
            add(rem,v,-a)
            add(out,b,a)
    return out

def check_unimodular(cols,rows):
    assert len(cols)==len(rows)
    cols=[w.copy() for w in cols]
    assert all(w.keys()<=rows for w in cols)
    while cols:
        k,j,t=next((k,j,t) for k,v in enumerate(cols) for j,t in v.items() if abs(t)==1)
        v=cols.pop(k)
        for w in cols:
            a=t*w.get(j,0)
            if a:
                add(w,v,-a)

class Complex:
    def __init__(self):
        self.dim={}
        self.m={}
        self.d={}
        self.n=0
    def cell(self,a,r,m,d=None):
        if a is None:
            a=self.n
            self.n+=1
        assert a not in self.d
        self.dim[a]=r
        self.m[a]=m
        self.d[a]={} if d is None else d.copy()
        return a
    def check(self):
        for a,d in self.d.items():
            for b in d:
                assert self.dim[b]+1==self.dim[a] and inside(self.m[b],self.m[a]),(a,b)
            assert not lin(self.d,d),(a,d)
    def cone(self,e):
        # The actual new boundary. There is no perturbation formula here.
        eligible=[a for a,m in self.m.items() if not e&m]
        copies={a:self.cell(None,self.dim[a]+1,self.m[a]|e) for a in eligible}
        for a,c in copies.items():
            self.d[c]={a:1,**{copies[b]:-t for b,t in self.d[a].items()}}
        return copies
    def retire(self,bits):
        for a in self.m:
            self.m[a]&=~bits
    def simplify(self,keep=False):
        # The pair a, d(a) is a contractible subcomplex in its common mask.
        # Projection replaces b by -p times the other terms of d(a).
        rows={a:set() for a in self.d}
        todo=[]
        history=[]
        def cost(a,b):
            return (len(self.d[a])-1)*(len(rows[b])-1)
        def push(a,b):
            heappush(todo,(cost(a,b),a,b))
        for a,col in self.d.items():
            for b in col:
                rows[b].add(a)
        for a,col in self.d.items():
            for b,t in col.items():
                if self.m[a]==self.m[b] and abs(t)==1:
                    push(a,b)
        while todo:
            price,a,b=heappop(todo)
            p=self.d.get(a,{}).get(b,0)
            if abs(p)!=1:
                continue
            if cost(a,b)>price:
                push(a,b)
                continue
            sub=scale(self.d[a],-p)
            del sub[b]
            if keep:
                history.append((a,b,sub))
            for i in self.d[a]:
                rows[i].remove(a)
            for i in self.d[b]:
                rows[i].remove(b)
            for c in rows[b]:
                w=self.d[c]
                x=w.pop(b)
                for i,t in sub.items():
                    y=w.get(i,0)+x*t
                    if y:
                        w[i]=y
                        rows[i].add(c)
                        if abs(y)==1 and self.m[i]==self.m[c]:
                            push(c,i)
                    else:
                        w.pop(i)
                        rows[i].remove(c)
            for c in rows[a]:
                del self.d[c][a]
            for z in (self.d,self.m,self.dim,rows):
                del z[a],z[b]
        for a,w in self.d.items():
            assert all(self.m[a]!=self.m[b] for b in w),('residual same-mask',a,len(w),list(w.items())[:10])
        if keep:
            q={a:one(a) for a in self.d}
            for a,b,sub in reversed(history):
                q[a]={}
                q[b]=lin(q,sub)
            return q

def J(s):
    X=Complex()
    X.cell('x',0,s)
    return X

def finite(name):
    X=Complex()
    if name=='E':
        for i in (5,6):
            X.cell('x'+str(i),0,i)
        X.cell('h',1,7,{'x6':1,'x5':-1})
        return X
    X.cell('x',0,0)
    edges,rel=([4,3],{'e4':1,'e3':-1}) if name=='D' else ([1,2,6],{'e1':1,'e6':-1})
    for i in edges:
        X.cell('e'+str(i),1,i,one('x'))
    X.cell('h',2,7,rel)
    return X

def params(k):
    p=(2*k+1)//3
    l=int(k%3==1)
    I=range(0 if k%3==2 else 1,p+1)
    return p,l,I

def AB(k,B=False):
    X=Complex()
    p,l,I=params(k)
    def v(i):
        return {} if B and i<l else one('v'+str(i))
    for i in range(l if B else 0,p+1):
        X.cell('v'+str(i),0,2 if l and i==0 else 0)
    for i in range(l if B else 1,p+1):
        X.cell('a'+str(i),1,1 if B else 3,minus(v(i),v(i-1)))
    for i in I:
        X.cell('b'+str(i),1,2 if B else 5,v(i))
    for i in range(1,p+1+int(B)):
        X.cell('g'+str(i),1,(5 if l and i==1 else 4) if B else 6,v(i-1))
    if B:
        X.cell('L',1,6,v(l))
        X.cell('R',1,3,v(p))
        X.cell('qL',2,7,{'a'+str(l):1,'L':-1})
        X.cell('qR',2,7,{'g'+str(p+1):1,'R':-1})
    else:
        X.cell('mu',1,3,v(p))
        X.cell('nu',1,6,v(p))
    for i in range(1,p+1):
        X.cell('r'+str(i),2,7,{'a'+str(i):1,'b'+str(i):-1,'g'+str(i):1})
    X.check()
    return X

def word(k):
    return [1<<((k+1+j)%3) for j in range(k)]

def C(k,s=3):
    X=Complex()
    if k==0:
        X.cell('y',0,s)
        X.cell('u',1,7,one('y'))
        return X
    w=word(k)
    for i,m in enumerate(w):
        X.cell('v'+str(i),0,m)
        if i:
            X.cell('a'+str(i),1,m|w[i-1],{'v'+str(i):1,'v'+str(i-1):-1})
    first=next(i for i,m in enumerate(w) if m!=2)
    X.cell('u',1,7,one('v'+str(first)))
    X.check()
    return X

class Test:
    def __init__(self,X,mirror):
        self.X=X
        self.mask=refl if mirror else lambda j:j
        self.mirror=mirror
        self.forms=[]
        A=self.A=Complex()
        Z={(a,0,0):A.cell(None,X.dim[a],self.mask(X.m[a])) for a in X.d}
        for a,w in X.d.items():
            A.d[Z[a,0,0]]={Z[b,0,0]:t for b,t in w.items()}
        for i in (4,2,1):
            new=A.cone(i|(8*i))
            Z.update({(a,h|i,v):new[id] for (a,h,v),id in Z.items() if id in new})
        for i in (3,6):
            new=A.cone(8*i)
            Z.update({(a,h,i):new[id] for (a,h,v),id in Z.items() if id in new})
        assert len(Z)==len(A.d)
        for a in A.m:
            A.m[a]>>=3
        A.check()
        original={a:w.copy() for a,w in A.d.items()}
        self.Z=Z
        self.q=A.simplify(keep=True)
        A.check()
        for a,w in original.items():
            assert lin(self.q,w)==lin(A.d,self.q[a])
    def raw(self,x,h=0,v=0):
        out={}
        rev=comb(h.bit_count(),2) if self.mirror else 0
        for a,t in (one(x) if isinstance(x,str) else x).items():
            s=(-1)**(self.X.dim[a]*h.bit_count()+rev)
            add(out,self.q[self.Z[a,self.mask(h),self.mask(v)]],t*s)
        return out
    def d(self,x):
        return lin(self.A.d,x)
    def register(self,Y,r,F):
        assert Y.d.keys()==F.keys(), (Y.d.keys()-F.keys(), F.keys()-Y.d.keys())
        for a in Y.d:
            m,d=self.mask(Y.m[a]),Y.dim[a]+r
            assert all(inside(self.A.m[b],m) and self.A.dim[b]==d for b in F[a]),(a,F[a],m,d)
            w,z=self.d(F[a]),lin(F,Y.d[a])
            assert w==z,('differential',a,w,z)
            self.forms.append((d,m,F[a]))
    def cycle(self,v,d,m):
        # Split a cycle in an extra J summand by an integral correction.
        support=self.mask(m)
        allowed=[z for r,s,z in self.forms if r==d and inside(s,support)]
        corr=solve([self.d(x) for x in allowed],self.d(v))
        self.register(J(m),d,{'x':minus(v,lin(allowed,corr))})
    def pair(self,u,m):
        # Make d(u) supported in m by integral changes in already verified summands.
        support=self.mask(m)
        def out(x):
            return {a:t for a,t in x.items() if not inside(self.A.m[a],support)}
        allowed=[z for r,s,z in self.forms if r==3]
        corr=solve([out(self.d(x)) for x in allowed],out(self.d(u)))
        uprime=minus(u,lin(allowed,corr))
        self.register(C(0,m),2,{'y':self.d(uprime),'u':uprime})
    def finish(self):
        bot=defaultdict(set)
        top=defaultdict(list)
        for a in self.A.d:
            bot[self.A.dim[a],self.A.m[a]].add(a)
        for d,m,w in self.forms:
            top[d,m].append({a:t for a,t in w.items() if self.A.m[a]==m})
        assert top.keys()==bot.keys(),(top.keys(),bot.keys())
        for key in top:
            check_unimodular(top[key],bot[key])
        return len(self.forms)

def test_AB(k,B,mirror):
    p,l,I=params(k)
    T=Test(AB(k,B),mirror)
    r=T.raw
    index=list(range(-int(k%3==2),p+1))
    a,g,w={},{},{}
    for i in range(p+1):
        a[i]={'a'+str(j):1 for j in range(l,i+1)} if B else {'mu':1,**{'a'+str(j):-1 for j in range(i+1,p+1)}}
        g[i]=one('g'+str(i+1) if B or i<p else 'nu')
        w[i]=minus(g[i],a[i])
    if -1 in index:
        w[-1]=minus(one('b0'),a[0])
    shift=int(k%3!=1)
    F={'v'+str(i+shift):r(w[i]) for i in index}
    for i in range(l,p+1):
        F['r'+str(i+shift)]=scale(r('v'+str(i),7),1 if B else -1)
    if not B:
        for i in range(p+1):
            for h,name in [(3,'a'),(5,'b'),(6,'g')]:
                if i>=l or h==5:
                    F[name+str(i+shift)]=scale(r('v'+str(i),h),-1)
        if k%3==0:
            F['v0']=T.d(F['g1'])
        F['mu']=r(w[p],v=3)
        F['nu']=r(w[p],v=6)
        T.register(AB(k+1),1,F)
        for v in (3,6):
            for i in index[:-1]:
                T.cycle(r(w[i],v=v),2,v)
    else:
        m6={l:minus(g[l],one('L'))}
        m3={p:minus(one('R'),a[p])}
        for i in I:
            m3[i-1]=minus(one('b'+str(i)),a[i])
        for i in range(l,index[0],-1):
            m6[i-1]=add(m6[i].copy(),minus(one('b'+str(i)),g[i]))
        for i in range(l+1,p+1):
            m6[i]=minus(m6[i-1],minus(one('b'+str(i)),g[i]))
        prev={}
        for i in index:
            j=i+shift
            now=scale(r(m6[i],1),-1)
            F['a'+str(j)]=minus(now,prev)
            prev=now
            if i>=0:
                F['b'+str(j)]=scale(r(w[i],2),-1)
            F['g'+str(j+1)]=scale(r(m3[i],4),-1)
        if k%3==0:
            F['g1']=add(minus(T.d(F['r1']),F['a1']),F['b1'])
        F['L']=r(w[index[0]],v=6)
        F['R']=r(w[p],v=3)
        F['qL']=scale(r(m6[index[0]],1,6),-1)
        F['qR']=scale(r(m3[p],4,3),-1)
        T.register(AB(k+1,True),1,F)
        for i in index[1:]:
            T.pair(r(m6[i],1,6),6)
        for i in index[:-1]:
            T.pair(r(m3[i],4,3),3)
    assert len(index)-1==(2*k+2)//3
    return T.finish()

def test_C(k,mirror):
    T=Test(C(k),mirror)
    r=T.raw
    if k==0:
        T.register(C(1),1,{'v0':r('y',4),'u':r('y',4,3)})
        return T.finish()
    old,new=word(k),word(k+1)
    F={}
    extras=[]
    for i,m in enumerate(new):
        x='v'+str(max(i-1,0))
        F['v'+str(i)]=r(x,m)
        if i:
            assert (m|new[i-1])==7-old[i-1]
            F['a'+str(i)]=scale(r(x,7-old[i-1]),1 if m>new[i-1] else -1)
        if m!=2:
            extras.append(r(x,m,7-m))
    F['u']=extras.pop(0)
    T.register(C(k+1),1,F)
    assert len(extras)==(2*k)//3
    for z in extras:
        T.cycle(z,2,7)
    return T.finish()

def test_finite(mirror):
    total=0
    T=Test(J(7),mirror)
    r=T.raw
    T.register(AB(0),0,{'v0':r('x'),'mu':r('x',v=3),'nu':r('x',v=6)})
    total+=T.finish()
    T=Test(J(3),mirror)
    r=T.raw
    T.register(finite('D'),0,{'x':r('x'),'e4':r('x',4),'e3':r('x',v=3),'h':r('x',4,3)})
    T.cycle(r('x',v=6),1,6)
    total+=T.finish()
    T=Test(finite('D'),mirror)
    r=T.raw
    T.register(finite('E'),2,{'x5':r('x',5),'x6':r('x',6),'h':r('x',7)})
    total+=T.finish()
    T=Test(finite('E'),mirror)
    r=T.raw
    T.register(finite('G'),0,{'x':r('x5'),'e1':r('x6',1),'e2':r('x5',2),'e6':r('x5',v=6),'h':r('x6',1,6)})
    T.cycle(r('x5',v=3),1,3)
    total+=T.finish()
    T=Test(finite('G'),mirror)
    r=T.raw
    b,c={'e1':1,'e2':-1},{'e6':1,'e2':-1}
    T.register(AB(0,True),1,{'v0':r(b),'a0':scale(r(c,1),-1),'g1':scale(r(b,4),-1),
                              'L':r(b,v=6),'R':r(b,v=3),'qL':scale(r(c,1,6),-1),'qR':scale(r(b,4,3),-1)})
    T.pair(r('x',7),3)
    total+=T.finish()
    return total

def transitions(N):
    start=monotonic()
    total=0
    for mirror in (False,True):
        total+=test_finite(mirror)
        for k in range(N+1):
            total+=test_AB(k,False,mirror)
            total+=test_AB(k,True,mirror)
            total+=test_C(k,mirror)
    print(f'Transition maps 0..{N}, including reflections, {2*(5+3*(N+1))} cases, {total} columns, {monotonic()-start:.2f}s',flush=True)

def formulas(N):
    import sympy as sp
    x=sp.Symbol('x')
    L=(1-x)*(1-x**3)
    Q=L**3*(1-x-x**3)
    P=L*(1+x**2)*(2*x**8+x**7+x**6-3*x**5+3*x**4+x**2-2*x+1)
    R=2*x**10*(1+x+x**2+4*x**3+5*x**4+3*x**5+x**6)
    s=(x+x**2)/L
    b=s+1/(1-x)
    c=x*s
    assert sp.cancel(P-L**3*((1+x*b)*(1-x-x**3)+2*x*x*s*(1+x*x+x**3+x**4*b)))==0
    assert sp.cancel(R-2*x**7*L**3*s*c*(1+2*x*s))==0
    # Signed ordinary matching enumerator A(x) has A(-x)=F(x,-1).
    T=sp.zeros(8,8)
    for prev in range(8):
        for h in range(8):
            for v in [0,3,6]:
                if not(prev&h or h&v):
                    T[h|v,prev]+=(-1)**(h.bit_count()+bool(v))
    e=sp.zeros(8,1)
    e[7]=1
    gen=(sp.ones(1,8)*(sp.eye(8)+x*T).inv()*e)[0]
    assert sp.cancel(gen-P/(Q+R))==0
    print('Euler specialization',sp.factor(gen),flush=True)
    p,q,r=[list(map(int,sp.Poly(v,x).all_coeffs()[::-1])) for v in (P,Q,R)]
    assert q[0]==1 and r[0]==0
    counts=[]
    for n in range(N+1):
        out={0:p[n] if n<len(p) else 0}
        for h in range(1,min(len(q),n+1)):
            add(out,counts[n-h],-q[h])
        for h in range(1,min(len(r),n+1)):
            add(out,{j+1:v for j,v in counts[n-h].items()},r[h])
        out={i:t for i,t in out.items() if t}
        assert set(out)==set(range(n//10+1)) and min(out.values())>0
        if n%10==0:
            assert out[n//10]==2**(n//10)
        counts.append(out)
    return counts

def grid(N,counts):
    start=monotonic()
    A=Complex()
    A.cell(None,0,0)
    peak=0
    for n in range(1,N+1):
        last=0
        for i in ((1,2,4) if n%2 else (4,2,1)):
            if n>1:
                A.cone(i|(i*8))
                A.retire(i)
                peak=max(peak,len(A.d))
                A.simplify()
            if last:
                A.cone((i|last)*8)
            last=i
        for a in A.m:
            A.m[a]>>=3
        A.check()
        # Terminal copy forgets all vertices. Any surviving differential
        # would prevent the integer certificate in simplify().
        B=Complex()
        for a,w in A.d.items():
            B.cell(a,A.dim[a],0,w)
        B.simplify()
        got=dict(Counter(q-n for q in B.dim.values()))
        assert got==counts[n],(n,got,counts[n])
        print(f'n={n}   {got}   live={len(A.d)}   peak={peak}   elapsed={monotonic()-start:.2f}s',flush=True)
        if len(A.d)>20000:
            break
    return n

def connectivity():
    data=[
        (14,[89,56]),
        (23,[47,89,56,14]),
        (25,[47,89,14]),
        (36,[47,89,12,14,25]),
        (45,[89,12,23,36]),
        (58,[47,12,14,23,36]),
        (69,[47,12,14,23,25,45,58]),
        (78,[12,56,14,23,25,36,45,69]),
    ]
    old=[47,89,12,56]
    for e,link in data:
        assert link==[f for f in old if not set(str(e))&set(str(f))]
        found={link[0]}
        while True:
            nxt={x for x in link if any(not set(str(x))&set(str(y)) for y in found)}
            if nxt<=found:
                break
            found|=nxt
        assert found==set(link)
        old.append(e)
    assert sorted(old)==[12,14,23,25,36,45,47,56,58,69,78,89]
    print('All eight disjointness links are correct and connected.')

if __name__=='__main__':
    import sys
    if not __debug__:
        sys.exit("This verification requires Python assertions. Disable -O.")
    K,N=map(int,sys.argv[1:] or ('32','14'))
    connectivity()
    transitions(K)
    counts=formulas(max(N,60))
    grid(N,counts)
