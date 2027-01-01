#!/usr/bin/env python3
"""A self-contained integral test of the complete four-column labelled model.

Only the Python standard library is used. No manuscript data or code are loaded.
Run "python3 four_columns.py" to reconstruct the certificate.
"""
from collections import Counter
from itertools import combinations

def add(u, v, scale=1):
    for i, a in v.items():
        b = u.get(i, 0) + scale * a
        if b:
            u[i] = b
        else:
            u.pop(i, None)
    return u

def lin(u, M):
    v = {}
    for j, a in u.items():
        add(v, M[j], a)
    return v

def grid(n):
    return [(i, j) for i, j in combinations(range(3*n), 2)
            if j-i == n or (j-i == 1 and i//n == j//n)]

def matching_faces(E):
    faces = [tuple()]
    for e in E:
        addenda = [s + (e,) for s in faces if all(not set(e).intersection(g) for g in s)]
        faces.extend(addenda)
    return faces

def relative(n):
    E = grid(n)
    return relative_graph(E,((0,n),),{n-1:1,2*n-1:2,3*n-1:4})

def relative_graph(E,base,bits):
    faces = matching_faces(E)
    cells = [s for s in faces if s and s != base]
    ix = {s:i for i,s in enumerate(cells)}
    label = {i:sum(bits.get(j,0) for e in s for j in e)
             for i,s in enumerate(cells)}
    deg = {i:len(s)-1 for i,s in enumerate(cells)}
    d = {i:{ix[face]:(-1)**j for j in range(len(s))
           for face in [s[:j]+s[j+1:]] if face in ix} for i,s in enumerate(cells)}
    return deg, label, d

def check(deg, label, d):
    for i, v in d.items():
        assert not lin(v, d)
        assert all(deg[j]+1 == deg[i] and label[i] & label[j] == label[j] for j in v)

def minimal(deg, label, d):
    B = {i:dict(v) for i,v in d.items()}
    incl = {i:{i:1} for i in B}
    proj = {i:{i:1} for i in B}
    hom = {i:{} for i in B}
    pivots = []
    while True:
        candidate = next(((i,j,c) for i,u in B.items() for j,c in u.items()
                          if abs(c)==1 and label[i]==label[j]), None)
        if candidate is None:
            break
        i,j,c = candidate
        pivots.append(candidate)
        col, lift = B.pop(i), incl.pop(i)
        del B[j],incl[j]
        # Current projection kills i and sends j to j-c*d(i).
        # The homotopy changes j by lifting it through c*i.
        for k,v in proj.items():
            if j in v:
                a=v[j]*c
                add(hom[k],lift,a)
                add(v,col,-a)
            v.pop(i,None)
        for k,v in B.items():
            if j in v:
                a = -v[j]*c
                add(v,col,a)
                add(incl[k],lift,a)
            v.pop(i,None)
    check(deg, label, B)
    verify_map(deg,label,B,incl,deg,label,d)
    verify_map(deg,label,d,proj,deg,label,B)
    assert all(lin(x,proj)=={k:1} for k,x in incl.items())
    for k,x in hom.items():
        assert all(deg[j]==deg[k]+1 and (label[j]&label[k])==label[j] for j in x)
        assert add(lin(x,d),lin(d[k],hom))==add({k:1},lin(proj[k],incl),-1)
    return B, incl, pivots

def model(B):
    """Map a named copy of the proposed state sum to the minimized grid."""
    deg, label, d, phi = {}, {}, {}, {}
    def cell(name,q,mask,bdry,vector):
        assert name not in d
        deg[name],label[name],d[name],phi[name]=q,mask,bdry,vector
        assert lin(vector,B)==lin(bdry,phi), name
    cell('v0',2,0,{}, {484:1,379:-1,349:1})
    cell('v1',2,0,{}, {379:-1,175:-1,349:1})
    cell('v2',2,0,{}, {175:-1})
    cell('x',2,0,{}, {349:-1})
    cell('xb',2,0,{}, {513:-1,379:-1,175:-1,349:1})
    cell('a1',3,3,{'v1':1,'v0':-1},{369:-1})
    cell('a2',3,3,{'v2':1,'v1':-1},{139:1,518:-1})
    cell('b1',3,5,{'v1':1},{668:1})
    cell('b2',3,5,{'v2':1},{689:1})
    cell('g1',3,6,{'v0':1},{733:1,793:-1})
    cell('g2',3,6,{'v1':1},{733:1,739:-1,592:-1,438:-1,289:1,430:1})
    cell('mu',3,3,{'v2':1},{182:1})
    cell('nu',3,6,{'v2':1},{289:1})
    cell('e4',3,4,{'x':1},{793:1})
    cell('e3',3,3,{'x':1},{357:1})
    cell('e1',3,1,{'xb':1},{518:1})
    cell('e6',3,6,{'xb':1},{592:-1,438:-1,289:1,430:1})
    cell('r1',4,7,{'a1':1,'b1':-1,'g1':1},{813:-1})
    cell('r2',4,7,{'a2':1,'b2':-1,'g2':1},{744:1,597:1})
    cell('t',4,7,{'e4':1,'e3':-1},{801:-1})
    cell('tb',4,7,{'e1':1,'e6':-1},{597:-1})
    for S,ids,names in [(3,[391,491,521],['a1','a2','mu','e3','e1']),
                        (6,[430,438,575],['g1','g2','nu','e6','e4'])]:
        # Express each unwanted boundary in a basis consisting of five retained boundaries.
        basis={name:lin(phi[name],B) for name in names}
        inv=inverse(basis)
        for j,k in enumerate(ids):
            vec=add({k:1},lin(lin(B[k],inv),phi),-1)
            cell('J%d.%d'%(S,j+1),3,S,{},vec)
    return deg,label,d,phi

def inverse(M):
    """Invert an integer matrix with named columns by exact rational elimination."""
    from fractions import Fraction
    cols=list(M)
    rows=list(dict.fromkeys(k for v in M.values() for k in v))
    n=len(cols)
    assert len(rows)==n
    A=[[Fraction(M[c].get(r,0)) for c in cols]+[Fraction(r==i) for i in rows] for r in rows]
    for p in range(n):
        k=next(i for i in range(p,n) if A[i][p])
        A[p],A[k]=A[k],A[p]
        A[p]=[v/A[p][p] for v in A[p]]
        for i in range(n):
            if i!=p and A[i][p]:
                a=A[i][p]
                A[i]=[v-a*w for v,w in zip(A[i],A[p])]
    assert all(x.denominator==1 for row in A for x in row)
    return {r:{c:int(A[i][j+n]) for i,c in enumerate(cols) if A[i][j+n]} for j,r in enumerate(rows)}

def verify_map(deg,label,d,g,M,N,D):
    assert g.keys()==d.keys()
    for i,v in g.items():
        assert all(M[j]==deg[i] and N[j]&label[i]==N[j] for j in v),i
        assert lin(d[i],g)==lin(v,D),i

def verify_connectivity():
    # Edges of the 3 by 3 grid are written in row-major order, starting at 1.
    E={10*(u+1)+v+1 for u,v in grid(3)}
    M={47,89,12,56}
    assert M <= E
    def meets(e,g):
        return bool(set(divmod(e,10))&set(divmod(g,10)))
    assert not any(meets(e,g) for e,g in combinations(M,2))
    def link(old,e):
        return {g for g in old if not meets(e,g)}
    def connected(L):
        C={min(L)}
        while True:
            bigger=C|{e for e in L if any(not meets(e,h) for h in C)}
            if bigger==C:
                return C==L
            C=bigger
    old=M.copy()
    for e,neighbors in [
        (14,{89,56}),(23,{47,89,56,14}),(25,{47,89,14}),
        (36,{47,89,12,14,25}),(45,{89,12,23,36}),
        (58,{47,12,14,23,36}),(69,{47,12,14,23,25,45,58}),
        (78,{12,56,14,23,25,36,45,69})]:
        assert link(old,e)==neighbors and connected(neighbors)
        old.add(e)
    assert old==E
    dangerous={(e,h) for e,h in combinations(sorted(E-M),2)
               if not meets(e,h) and not link(link(M,e),h)}
    assert dangerous=={(14,58),(14,69),(25,78)}
    for e,h in dangerous:
        b=23 if e==14 else 36
        assert b in link(link({23,36},e),h) and link(link(M,e),b)
        assert link(link(M,h),b)
    print('All eight link lists pass. Exceptional pairs in the alternative proof:',sorted(dangerous))
    for n in (1,2,3):
        deg,label,d=relative(n)
        T,_,_=minimal(deg,{k:0 for k in d},d)
        assert not any(T.values()) and Counter(deg[k] for k in T)=={n-1:(1,2,5)[n-1]}
    print('M1, M2, M3 have the predicted free reduced homology.')

def verify():
    verify_connectivity()
    # Independent check of the H_1 input to the final corollary.
    kd,kl,kb = relative_graph(list(combinations(range(7),2)),((0,1),),{})
    check(kd,kl,kb)
    K,_,_=minimal(kd,kl,kb)
    from math import gcd
    assert Counter(kd[i] for i in K)=={1:1,2:21}
    assert gcd(*(x for u in K.values() for x in u.values()))==3
    print('K7 reduced H1 is Z/3. Its remaining 1 by 21 differential has entries of gcd 3.')
    deg,label,d = relative(4)
    assert Counter(deg.values())=={0:16,1:102,2:267,3:302,4:123,5:11}
    check(deg,label,d)
    B,incl,pivots = minimal(deg,label,d)
    assert len(pivots)==397
    a,b,C,phi=model(B)
    check(a,b,C)
    psi=inverse(phi)
    verify_map(a,b,C,phi,deg,label,B)
    verify_map(deg,label,B,psi,a,b,C)
    assert all(lin(v,psi)=={k:1} for k,v in phi.items())
    assert all(lin(v,phi)=={k:1} for k,v in psi.items())
    lift={k:lin(v,incl) for k,v in phi.items()}
    verify_map(a,b,C,lift,deg,label,d)
    print('Relative cells before cancellation:',len(d),sorted(Counter(deg.values()).items()))
    print('Equal-label integral unit cancellations:',len(pivots))
    print('Cells after cancellation:',len(B),sorted(Counter(deg[i] for i in B).items()))
    print('Projection, inclusion and the full labelled homotopy identity passed.')
    print('Both directions of the labelled isomorphism and the lift to relative chains passed.')
    print('Named state generators -> minimized grid chains')
    for i,v in phi.items():
        print(i, v)
    for S in range(8):
        DS={k:dict(v) for k,v in C.items() if b[k]&S==b[k]}
        HS,_,_=minimal(a,{k:0 for k in DS},DS)
        assert not any(HS.values())
        nonzero=Counter(a[k] for k in HS)
        assert nonzero==[{2:5},{2:4},{2:5},{3:3},{2:4},{2:1},{3:3},{3:9}][S]
        print('mask',S,'free reduced homology by dimension',dict(nonzero))
if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Run without optimization to enable checks")
    verify()
