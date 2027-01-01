"""Independent small-grid checks using oriented simplices over the integers."""
from itertools import combinations
from collections import Counter

S = (1, 2, 4)
G1 = {"x":"ab","y":"bc"}
G2 = {**G1,"u":"aA","v":"bB","w":"cC","p":"AB","q":"BC"}
G3 = {**G2, "h1":"AD","h2":"BE","h4":"CF","t3":"DE","t6":"EF"}


def faces(G):
    names = list(sorted(G))
    def generate(prefix, used, start):
        yield prefix
        for i in range(start,len(names)):
            key = names[i]
            if not used.intersection(G[key]):
                yield from generate(prefix+(key,),used.union(G[key]),i+1)
    return set(generate((),set(),0))


def canonical(order):
    assert len(order)==len(set(order))
    return tuple(sorted(order)), (-1)**sum(x>y for i,x in enumerate(order) for y in order[i+1:])


def linear(*terms):
    v = {}
    for coeff, w in terms:
        for a,b in w.items():
            v[a]=v.get(a,0)+b*coeff
            if not v[a]:
                del v[a]
    return v


def simplex(*args):
    k, sign = canonical(args)
    return {k:sign}


def boundary(c):
    return linear(*[(sign*(-1)**i,{e[:i]+e[i+1:]:1}) for e,sign in c.items() for i in range(len(e))])


def cone(apex,c):
    return linear(*[(sign,simplex(apex,*e)) for e,sign in c.items()])


def path(z):
    return linear(*[(1,simplex(i,j)) for i,j in zip(z,z[1:])])


def diff(a,b):
    return linear((1,a),(-1,b))


def collapse(K,s,t):
    s,t=tuple(sorted(s)),tuple(sorted(t))
    assert len(t)+1==len(s) and t in K and s in K
    assert [a for a in K if len(a)>len(t) and set(t)<=set(a)]==[s]
    K.remove(s)
    K.remove(t)


def allowed(K,G,endpoints):
    return {f for f in K if all(not set(G[e]).intersection(endpoints) for e in f)}


def theta():
    M2=faces(G2)
    U={r:allowed(M2,G2,c) for r,c in zip(S,'ABC')}
    trees={1:'yqxwv',2:'xwuy',4:'xpyuv'}
    for r,w in trees.items():
        assert U[r]=={(),*((x,) for x in w),*path(w)}
    expected={(1,2):'xwy',(2,4):'xyu',(1,4):'xyv'}
    for pair,w in expected.items():
        common=U[pair[0]] & U[pair[1]]
        assert {x[0] for x in common if len(x)==1}==set(w)
        assert {x for x in common if len(x)>1}=={(1,2):{('w','x')},(2,4):{('u','y')},(1,4):set()}[pair]
    for triangle,edge in [('xwp','wp'),('yuq','uq'),('uvw','uw')]:
        collapse(M2,triangle,edge)
    assert {e for e in M2 if len(e)>1}==set(path('xpy')) | set(path('xqy')) | set(path('xwvuy'))
    def word(w):
        w=w.replace('wu','wvu').replace('uw','uvw')
        return ''.join({'xp':'A','xq':'B','px':'a','qx':'b'}.get(i+j,'') for i,j in zip(w,w[1:]))
    assert [word(w) for w in ['xqy','xwuy','xpy','xwv','xpyuv']]==['B','','A','','A']
    print('Two-column path comparisons: B, A^-1, BA^-1, A^-1.')


def raw_cycles():
    Pa,Pb,P0=map(path,['xpy','xqy','xwvuy'])
    A,B=diff(Pa,P0),diff(Pb,P0)
    v0,v1=diff(P0,Pa),diff(Pb,Pa)
    def disk(i,j,pi,pj):
        assert pi[0]==pj[0]=='x' and pi[-1]==pj[-1]
        h,k='h'+str(i),'h'+str(j)
        rel=diff(simplex(h,k,'x'),simplex(h,k,pi[-1]))
        return linear((1,rel),(1,cone(h,path(pi))),(-1,cone(k,path(pj))))
    R=simplex('w','u','v')
    alpha=linear((1,disk(1,2,'xqy','xwuy')),(1,R))
    gamma=diff(disk(2,4,'xwuy','xpy'),R)
    b0=disk(1,4,'xwv','xpyuv')
    b1=disk(1,4,'xqy','xpy')
    mu,nu=cone('t3',v1),cone('t6',v1)
    assert boundary(alpha)==diff(v1,v0)
    assert boundary(gamma)==boundary(b0)==v0
    assert boundary(mu)==boundary(nu)==boundary(b1)==v1
    triple=diff(simplex('h1','h2','h4','x'),simplex('h1','h2','h4','y'))
    assert boundary(triple)==linear((1,alpha),(-1,b1),(1,gamma))
    a0=diff(mu,alpha)
    w0=diff(gamma,a0)
    C={'A0':w0,'A1':diff(diff(nu,mu),w0),'A-1':diff(b0,gamma),
       'J3':diff(cone('t3',v0),a0),'J6':diff(cone('t6',v0),gamma)}
    out=[(G1,{'Z':diff(simplex('y'),simplex('x'))}),(G2,{'A':A,'B':B}),(G3,C)]
    for G,basis in out:
        K=faces(G)
        for c in basis.values():
            assert not boundary(c) and set(c)<=K
    print('Verified all oriented three-column disks and the horizontal triple relation.')
    return out


def eval_on(chain,cochain):
    return sum(r*cochain.get(k,0) for k,r in chain.items())


def detectors(C):
    K=sorted(faces(G3))
    def mask(t):
        return sum(r for r,c in zip(S,'DEF') if any(c in G3[e] for e in t))
    def plus(*terms):
        return linear(*[(1,t) for t in terms])
    z=simplex
    res={
        'A0':(4,diff(z('t3','p','y'),plus(z('t3','h4','x'),z('t3','h4','p'))),z('p','y')),
        'A1':(1,plus(z('t6','x','q'),z('t6','h1','y'),z('t6','h1','q')),z('x','q')),
        'A-1':(2,linear((-1,z('h1','h4','v'))),diff(plus(z('w','u'),z('v','u')),z('h4','v'))),
        'J3':(4,plus(z('t3','w','v'),z('t3','w','u')),{}),
        'J6':(1,plus(z('t6','v','u'),z('t6','w','u')),{})
    }
    for i,(r,a,b) in res.items():
        assert set(a)<=set(K) and set(b)<=set(K)
        assert all(mask(t)&(7-r)==7-r for t in a)
        assert all(not(mask(t)&r) for t in b)
        for t in K:
            if len(t)==4:
                assert not eval_on(boundary({t:1}),a)
            if i.startswith('A') and len(t)==3 and not mask(t)&r:
                assert a.get(t,0)==eval_on(boundary({t:1}),b),(i,t)
        assert all(eval_on(z,a)==int(i==j) for j,z in C.items())
    print('Verified the five raw dual cocycles, support masks, and three primitives.')
    return res


def extend_grid(n,G,F):
    names={1:'abc',2:'ABC',3:'DEF'}[n]
    return {**G,**{'#'+str(r)+str(j):names[S.index(r)]+str(j) for r,j in F}}


def pairs(F):
    return [(r,s) for (r,a),(s,b) in combinations(sorted(F),2) if r!=s and a!=b]


def survivors(n,F):
    used={r for r,_ in F}
    P=pairs(F)
    involved={r for pair in P for r in pair}
    if n==1:
        return {'Z'} if not {1,4}<=involved else set()
    if n==2:
        return {i for i,r in [('A',4),('B',1)] if r not in involved}
    out={i for i,r in [('A0',4),('A1',1),('A-1',2)] if r not in involved}
    return out | {i for i,r in [('J3',4),('J6',1)] if r not in used}


def extend_cochain(F,r,a,b):
    c=a.copy()
    for t,j in F:
        if t==r:
            c.update(cone('#'+str(r)+str(j),b))
    return c


def reduce_vector(v,B):
    v=v.copy()
    while True:
        p=next((t for t in v if t in B),None)
        if p is None:
            return v
        m=v[p]
        for t,x in B[p].items():
            q=v.get(t,0)-m*x
            if q:
                v[t]=q
            else:
                v.pop(t,None)


def saturate(vectors,B):
    todo=list(vectors)
    while todo:
        size=len(todo)
        postponed=[]
        for w in todo:
            v=reduce_vector(w,B)
            if not v: continue
            p=next((t for t in v if abs(v[t])==1),None)
            if p is None: postponed.append(v)
            else: B[p]={t:x*v[p] for t,x in v.items()}
        assert len(postponed)<size
        todo=postponed


def check_board(n,G,C,F,res):
    K=faces(extend_grid(n,G,F))
    new=survivors(n,F)
    B={}
    d=[boundary({t:1}) for t in sorted(K) if len(t)==n+1]
    saturate(d,B)
    rank=len(B)
    for i,z in C.items():
        assert bool(reduce_vector(z,B))==(i in new),(n,F,i)
    saturate([C[i] for i in sorted(new)],B)
    assert len(B)==rank+len(new)
    if not F:
        lower={}
        saturate((boundary({t:1}) for t in sorted(K) if len(t)==n),lower)
        assert len(lower)+len(B)==sum(len(t)==n for t in K)
    if n==3:
        for i in new:
            c=extend_cochain(F,*res[i])
            assert set(c)<=K and all(not eval_on(z,c) for z in d)
            assert all(eval_on(z,c)==int(j==i) for j,z in C.items())
    return K


def collapse_plan():
    K=faces(G3)
    plan={}
    for rows in [(1,2),(1,4),(2,4),(1,),(2,),(4,)]:
        level=allowed(K,G3,''.join('DEF'[S.index(r)] for r in rows))
        top=5-len(rows)
        pairs=[]
        while any(len(t)==top for t in level):
            choices=Counter(t[:i]+t[i+1:] for t in level if len(t)==top for i in range(top))
            free=min(u for u in choices if choices[u]==1)
            t,=[t for t in level if len(t)==top and set(free)<=set(t)]
            collapse(level,t,free)
            pairs.append((t,free))
        plan[rows]=pairs
    print('Lifted collapse sizes by row tuple:',{k:len(v) for k,v in plan.items()})
    return plan


def collapse_board(K,plan):
    L=K.copy()
    for m in [2,1]:
        for sigma in sorted(t for t in L if len(t)==m and all(x.startswith('#') for x in t)):
            for a,b in plan[tuple(int(x[1]) for x in sigma)]:
                collapse(L,sigma+a,sigma+b)
    assert max(map(len,L))<=4
    return L


def test(width=4):
    theta()
    data=raw_cycles()
    res=detectors(data[-1][1])
    plan=collapse_plan()
    board=[(r,j) for r in S for j in range(width)]
    kept={}
    arrows=0
    for n,(G,C) in enumerate(data,1):
        hist=Counter()
        for bits in range(1<<len(board)):
            F=frozenset(x for i,x in enumerate(board) if bits&(1<<i))
            K=check_board(n,G,C,F,res)
            alive=survivors(n,F)
            hist[len(alive)]+=1
            if n==3 and alive:
                kept[F]=collapse_board(K,plan)
                for x in F:
                    E=F-{x}
                    assert kept[E]<=kept[F]
                    assert alive<=survivors(n,E)
                    for i in alive:
                        old=extend_cochain(E,*res[i])
                        larger=extend_cochain(F,*res[i])
                        assert old=={t:v for t,v in larger.items() if t in kept[E]}
                    arrows+=1
        print(f'n={n}: verified {sum(hist.values())} raw boards. Image rank histogram {dict(sorted(hist.items()))}.')
    print(f'Checked {arrows} inclusions between {len(kept)} nonzero three-column image boards.')


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without optimization to enable checks")
    test()
