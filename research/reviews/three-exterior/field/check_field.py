"""Independent integral checks for fixed exteriors. Python >=3.9, no packages.
Run from this directory with python3 -B -I check_field.py.
"""
from collections import defaultdict, Counter
from functools import lru_cache
from itertools import combinations, permutations
from math import gcd, prod as multiply
from random import Random
from time import monotonic

def add(x, y, q):
    """x <- x + q y on sparse integral columns."""
    for j, a in y.items():
        z = x.get(j, 0) + q*a
        if z:
            x[j] = z
        else:
            x.pop(j, None)

def small_smith(cols):
    """Integer Smith reduction of the residual sparse non-unit block."""
    out = []
    while cols:
        _, j, r = min((abs(a), j, r) for j, col in enumerate(cols)
                     for r, a in col.items())
        c = cols.pop(j)
        while True:
            if c[r] < 0:
                c = {i: -v for i, v in c.items()}
            d = c[r]
            swap = None
            for j, col in enumerate(cols):
                if r in col:
                    add(col, c, -(col[r]//d))
                    if r in col:
                        swap = j
                        break
            if swap is not None:
                cols[swap], c = c, cols[swap]
                continue
            # The pivot row is zero off c. These row operations only affect c.
            c = {i: (v if i == r else v%d) for i, v in c.items()
                 if i == r or v%d}
            if len(c) != 1:
                r = next(i for i in c if i != r)
                continue
            bad = next((col for col in cols if any(a%d for a in col.values())),None)
            if bad is not None:
                add(c,bad,1)
                continue
            out.append(d)
            cols = [col for col in cols if col]
            break
    assert all(b%a == 0 for a,b in zip(out,out[1:]))
    return out

def smith(cols):
    """Clear unimodular triangular blocks, then use honest Smith reduction."""
    piv, todo = {}, []
    for c in cols:
        while c:
            r = max(c)
            if r in piv:
                add(c, piv[r], -c[r])
            elif abs(c[r]) == 1:
                piv[r] = c if c[r] == 1 else {i:-v for i,v in c.items()}
                break
            else:
                todo.append(c)
                break
    residual = []
    for c in todo:
        while True:
            r = max((i for i in c if i in piv), default=None)
            if r is None:
                break
            add(c,piv[r],-c[r])
        if c:
            residual.append(c)
    s = small_smith(residual)
    return len(piv)+len(s), tuple(d for d in s if d>1)

def matchings(edges, old):
    """Graphs use integral vertex masks. Bits 0..2 denote the boundary column."""
    allm, src, rel = [], [], []
    def visit(j, taken, m, in_source):
        rec = (m,taken&7)
        allm.append(rec)
        (src if in_source else rel).append(rec)
        for k in range(j,len(edges)):
            e = edges[k]
            if e&taken == 0:
                visit(k+1,taken|e,m|(1<<k),in_source and e in old)
    visit(0,0,0,True)
    return src,allm,rel

def edge(i,j):
    return (1<<i)|(1<<j)
def grid(n):
    return [edge(3*j+r,3*j+r+1) for j in range(n) for r in (0,1)] + [
            edge(3*j+r,3*(j+1)+r) for j in range(n-1) for r in range(3)]
def graph(H,F):
    return [edge(i+32,j+32) for i,j in H]+[edge(r,j+32) for r,j in F]

def state(tag,k=0,ref=False):
    cells = []
    def put(i,m,*boundary):
        if ref:
            m = ((m&1)<<2) | (m&2) | ((m&4)>>2)
        cells.append((i,m,boundary))
        return len(cells)-1
    if tag=='unit':
        put(0,0)
    elif tag in ('J','J7'):
        put(0,3 if tag=='J' else 7)
    elif tag in ('D','G'):
        v=put(0,0)
        x=put(1,4 if tag=='D' else 1,(v,1))
        y=put(1,3 if tag=='D' else 6,(v,1))
        if tag=='G':
            put(1,2,(v,1))
        put(2,7,(x,1),(y,-1))
    elif tag=='E':
        x,y=put(0,5),put(0,6)
        put(1,7,(y,1),(x,-1))
    elif tag=='C':
        if k==0:
            v=put(0,3)
        else:
            v=put(0,(1,2,4)[(k+1)%3])
            z=v
            for i in range(1,k):
                w=put(0,(1,2,4)[(k+i+1)%3])
                # Reflections of the two labels commute with the union.
                m=(1,2,4)[(k+i)%3] | (1,2,4)[(k+i+1)%3]
                put(1,m,(w,1),(z,-1))
                z=w
        put(1,7,(v,1))
    elif tag in ('A','B'):
        p=(2*k+1)//3
        l=int(k%3==1)
        a=tag=='A'
        v={i:put(0,2 if a and i==0 and l else 0)
           for i in range(0 if a else l,p+1)}
        if not a and not l:
            left=put(1,1,(v[0],1))
        if k%3==2:
            put(1,5 if a else 2,(v[0],1))
        for i in range(1,p+1):
            if i-1 in v:
                x=put(1,3 if a else 1,(v[i],1),(v[i-1],-1))
                z=put(1,6 if a else 4,(v[i-1],1))
            else:
                left=x=put(1,1,(v[i],1))
                z=put(1,5)
            y=put(1,5 if a else 2,(v[i],1))
            put(2,7,(x,1),(y,-1),(z,1))
        if a:
            put(1,3,(v[p],1))
            put(1,6,(v[p],1))
        else:
            L=put(1,6,(v[l],1))
            R=put(1,3,(v[p],1))
            z=put(1,4,(v[p],1))
            put(2,7,(left,1),(L,-1))
            put(2,7,(z,1),(R,-1))
    else:
        raise KeyError(tag)
    return cells

def size(m):
    return bin(m).count('1')

def chain_data(cells,faces):
    # Each graph face appears once for each compatible basis element.
    basis=defaultdict(dict)
    for j,(deg,label,_) in enumerate(cells):
        for m,blocked in faces:
            if label&blocked==0:
                d=basis[deg+size(m)]
                d[j,m]=len(d)
    def cols(i):
        rows = basis.get(i-1,{})
        for j,m in basis[i]:
            c={}
            rem=m
            sign=1
            while rem:
                b=rem&-rem
                rem^=b
                r=rows.get((j,m^b))
                if r is not None: # the other terms are killed in the quotient
                    c[r]=sign
                sign=-sign
            for v,q in cells[j][2]:
                c[rows[v,m]]=sign*q
            if c:
                yield c
    return ({i:len(b) for i,b in basis.items()},
            {i:smith(cols(i)) for i in basis})

def valuation(z,p):
    v=0
    while z%p==0:
        z//=p
        v+=1
    return v
coeffs=((0,1),(2,1),(3,1),(3,2),(3,3),(5,1))
def stats(data):
    C=[c for c,_ in data]
    dim=max([0]+[i for c in C for i in c])
    results={}
    for p,a in coeffs:
        D=[{i:a*r-(sum(min(a,valuation(z,p)) for z in s) if p else 0)
                 for i,(r,s) in maps.items()} for _,maps in data]
        previous=0
        for i in range(0,dim+1):
            h=[a*c.get(i,0)-d.get(i,0)-d.get(i+1,0) for c,d in zip(C,D)]
            # Compute directly as |Z_i(A)| - |A_i intersect dB_{i+1}|
            # in additive lengths. Compare separately with the LES.
            u=a*C[0].get(i,0)-D[0].get(i,0)-D[1].get(i+1,0)+D[2].get(i+1,0)
            assert u==h[1]+(prior if i else 0)-h[2]-previous
            previous,prior=u,h[0]
            row=h+[u,h[0]-u,h[1]-u]
            assert min(row)>=0
            for j,z in enumerate(row):
                if z: results[p,a,j,i]=z
    for j,(_,maps) in enumerate(data):
        # Integral torsion of H_i is exactly torsion in coker d_{i+1}.
        for i,(_,s) in maps.items():
            for z in s:
                for p in (2,3,5):
                    v=valuation(z,p)
                    if v:
                        key=p,-v,j,i-1
                        results[key]=results.get(key,0)+1
                    z//=p**v
                assert z==1, "unexpected additional prime in this test"
    return results

def next_states(s):
    tag,k,r=s
    m=(2*k+2)//3
    if tag=='J7': return [(1,('A',0,False),0)]
    if tag=='A': return [(1,('A',k+1,r),1)]+[(m,('J',0,c),2) for c in (False,True)]
    if tag=='J': return [(1,('D',0,r),0),(1,('J',0,not r),1)]
    if tag=='D': return [(1,('E',0,r),2)]
    if tag=='E': return [(1,('G',0,r),0),(1,('J',0,r),1)]
    if tag=='G': return [(1,('B',0,r),1),(1,('C',0,r),2)]
    if tag=='B': return [(1,('B',k+1,r),1)]+[(m,('C',0,c),2) for c in (False,True)]
    if tag=='C': return [(1,('C',k+1,r),1),(2*k//3,('J7',0,False),2)]
    raise KeyError(s)

def polynomial_factors():
    q=[1]
    for d in [1,3]*3:
        q=[x-y for x,y in zip(q+[0]*d,[0]*d+q)]
    q=[x-y-z for x,y,z in zip(q+[0]*3,[0]+q+[0]*2,[0]*3+q)]
    return q,[0]*10+[2,2,2,8,10,6,2]

def grid_check(limit):
    q,r=polynomial_factors()
    p=[1]
    for f in ([1,-1],[1,0,0,-1],[1,0,1],[1,-2,1,0,3,-3,1,1,2]):
        p=[sum(c*f[i-j] for j,c in enumerate(p) if 0<=i-j<len(f))
           for i in range(len(p)+len(f)-1)]
    b=[]
    for n in range(limit+1):
        t=Counter({0:p[n]}) if n<len(p) else Counter()
        for d in range(1,min(n+1,len(q))):
            for j,c in b[n-d].items(): t[j]-=q[d]*c
        for d in range(1,min(n+1,len(r))):
            for j,c in b[n-d].items(): t[j+1]+=r[d]*c
        b.append(t)
    return b

def run(label,old,big,direct,limit,check=None):
    start=monotonic()
    assert set(old)<=set(big)
    ext=matchings(big,set(old))
    M=len(ext[1])
    print(label,'M =',M,'initial chain counts =',list(map(len,ext)),flush=True)
    @lru_cache(None)
    def base(s):
        return stats([chain_data(state(*s),part) for part in ext])
    states={(('J7',0,False),0):1}
    series=[Counter()]
    grid_expected=grid_check(limit+1)
    for n in range(1,limit+1):
        expanded=Counter()
        for (s,h),w in states.items():
            for m,t,d in next_states(s):
                if m: expanded[t,h+d]+=m*w
        states=expanded
        row=Counter()
        for (s,h),w in states.items():
            for (p,a,j,i),z in base(s).items():
                b=i+h-n
                assert b>=0
                row[p,a,j,b]+=w*z
        series.append(row)
        if check=='K7':
            assert {i:z for (p,a,j,i),z in row.items() if j==1 and p==3 and a==-1}=={
                b+2:z for b,z in grid_expected[n].items() if z}
        if check=='grid':
            for p,a in coeffs:
                assert {i:z for (q,d,j,i),z in row.items() if (q,d,j)==(p,a,1)}=={
                    b+1:a*z for b,z in grid_expected[n+1].items() if z}
        if n==1 and M>200:
            print(' n=1, excess=2, lengths in order source,target,relative,image,kernel,cokernel')
            for p,a in coeffs[:5]:
                print('  ',(p,a),tuple(row[p,a,j,2] for j in range(6)))
        if n<=direct:
            allm=matchings(grid(n)+big,set(grid(n)+old))
            raw=stats([chain_data(state('unit'),part) for part in allm])
            shifted={(p,a,j,i-n):z for (p,a,j,i),z in raw.items()}
            assert row==shifted,(n,row-Counter(shifted),Counter(shifted)-row)
            torsion={(p,-a,j,i):z for (p,a,j,i),z in row.items() if a<0}
            print(' direct n =',n,'chain counts =',list(map(len,allm)),
                  'torsion (p,a,space,excess) =',torsion,flush=True)
        for j in range(3):
            for i in range(0,max((b for p,a,w,b in row),default=0)+2):
                for a in (1,2,3):
                    diff=row[3,a,j,i]-row[3,a-1,j,i]-row[0,1,j,i]
                    assert diff==sum(z for (p,e,u,b),z in row.items()
                        if p==3 and e<=-a and j==u and b in (i,i-1))
    q,r=polynomial_factors()
    last=Counter()
    for n in range(1,limit+1):
        prod=Counter()
        for d,x in enumerate(q):
            if x and d<n:
                for key,z in series[n-d].items():
                    prod[key]+=x*z
        for d,x in enumerate(r):
            if x and d<n:
                for (p,a,j,b),z in series[n-d].items():
                    prod[p,a,j,b+1]-=x*z
        for (p,a,j,b),z in prod.items():
            if z:
                last[p,a]=n
                coeff=max(a,1) if a>=0 else 1-a
                assert n <= (3*coeff*M+1)//2+15
    print(' terminal n <=',limit,'last nonzero numerator degree in window',dict(last))
    print(' elapsed %.2fs'%(monotonic()-start),flush=True)
    base.cache_clear()

def crosscheck_smith():
    # GCDs of all minors give independent determinantal divisors.
    rng=Random(11507)
    for _ in range(100):
        A=[[rng.randrange(-4,5) for j in range(4)] for i in range(4)]
        if rng.randrange(2):
            A[-1]=[x-y for x,y in zip(A[0],A[1])]
        rank,nonunits=smith([{i:A[i][j] for i in range(4) if A[i][j]} for j in range(4)])
        old=1
        inv=[]
        for k in range(1,5):
            minors=0
            for I in combinations(range(4),k):
                for J in combinations(range(4),k):
                    d=sum((-1)**sum(int(b>a) for it,b in enumerate(P) for a in P[it+1:]) *
                          multiply(A[i][j] for i,j in zip(I,P)) for P in permutations(J))
                    minors=gcd(minors,d)
            if minors==0: break
            inv.append(minors//old)
            old=minors
        assert rank==len(inv) and nonunits==tuple(d for d in inv if d>1)

if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run with assertions enabled')
    crosscheck_smith()
    assert smith([{0:2,1:1},{0:1,1:2}])==(2,(3,))
    assert smith([{0:4},{1:6}])==(2,(2,12))
    run('K6 into K7 with joins',
        graph(combinations(range(6),2),[(0,0)]),
        graph(combinations(range(7),2),[(0,0),(1,1),(2,2)]),3,24)
    run('K6 into K7 without joins',
        graph(combinations(range(6),2),[]),
        graph(combinations(range(7),2),[]),2,24,check='K7')
    run('P3 into K7 with joins',
        graph([(0,1),(1,2)],[(0,0)]),
        graph(combinations(range(7),2),[(0,0),(1,1),(2,2)]),3,18)
    run('P3 with nested join sets',
        graph([(0,1),(1,2)],[(0,0)]),
        graph([(0,1),(1,2)],[(0,0),(1,1),(2,0)]),4,128)
    run('P3 as a full grid column',
        graph([(0,1),(1,2)],[(0,0)]),
        graph([(0,1),(1,2)],[(0,0),(1,1),(2,2)]),4,48,check='grid')
