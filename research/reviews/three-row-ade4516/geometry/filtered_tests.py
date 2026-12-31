"""Test every lower-ideal subquotient of small labelled transitions over Z.
This is a necessary condition, never a proof of a filtered equivalence.
"""
from audit import Step
from collections import Counter

def blank():
    out=Step()
    out.d.clear()
    out.deg.clear()
    out.mask.clear()
    return out

def add(out,q,s,terms=()):
    out.high+=1
    y=out.high
    out.mask[y]=s
    out.deg[y]=q
    d=Counter()
    for z,x in terms:
        if x is not None:
            d[x]+=z
    out.d[y]={x:z for x,z in d.items() if z}
    return y

def state(name,k=0):
    out=blank()
    def v(s): return add(out,0,s)
    def e(s,x,y=None): return add(out,1,s,[(1,x),(-1,y)])
    def r(a,b,c=None): return add(out,2,7,[(1,a),(-1,b),(1,c)])
    lam=k%3
    p=(2*k+1)//3
    l=int(lam==1)
    I=range(int(lam!=2),p+1)
    if name in ('J','U'):
        v(7 if name=='J' else 3)
    elif name=='D':
        x=v(0)
        r(e(4,x),e(3,x))
    elif name=='E':
        x,y=v(5),v(6)
        e(7,y,x)
    elif name=='G':
        x=v(0)
        e(2,x)
        r(e(1,x),e(6,x))
    elif name=='A':
        V=[v(2 if i==0 and l else 0) for i in range(p+1)]
        b={i:e(5,V[i]) for i in I}
        for i in range(1,p+1):
            r(e(3,V[i],V[i-1]),b[i],e(6,V[i-1]))
        e(3,V[p])
        e(6,V[p])
    elif name=='B':
        V=[v(0) if i>=l else None for i in range(p+1)]
        a={i:e(1,V[i],V[i-1] if i else None) for i in range(l,p+1)}
        b={i:e(2,V[i]) for i in I}
        g={i:e(5 if l and i==1 else 4,V[i-1]) for i in range(1,p+2)}
        for i in range(1,p+1):
            r(a[i],b[i],g[i])
        r(a[l],e(6,V[l]))
        r(g[p+1],e(3,V[p]))
    elif name=='C':
        colors=[1<<((k+i+1)%3) for i in range(k)] if k else [3]
        V=[v(s) for s in colors]
        for i in range(1,k):
            e(colors[i-1]|colors[i],V[i],V[i-1])
        e(7,V[-1])
    else:
        raise ValueError(name)
    out.verify()
    return out

def reflect(s):
    return ((s&1)<<2)|(s&2)|((s&4)>>2)

def rhs(name,k):
    s,c=(2*k+2)//3,2*k//3
    out=blank()
    def include(X,shift=0,index=0,mirror=False):
        Y=state(X,index)
        off=out.high
        for i,d in Y.d.items():
            m=Y.mask[i]
            t=add(out,Y.deg[i]+shift,reflect(m) if mirror else m,[(z,b+off) for b,z in d.items()])
            assert t==i+off
    if name=='J':
        include('A')
    elif name=='A':
        include('A',1,k+1)
        for j in range(s):
            include('U',2)
            include('U',2,mirror=True)
    elif name=='U':
        include('D')
        include('U',1,mirror=True)
    elif name=='D':
        include('E',2)
    elif name=='E':
        include('G')
        include('U',1)
    elif name=='G':
        include('B',1)
        include('C',2)
    elif name=='B':
        include('B',1,k+1)
        for j in range(s):
            include('C',2)
            include('C',2,mirror=True)
    elif name=='C':
        include('C',1,k+1)
        for j in range(c):
            include('J',2)
    out.verify()
    return out

def lhs(name,k):
    out=state(name,k)
    # Apply actual edge cones, with a different ordering and repeated cancellations.
    for old in (1,4,2):
        out.append(old|(old<<3),63)
    for t in out.mask: out.mask[t] >>= 3
    out.append(6,7)
    out.append(3,7)
    return out

ideals=[{s for s in range(8) if (i>>s)&1} for i in range(256)]
ideals=[I for I in ideals if all(t in I for s in I for t in range(8) if not (t&~s))]
intervals=[(I,J) for I in ideals for J in ideals if I<=J]
assert len(ideals)==20 and len(intervals)==168

def subquotient(X,I,J):
    out=blank()
    for g,d in X.d.items():
        if X.mask[g] in J-I:
            out.deg[g]=X.deg[g]
            out.mask[g]=0
            out.d[g]={h:z for h,z in d.items() if X.mask[h] not in I}
    out.verify()
    out.cancel()
    out.verify()
    assert not any(out.d.values())
    return Counter(out.deg.values())

if __name__=='__main__':
    requests=[(n,0) for n in 'JUDEG']+[(n,k) for n in 'ABC' for k in range(13)]
    for n,k in requests:
        X=lhs(n,k)
        Y=rhs(n,k)
        assert Counter((X.deg[i],m) for i,m in X.mask.items())==Counter((Y.deg[i],m) for i,m in Y.mask.items())
        for I,J in intervals:
            assert subquotient(X,I,J)==subquotient(Y,I,J),(n,k,I,J)
    print('Integral comparisons of all',len(intervals),'lower-ideal intervals for',len(requests),'transitions')
    print('All',len(intervals)*len(requests),'tests passed. Every terminal differential vanishes.')
