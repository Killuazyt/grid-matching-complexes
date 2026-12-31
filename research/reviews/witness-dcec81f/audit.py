"""Independent finite tests. Give the manuscript, Lean source and emitted Lean file in that order."""
from ast import literal_eval
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations, product, chain
from math import comb
from pathlib import Path
from sys import argv
import re
ms, lean, emitted = (Path(p).read_text() for p in argv[1:])
assert __debug__
def dist(e):
    (a,b),(c,d) = [divmod(x,3) for x in e]
    return abs(a-c)+abs(b-d)
def geom(n):
    return {e for e in combinations(range(3*n),2) if dist(e)==1}
priority = [(0,1),(0,3),(2,3),(1,1),(1,3)]
def key(e):
    a,b = e
    return (a//3, priority.index((a%3,b-a)))
edge = sorted(geom(10),key=key)
idx = {e:i for i,e in enumerate(edge)}
assert len(edge) == 47
def pair(a,b):
    return tuple(sorted((a,b)))
def vertex(x):
    return 3*(int(x[2:].strip('{}'))-1)+'abc'.index(x[0])
def vertseq(row):
    return [vertex(x) for x in re.findall('[abc]_(?:[0-9]|[{]10[}])',row)]
def flipped(v):
    return 3*(v//3) + 2 - v%3
def mark_test(face,n):
    taken = set(chain(*face))
    assert len(taken)==2*len(face)
    free = set(range(3*n))-taken
    assert all(dist(t)!=1 for t in combinations(free,2))
    return tuple(sorted(free))
def simp_test(face):
    assert len(set(chain(*face))) == 2*len(face)
rings,marked = [],[]
for line in (s for s in ms.splitlines() if s.startswith(('| Cycle |', '| Path |'))):
    _,typ,vs,fs,_ = line.split('|')
    v=vertseq(vs)
    if typ.strip()=='Cycle':
        assert len(v)==len(set(v))==8
        v.append(v[0])
    else:
        assert len(v)==len(set(v))==3
    r = [pair(a,b) for a,b in zip(v,v[1:])]
    assert all(e in idx for e in r)
    rings.append(r)
    f = vertseq(fs)
    t = [pair(*f[i:i+2]) for i in range(0,len(f),2)]
    assert t == ([r[0],r[2],r[5]] if len(r)==8 else [r[1]])
    marked += t
assert set(chain(*chain(*rings)))==set(range(30))
assert len(rings) == 5 and len(marked) == 11
uncovered_row = ms.split("The eight vertices", 1)[1].split("$$")[1]
assert tuple(sorted(vertseq(uncovered_row))) == mark_test(marked,10)
print('Free vertices',mark_test(marked,10))
plus = [[idx[e] for e in p] for p in rings]
minus = [[idx[pair(flipped(a),flipped(b))] for a,b in p] for p in rings]
for actual,name in [(plus,'upper'),(minus,'lower')]:
    data = lean.split('def ' + name + ' : List Piece :=',1)[1].split('\n\n',1)[0]
    assert actual == [list(map(int,r.split())) for r in re.findall('(?:ring8|path3)([ 0-9]+)',data)]
triples={tuple(sorted((i,(i+2)%8,(i+5)%8))) for i in range(8)}
triples.update([(0,2,4),(0,4,6),(1,3,5),(1,5,7)])
triorient={tuple('abcdefgh'.index(x) for x in tri.split(',')):int(c)
    for tri,c in re.findall(r'\(\[([a-h,]+)\],(-?1)\)',lean.split('def octagon ',1)[1].split('def path ',1)[0])}
assert triples==set(triorient)
s0 = {(0,):-1,(1,):1}
def boundary(z):
    ret = Counter()
    for t,c in z.items():
        for i in range(len(t)):
            ret[t[:i]+t[i+1:]] += (-1)**i*c
    return ret
assert all(c==0 for c in boundary(triorient).values())
assert all(c==0 for c in boundary(s0).values())
sides = Counter(pair(a,b) for t in triples for a,b in combinations(t,2))
assert len(sides)==18 and set(sides.values())=={2}
for i in range(8):
    link=[set(t)-{i} for t in triples if i in t]
    vs = set.union(*link)
    assert all(sum(v in e for e in link)==2 for v in vs)
    visited = {min(vs)}
    for _ in vs:
        for e in link:
            if visited & e:
                visited |= e
    assert visited==vs
def sign(t):
    return (-1)**sum(a>b for a,b in combinations(t,2))
def assemble(parts):
    z={():1}
    for part in parts:
        tri = triorient if len(part)==8 else s0
        z = {s+tuple(part[i] for i in t):c*d for s,c in z.items() for t,d in tri.items()}
    assert len(z)==6912
    for t in z:
        assert len(t)==11
        simp_test([edge[j] for j in t])
    assert len({frozenset(t) for t in z})==6912
    bd = boundary(z)
    assert len(bd)==38016 and set(bd.values())=={0}
    mark = tuple(chain.from_iterable((r[0],r[2],r[5]) if len(r)==8 else (r[1],) for r in parts))
    assert z[mark]==1
    uncovered = mark_test([edge[j] for j in mark],10)
    assert uncovered[0]==1 and uncovered[-1]<27
    return z,mark
zs,marks = zip(*[assemble(parts) for parts in [plus,minus]])
def evaluate(z,mark):
    return sum(c*sign(t)*sign(mark) for t,c in z.items() if sorted(t)==sorted(mark))
evals = [[evaluate(z,m) for m in marks] for z in zs]
assert evals==[[1,0],[0,1]]
assert 18 in marks[0] and 18 not in set(chain(*minus))
assert 15 in marks[1] and 15 not in set(chain(*plus))
print('Marked tuples',marks,'matrix',evals)
@lru_cache(None)
def words(n):
    if n==0:
        return ['']
    return [l+w for l in '+-I' if n>=(10 if l!='I' else 1) for w in words(n-(10 if l!='I' else 1))]
def expand(word):
    f,s=set(),set()
    c=0
    run=0
    for letter in word:
        if letter=='I':
            run+=1
            t=3*c+run%2
            f.add((t,t+1))
            u=3*c
            s.update([(u,u+1),(u+1,u+2)])
            c+=1
        else:
            run=0
            j='+-'.index(letter)
            def moved(i):
                a,b=edge[i]
                return (a+3*c,b+3*c)
            f.update(map(moved,marks[j]))
            s.update(map(moved,chain(*[plus,minus][j])))
            c+=10
    assert f<=s
    assert len(f)==c+len(word)-word.count('I')
    free=mark_test(f,c)
    if word[-1]!='I':
        assert free[-1]<3*c-3
    return f,s
nwords=npairs=reverse=0
for n in range(3,39):
    ws=words(n)
    nwords+=len(ws)
    assert ws==sorted(ws) and len(set(ws))==len(ws)
    counts=Counter(len(w)-w.count('I') for w in ws)
    ends=Counter(len(w)-w.count('I') for w in ws if w[-1]!='I')
    for j in range(1+n//10):
        assert counts[j]==2**j*comb(n-9*j,j)
        if j:
            assert ends[j]==2**j*comb(n-9*j-1,j-1)
    fs = list(map(expand,ws))
    for (f,s),(g,t) in combinations(fs,2):
        npairs+=1
        assert not f<=t
        reverse += (g<=s)
print('Words, pairs and reversed support inclusions',nwords,npairs,reverse)
assert (nwords, npairs, reverse) == (10186, 6046065, 0)
def subsets(xs):
    for k in range(len(xs)+1):
        yield from combinations(xs,k)
nh=0
for k in range(5):
    vs = range(30,30+k)
    for cross in subsets(list(product(range(27,30),vs))):
        for h in subsets(list(combinations(vs,2))):
            nh+=1
            graph = edge+list(cross+h)
            for m in marks:
                occupied = set(chain(*(edge[i] for i in m)))
                assert [e for e in graph if occupied.isdisjoint(e)]==list(h)
print('Attachment graphs checked',nh)
assert nh == 266377
def decode(mask):
    bits = bin(int(mask,16))[2:][::-1]
    assert len(bits)<=47
    return frozenset(edge[i] for i,b in enumerate(bits) if b=='1')
def compose(deletion,link):
    out=list(deletion)
    for i,c in enumerate(link,1):
        while i>=len(out):
            out.append(0)
        out[i]+=c
    return tuple(out)
def getpoly(text):
    return tuple(literal_eval(text))
steps={'Cells.empty':(frozenset(),(1,))}
counts=Counter()
assert emitted.startswith(lean)
generated=emitted[len(lean):].splitlines()
roots={}
for row,line in enumerate(generated):
    if line.startswith('private theorem'):
        tag,mask,numbers=re.fullmatch(r'private theorem (step_\d+) : Cells (0x[0-9a-f]+) (\[.*\]) :=',line).groups()
        s=decode(mask)
        kind,mask2,item,rest=re.fullmatch(r'  Cells\.(cone|split) (0x[0-9a-f]+) (\d+) \(by decide \+kernel\)(.*)',generated[row+1]).groups()
        assert mask==mask2 and s and edge[int(item)] in s and tag not in steps
        pivot = edge[int(item)]
        conflicts={e for e in s if set(e)&set(pivot)}
        counts[kind]+=1
        if kind=='cone':
            assert conflicts=={pivot} and not rest
            values=()
        else:
            l,r=rest.split()
            d,dp=steps[l]
            a,ap=steps[r]
            assert d==s-{pivot} and d and a==s-conflicts
            values=compose(dp,ap)
        assert values==getpoly(numbers) and (not values or values[0]==0)
        steps[tag]=(s,values)
    if line.startswith('theorem length_'):
        n,n2,coeffs,tag=re.fullmatch(r'theorem length_(\d+) : Cells \(grid (\d+)\) (\[.*\]) := (step_\d+)',line).groups()
        assert n==n2
        gs,poly=steps[tag]
        assert gs==geom(int(n)) and poly==getpoly(coeffs)
        roots[int(n)]=poly
assert counts=={'cone':417,'split':656} and set(roots)==set(range(1,11))
print('Verified generated proofs in plain set model',counts)
exceptions={decode(m):edge[int(i)] for m,i in re.findall(r'\| `([0-9a-f]+)` \| (\d+) \|',ms)}
assert len(exceptions)==4
used=set()
@lru_cache(None)
def hand(s):
    if not s:
        return (1,)
    near={e:{f for f in s if not set(e).isdisjoint(f)} for e in s}
    if s in exceptions:
        used.add(s)
        e=exceptions[s]
        assert e in s and len(s)>1
        return compose(hand(s-{e}), hand(s-near[e]))
    p=min(s,key=lambda e:(len(near[e]),idx[e]))
    neighbors=sorted(near[p]-{p},key=lambda e:(-len(near[e]),idx[e]))
    out=()
    for e in neighbors:
        out=compose(out, hand(s-near[e]))
        s=s-{e}
    assert p in s and s & near[p]=={p}
    return out
assert hand(frozenset(edge))==roots[10]
assert hand.cache_info().misses==147
assert used==set(exceptions)
print('Grouped recurrence matches n=10',hand.cache_info())
def av(coeff):
    return sum((-1)**(k+1)*v for k,v in enumerate(coeff))
@lru_cache(None)
def matchings(vertices):
    if not vertices:
        return (1,)
    v=min(vertices)
    rest=vertices-{v}
    q=matchings(rest)
    for a in rest:
        if dist((v,a))==1:
            q=compose(q,matchings(rest-{a}))
    return q
for n in range(1,11):
    assert hand(frozenset(geom(n)))==roots[n]
    q=matchings(frozenset(range(n*3)))
    assert av(q)==av(roots[n])
    print('n',n,'matchings incl empty',sum(q),'reduced Euler',av(q),'cell polynomial',roots[n])
    if n==10:
        print('Matching polynomial',q)
