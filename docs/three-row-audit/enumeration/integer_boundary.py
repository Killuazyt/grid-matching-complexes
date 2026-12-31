"""Run after descending.cpp. Read the reachable graph and evaluate signed
Morse paths in the integers using Python arbitrary-precision arithmetic.
Optionally pass the independent SCOPE descending_mod2.txt to compare modulo 2.
"""
from pathlib import Path
from hashlib import sha256
import sys
sys.setrecursionlimit(8000)

cols=[]
rows=[]
up={}
for line in open('descending_graph.txt'):
    if line.startswith('D '):
        continue
    kind, face, *rest = line.split()
    f=int(face)
    if kind=='C':
        cols.append(f)
    elif kind=='R':
        rows.append(f)
    else:
        assert kind=='U' and f not in up
        bit=1<<int(rest[0])
        assert not f & bit
        up[f]=bit
assert cols==sorted(set(cols)) and rows==sorted(set(rows))
assert not set(cols).intersection(up)
assert len(cols)==301 and len(rows)==30
# In the oriented simplex, deleting bit b has sign (-1)^position, counted from zero.
# Let p be the signed projection to critical faces modulo downward partners.
# For f paired up to u by insertion of b, the equation p(boundary(u))=0
# expresses p(f) in terms of the other facets. Its own incidence is a unit.
cache={f:((i,1),) for i,f in enumerate(cols)}
active=set()
max_abs=0
max_depth=0

def project(f):
    global max_abs, max_depth
    if f in cache:
        return cache[f]
    if f not in up:
        return ()
    assert f not in active
    active.add(f)
    max_depth=max(max_depth,len(active))
    b=up[f]
    sign=-1 if bin(f & (b-1)).count("1")%2 else 1
    row=boundary(f|b,skip=b)
    result=tuple((i,-sign*c) for i,c in row.items() if c)
    cache[f]=result
    if result:
        max_abs=max(max_abs,max(abs(c) for _,c in result))
    active.remove(f)
    return result

def boundary(u,skip=0):
    result={}
    incidence=1
    bits=u
    while bits:
        b=bits & -bits
        if b!=skip:
            for i,c in project(u ^ b):
                result[i]=result.get(i,0)+incidence*c
        incidence=-incidence
        bits ^= b
    return result

A={}
for f in rows:
    row=boundary(f)
    A[f]=[row.get(i,0) for i in range(len(cols))]
assert len(cache)==len(cols)+len(up)
print("relations",len(up),"depth",max_depth,"max projection coefficient",max_abs)
output=''.join(str(f)+' '+' '.join(map(str,A[f]))+'\n' for f in rows)
Path('descending_integer.txt').write_text(output)
Path('descending_columns.txt').write_text(''.join(str(f)+'\n' for f in cols))
print("sha256",sha256(output.encode()).hexdigest())
from collections import Counter
print("frequencies",Counter(c for row in A.values() for c in row))
if len(sys.argv)>1:
    reference=Path(sys.argv[1]).read_text()
    binary=''.join(str(f)+' '+''.join(str(c%2) for c in A[f])+'\n' for f in rows)
    assert binary.splitlines()==reference.splitlines()
    print("exact agreement with archived rows modulo 2")
