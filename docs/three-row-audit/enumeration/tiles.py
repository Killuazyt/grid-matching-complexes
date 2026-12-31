"""Exhaust the elementary 3C_8 + 2P_3 tilings and their distinguishing facets."""
from itertools import combinations, product
vertices=set(range(30))
edges={frozenset((i,j)) for i,j in combinations(vertices,2) if abs(i//3-j//3)+abs(i%3-j%3)==1}
nbrs={i:{j for j in vertices if {i,j} in edges} for i in vertices}

# Break reversal symmetry on paths and dihedral symmetry on cycles.
def walk(p,k):
    if len(p)==k:
        if k==8 and (p[0] not in nbrs[p[-1]] or p[1]>p[-1]):return
        if k==3 and p[0]>p[-1]:return
        yield tuple(p)
    else:
        for i in sorted(nbrs[p[-1]]-set(p)):
            if k==8 and i<p[0]:continue
            yield from walk(p+[i],k)
tiles=sorted(p for i in range(30) for k in [3,8] for p in walk([i],k))
def place(v,ps,ks):
    if not v:
        yield ps
        return
    i=min(v)
    for p in tiles:
        if i in p and len(p) in ks and not set(p)-v:
            new=list(ks)
            new.remove(len(p))
            yield from place(v-set(p),ps+[p],new)

# Cap triangles each extend to a four-edge matching. Only belt triangles
# are candidates for a maximal matching of the whole rectangle.
def facets(p):
    es=[frozenset((i,j)) for i,j in zip(p,p[1:]+p[:1])]
    if len(p)==3:return [frozenset([e]) for e in es[:2]]
    return [frozenset(es[(i+j)%8] for j in (0,2,5)) for i in range(8)]
def good(f):
    unmatched=vertices-set().union(*f)
    assert len(f)==11 and len(unmatched)==8
    return not any(e<=unmatched for e in edges) and not(unmatched&{27,28,29})
def fmt(v):
    return 'ABC'[v%3]+str(v//3+1)
def code(p):
    return ' '.join(fmt(i) for i in p)
def printF(f):
    return ', '.join(sorted(code(sorted(e)) for e in f))
solutions=[]
ntiles=0
for ps in place(vertices,[],[8,8,8,3,3]):
    ntiles += 1
    faces=[frozenset.union(*fs) for fs in product(*(facets(p) for p in ps))]
    valid=[f for f in faces if good(f)]
    if valid:solutions.append((ps,valid,faces))
print('all tilings', ntiles)
print('admissible tilings',len(solutions))
assert len(solutions)==2 and all(len(good_faces)==6 for _,good_faces,_ in solutions)
def reflect(face):
    return frozenset(frozenset(i//3*3 + 2-i%3 for i in e) for e in face)
first=solutions[0][1][0]
second=reflect(first)
assert second in solutions[1][1]
assert first not in solutions[1][2] and second not in solutions[0][2]
assert not any({0,1,2}<=set().union(*f) for _,valid,_ in solutions for f in valid)
print('reflected certificate',printF(second))
for ps,valid,faces in solutions[:12]:
    print(' / '.join(map(code,ps)),'number of distinguished facets',len(valid))
    print(printF(valid[0]))
    print('pairing vs other tilings', [int(valid[0] in f) for _,_,f in solutions])
