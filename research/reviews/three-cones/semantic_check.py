"""Finite independent reconstruction of the actual full-column maps.

Run with python3 semantic_check.py from the report directory. Uses only
the standard library and the frozen tables. A separate check compares their
name keys with ColumnModels.lean. Assertions required.
No evaluation of generated Lean or project Python code.
"""
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path
import re

if not __debug__:
    raise RuntimeError("enable assertions")
src = (Path(__file__).resolve().parent / "../../../formalization/lean/ThreeColumnData.lean").read_text()
roles = "XYZWB"
ends = {**{x: (x,x) for x in roles}, "J": ("Y","Z"), "Q": ("Z","Y"),
        "K": ("Y","Y"), "M": ("W","B"), "I": ("B","W")}


def parse(tag):
    block = src.split("namespace "+tag+"\n")[1].split("end "+tag+"\n")[0]
    names = {}
    for o, words in re.findall(r"-- (\w) in order starting at type 1\n((?:--   [^\n]+\n)+)", block):
        ns = words.replace("--","").split()
        assert len(set(ns)) == len(ns) < 100
        names[o] = {i:s for i,s in enumerate(ns,1)}
    layers = {}
    for num, arrows, cells in re.findall(r"def p(\d+) : Layer :=\s*⟨\[(.*?)\],\s*\[(.*?)\]⟩", block, re.S):
        a = re.findall(r"⟨\.(\w), (\d+), (\d+), (true|false)⟩", arrows)
        assert len(a) == arrows.count("⟨") and int(num) not in layers
        layers[int(num)] = (list(map(int,cells.split(","))) if cells.strip() else [],
                            [(x,int(i),int(j),1 if sg=="false" else -1) for x,i,j,sg in a])
    assert len(layers) == block.count(": Layer :=")
    # Check all ranges in the actual dispatch tree against the p-number labels.
    lines = iter(line.strip() for line in block.split("fun c =>")[1].splitlines() if line.strip())
    keys = set()
    def visit(low, high):
        line = next(lines)
        match = re.fullmatch(r"if c < (\d+) then", line)
        if match:
            middle = int(match[1])
            assert low < middle < high
            visit(low,middle)
            assert next(lines) == "else"
            visit(middle,high)
        else:
            k, leaf = map(int, re.fullmatch(r"if c == (\d+) then p(\d+) else ⟨\[\], \[\]⟩",line).groups())
            assert low <= k == leaf < high
            keys.add(k)
    visit(0,375)
    assert next(lines,None) is None and keys == layers.keys()
    return names,layers


def compare_keys(books):
    # The reconstruction uses the data file's printed keys. Separately
    # compare every entry with the executable dictionary expressions.
    model = (Path(__file__).resolve().parent / "../../../formalization/lean/ColumnModels.lean").read_text()
    raw = model.split("def dictionary ")[1].split("theorem dictionaries")[0]
    formal = {(f,o):[s.strip() for s in ns.split(",")]
              for f,o,ns in re.findall(r"\| \.(\w+), (\w+) =>\s*\[([^]]*)\]",raw)}
    aliases = {"L":"left","R":"right","r":"rel","rL":"relL","rR":"relR",
               "u.3":"u3","u.6":"u6","y.3":"y3","y.6":"y6"}
    def symbol(s,cone):
        if s in aliases:
            return aliases[s]
        if "." not in s:
            return s
        m,rest = s.split(".",1)
        if cone or "." in rest:
            arg = "("+symbol(rest,False)+")" if "." in rest else symbol(rest,False)
            return "ver "+m+" "+arg
        return "hor "+m+" "+symbol(rest,False)
    domains = dict(zip(roles,("source","raw","reduced","cones","result")))
    seen = set()
    for tag,(names,_) in books.items():
        f = tag[6:] if tag.startswith("Single") else tag[0]
        if f=="C0":
            f = "Czero"
        for role,seq in names.items():
            k = f,domains[role]
            assert formal[k]==[symbol(s,role=="W") for s in seq.values()],k
            seen.add(k)
    assert len(seen)==33 and seen==formal.keys()


def key(d,n,i,j):
    a,b = sorted((i,j))
    def cap(g):
        return g if g<2 else 2+(g-2)%d
    return 125*((i<j)+2*(i>j))+25*cap(a)+5*cap(max(0,b-a-1))+cap(n-1-b)


def decode(book,n,d,seen):
    names,layers = book
    basis = {o:{} for o in roles}
    maps = {x:Counter() for x in ends}
    live = {}
    for i in range(n):
        for c in layers.get(key(d,n,i,i),([],[]))[0]:
            o = roles[c//10000]
            name = i,names[o][c//100%100]
            assert name not in basis[o] and (i,c) not in live
            live[i,c] = o,name
            basis[o][name] = (c//10%10,c%10)
    for i in range(n):
        for j in range(n):
            k = key(d,n,i,j)
            seen.add(k)
            cells, arrows = layers.get(k,([],[]))
            assert i==j or not cells
            for x,r,c,sg in arrows:
                R,rr = live[i,r]
                C,cc = live[j,c]
                assert (R,C)==ends[x]
                qr,mr = basis[R][rr]
                qc,mc = basis[C][cc]
                assert mr & mc == mr and qr-qc == (-1 if x in roles else int(x=="K"))
                maps[x][rr,cc] += sg
    return basis,maps


# A named complex consists of a basis indexed by (site, local name) and a
# sparse integer matrix indexed by (target, source).
def add(X,i,name,q,m,*faces):
    A,D = X
    assert (i,name) not in A
    A[i,name] = q,m
    for r,sg in faces:
        assert (r,(i,name)) not in D
        D[r,(i,name)] = sg


def state(f,k=0,shift=0):
    X = {},{}
    def put(*args):
        i,t,q,m,*faces = args
        add(X,i,t,q+shift,m,*faces)
    if f in ("J7","J3","D","E","G") or (f=="C" and not k):
        if f=="E":
            put(0,"5",0,5)
            put(0,"6",0,6)
            put(0,"e",1,7,((0,"6"),1),((0,"5"),-1))
        else:
            put(0,"p",0,{"J7":7,"J3":3,"C":3}.get(f,0))
            if f=="C":
                put(0,"z",1,7,((0,"p"),1))
            if f in ("D","G"):
                edges = [4,3] if f=="D" else [1,2,6]
                for a in edges:
                    put(0,str(a),1,a,((0,"p"),1))
                put(0,"r",2,7,((0,str(edges[0])),1),((0,str(edges[-1])),-1))
        return X
    r = k%3
    if f=="C":
        first = [2,4,1][r]
        colors = [1,2,4]*((k+5)//3)
        colors = colors[colors.index(first):][:k]
        for i,c in enumerate(colors):
            put(i,"v",0,c)
            if i:
                put(i,"e",1,c|colors[i-1],((i,"v"),1),((i-1,"v"),-1))
        a = next(i for i,c in enumerate(colors) if c!=2)
        put(a,"z",1,7,((a,"v"),1))
        return X
    p = (2*k+1)//3
    l = int(r==1)
    A = f=="A"
    for i in range(0 if A else l,p+1):
        put(i,"v",0,2 if A and l and i==0 else 0)
    for i in range(1 if A else l,p+1):
        faces = [((i,"v"),1)]
        if i and (A or i>l):
            faces.append(((i-1,"v"),-1))
        put(i,"a",1,3 if A else 1,*faces)
    for i in range(0 if r==2 else 1,p+1):
        put(i,"b",1,5 if A else 2,((i,"v"),1))
    for i in range(1,p+(1 if A else 2)):  # gamma_i at i-1
        if not A and i==l:
            put(i-1,"g",1,5)
        else:
            put(i-1,"g",1,6 if A else 4,((i-1,"v"),1))
    for i in range(1,p+1):
        put(i,"r",2,7,((i,"a"),1),((i,"b"),-1),((i-1,"g"),1))
    if A:
        put(p,"mu",1,3,((p,"v"),1))
        put(p,"nu",1,6,((p,"v"),1))
    else:
        put(l,"L",1,6,((l,"v"),1))
        put(p,"R",1,3,((p,"v"),1))
        put(l,"rL",2,7,((l,"a"),1),((l,"L"),-1))
        put(p,"rR",2,7,((p,"g"),1),((p,"R"),-1))
    return X


def output(f,k):
    if f=="J7":
        return state("A")
    if f in ("J3","E"):
        X = state("D" if f=="J3" else "G")
        add(X,0,"extra",1,6 if f=="J3" else 3)
        return X
    if f=="D":
        return state("E",shift=2)
    if f=="G":
        X = state("B",shift=1)
        add(X,0,"y",2,3)
        add(X,0,"u",3,7,((0,"y"),1))
        return X
    X = state(f,k+1,1)
    if f=="C":
        extras = [i for (i,t),(q,m) in X[0].items() if t=="v" and m!=2 and (i,"z") not in X[0]]
        assert len(extras)==(2*k)//3
        for i in extras:
            add(X,i,"extra",2,7)
    else:
        ordinary = sorted(i for (i,t),(q,m) in X[0].items() if t=="v" and m==0)
        assert len(ordinary)==(2*k+2)//3+1
        for m in [3,6]:
            for i in (ordinary[1:] if f=="B" and m==6 else ordinary[:-1]):
                add(X,i,"y."+str(m),2,m)
                if f=="B":
                    add(X,i,"u."+str(m),3,7,((i,"y."+str(m)),1))
    return X


def column(X,horizontal=True,vertical=True):
    # Direct enumeration with orientation (optional vertical, old cell, new horizontals).
    # Deletion signs include the number of earlier entries in that ordered list.
    bd = defaultdict(list)
    for (a,b),v in X[1].items():
        bd[b].append((a,v))
    raw = {},{}
    for x,(q,m) in X[0].items():
        for size in range(4 if horizontal else 1):
            for edges in combinations((1,2,4),size):
                h = sum(edges)
                if m & h:
                    continue
                for v in ([0,3,6] if vertical else [0]):
                    if v & (h if horizontal else m):
                        continue
                    def tag(t,h=h,v=v):
                        return t[0],(str(v)+"." if v else "")+(str(h)+"." if horizontal else "")+t[1]
                    sv = -1 if v else 1
                    faces = [(tag(a),sv*sg) for a,sg in bd[x]]
                    faces.extend((tag(x,h-e),sv*(-1)**(q+j)) for j,e in enumerate(edges))
                    if v:
                        faces.append((tag(x,h,0),1))
                    add(raw,*tag(x),q+size+bool(v),v|(h if horizontal else m),*faces)
    return raw


def reduced(f,k):
    Y = state(f,k+1,1)
    A = {a:t for a,t in Y[0].items() if a[1] not in {"mu","nu","L","R","rL","rR","z"}}
    D = {(r,c):v for (r,c),v in Y[1].items() if c in A}
    assert all(r in A for r,c in D)
    return A,D


def setup(f,k):
    split = f in "AB" or f=="C" and k>0
    tag = f+str(k%3) if split else "Single"+("C0" if f=="C" else f)
    n = (2*k+1)//3+2 if f in "AB" else k+1 if f=="C" else 1
    d = 3 if split and f=="C" else 1
    X = state(f,k)
    T = column(X)
    out = output(f,k)
    if split:
        Z = reduced(f,k)
        return tag,n,d,(X,column(X,vertical=False),Z,column(Z,horizontal=False),out),T,out
    return tag,n,d,(X,T,out,({},{}),({},{})),T,out


def product(A,B):
    left = defaultdict(list)
    for (r,t),u in A.items():
        left[t].append((r,u))
    C = Counter()
    for (t,c),v in B.items():
        for r,u in left[t]:
            C[r,c] += u*v
    return {key:v for key,v in C.items() if v}


def lift(A,source,odd_sign=1):
    # Degree-zero maps use +1 on verticals. Homotopies use -1.
    ext = dict(A)
    for ((i,r),(j,c)),w in A.items():
        for m in (3,6):
            if not (source[j,c][1] & m):
                prefix = str(m)+"."
                ext[(i,prefix+r),(j,prefix+c)] = odd_sign*w
    return ext


def typed(A,R,C,degree):
    for r,c in A:
        qr,mr = R[r]
        qc,mc = C[c]
        assert qr-qc==degree and not mr & ~mc


def idmat(X):
    return {(a,a):1 for a in X}


def restricted(A,R,C):
    return {(r,c):v for (r,c),v in A.items() if r in R and c in C}


def retract(T,out,F,G,H):
    for U in range(8):
        R,S = [{a:t for a,t in V.items() if not t[1]&~U} for V in (T[0],out[0])]
        d,e = restricted(T[1],R,R),restricted(out[1],S,S)
        f,g,h = restricted(F,R,S),restricted(G,S,R),restricted(H,R,R)
        assert not product(d,d) and not product(e,e)
        assert product(d,f)==product(f,e) and product(e,g)==product(g,d)
        assert product(g,f)==idmat(S)
        total = Counter(product(f,g))
        total.update(product(d,h))
        total.update(product(h,d))
        assert {k:v for k,v in total.items() if v}==idmat(R)
        assert not product(h,f) and not product(g,h) and not product(h,h)


def terminal(X,f,k):
    # Forget labels, cancel unit pivots over Z and count remaining generators.
    V,D = X[0].copy(),X[1].copy()
    assert not product(D,D)
    while D:
        a,b = next((r,c) for (r,c),v in D.items() if abs(v)==1)
        inv = D[a,b]
        row = {c:v for (r,c),v in D.items() if r==a and c!=b}
        col = {r:v for (r,c),v in D.items() if c==b and r!=a}
        del V[a],V[b]
        D = {(r,c):v for (r,c),v in D.items() if r in V and c in V}
        for r,y in col.items():
            for c,x in row.items():
                w = D.get((r,c),0)-inv*x*y
                if w:
                    D[r,c] = w
                else:
                    D.pop((r,c),None)
    expect = {1:(2*k+2)//3+1} if f in "AB" else {} if f in "CD" else {1:1} if f=="G" else {0:1}
    assert dict(Counter(q for q,m in V.values())) == expect


def check():
    jobs = [(f,k) for f in "AB" for k in [*range(9),24,25,26]]
    jobs += [("C",k) for k in [*range(14),29,30,31]]
    jobs += [(f,0) for f in ["J7","J3","D","E","G"]]
    books,seen = {},defaultdict(set)
    total = 0
    for f,k in jobs:
        tag,n,d,models,T,out = setup(f,k)
        if tag not in books:
            books[tag] = parse(tag)
        basis,maps = decode(books[tag],n,d,seen[tag])
        for role,(b,matrix) in zip(roles,models):
            assert b==basis[role] and matrix==dict(maps[role]),(f,k,role)
        terminal(models[0],f,k)
        if tag.startswith("Single"):
            F,G,H = (maps[t] for t in "JQK")
        else:
            F = product(lift(maps["J"],basis["Z"]),maps["M"])
            G = product(maps["I"],lift(maps["Q"],basis["Y"]))
            H = lift(maps["K"],basis["Y"],-1)
        typed(T[1],T[0],T[0],-1)
        typed(F,T[0],out[0],0)
        typed(G,out[0],T[0],0)
        typed(H,T[0],T[0],1)
        retract(T,out,F,G,H)
        total += len(T[0])
        if f=="A" and k==0:
            # Negative control. Omitting the odd sign should violate dH+Hd.
            bad = lift(maps["K"],basis["Y"],1)
            x = (0,"3.0.v")
            defect = sum(A.get((x,x),0) for A in (
                product(F,G),product(T[1],bad),product(bad,T[1]))) - 1
            assert defect == -2
    assert len(books)==15
    compare_keys(books)
    for tag,(_,layers) in books.items():
        # At most 3 capped gaps and 2 marks. For A/B allow one more site
        # to restore the parity of actual sizes if some gap was capped.
        d = 1
        if tag.startswith("Single"):
            admitted = legal = [1]
        elif tag[0]=="C":
            d = 3
            admitted = legal = [n for n in range(2,15) if (n-1)%3==int(tag[1])]
        else:
            m = 2 + int(tag[1]!="0")
            admitted,legal = range(m,10),range(m,10,2)
        def patterns(lengths):
            return {key(d,n,i,j) for n in lengths for i in range(n) for j in range(n)}
        assert set(layers)==patterns(admitted),tag
        assert seen[tag]==patterns(legal),tag
    print(f"{len(jobs)} transitions, {len(jobs)*8} restrictions, {total} full raw generators")
    print(f"{len(books)} books, {sum(len(x[1]) for x in books.values())} explicit layers, "
          f"{sum(map(len,seen.values()))} reached by actual states")
    print("Direct models and full integral retractions agree. Reversed homotopy sign rejected at A_0.")


if __name__=="__main__":
    check()
