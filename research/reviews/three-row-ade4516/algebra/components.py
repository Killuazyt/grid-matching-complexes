"""Graph-only verification by component caching, independent of the state transitions.
All degrees below are the sizes of matchings. No state names, ranks, or strip
recurrences occur in transfer or terminal reduction.
"""
from audit import Chain,Counter,lru_cache,series
from time import monotonic
import sys

def from_shape(key):
    X=Chain()
    for i,(q,s,d) in enumerate(key): X.cell(i,q,s,dict(d))
    return X

def split(X):
    nbr={g:set(w) for g,w in X.d.items()}
    for g,w in X.d.items():
        for z in w: nbr[z].add(g)
    todo=set(nbr)
    classes=Counter()
    while todo:
        u=todo.pop()
        block=[u]
        for g in block:
            for z in nbr[g]:
                if z in todo:
                    todo.remove(z)
                    block.append(z)
        block.sort()
        relabel={g:i for i,g in enumerate(block)}
        shift=min(X.cells[g][0] for g in block)
        shape=tuple((X.cells[g][0]-shift,X.cells[g][1],tuple(sorted((relabel[z],a) for z,a in X.d[g].items()))) for g in block)
        classes[shape,shift]+=1
    return classes

def edge(X,e,forget):
    count=max(X.cells,default=-1)+1
    fresh={}
    for v,(q,s) in X.cells.items():
        if not s&e:
            fresh[v]=count
            count+=1
    for v,u in fresh.items():
        q,s=X.cells[v]
        w={v:1}
        w.update((fresh[z],-a) for z,a in X.d[v].items())
        X.cell(u,q+1,s|e,w)
    X.cells={v:(q,s&~forget) for v,(q,s) in X.cells.items()}
    X.reduce(fifo=True)
    X.check()

@lru_cache(None)
def transfer(shape,reverse):
    X=from_shape(shape)
    if not reverse:
        for e,d in [(9,1),(18,2),(24,0),(36,4),(48,0)]: edge(X,e,d)
    else:
        for e,d in [(6,0),(36,4),(3,0),(18,2),(9,1)]: edge(X,e,d)
    assert all(s&7==0 for q,s in X.cells.values())
    X.cells={v:(q,s>>3) for v,(q,s) in X.cells.items()}
    return split(X)

@lru_cache(None)
def terminal(shape,reverse):
    X=from_shape(shape)
    if reverse:
        edge(X,6,4)
        edge(X,3,3)
    X.cells={v:(q,0) for v,(q,s) in X.cells.items()}
    X.reduce(fifo=True)
    X.check()
    assert not any(X.d.values())
    return Counter(q for q,s in X.cells.values())

@lru_cache(None)
def top_image(shape):
    # In a reduced labelled complex the associated grade at 7 has zero
    # differential. Its image from absolute homology is the projected cycle
    # lattice. Eliminate non-top columns first to measure this image. Every
    # chosen pivot is a unit so we check the lattice over Z.
    basis={}
    by=Counter()
    for q,s,d in sorted(shape,key=lambda row:row[1]):
        w=dict(d)
        while w:
            t=min(w)
            if t not in basis:
                assert abs(w[t])==1,(q,s,d,w)
                basis[t]=w
                break
            b=basis[t]
            a=w[t]*b[t]
            for j,v in b.items():
                c=w.get(j,0)-a*v
                if c: w[j]=c
                else: w.pop(j,None)
        if not w and s==7: by[q]+=1
    return by

def check(n,ranks,reverse,returns):
    shapes=[((0,0 if reverse else 7,()),)]
    index={shapes[0]:0}
    active=Counter({(0,0):1})
    next_by_index={}
    top_by_index={}
    terminals={}
    start=monotonic()
    for i in range(0,n+1):
        actual=i+int(reverse)
        if actual>n: break
        hom=Counter()
        observed=Counter()
        nxt=Counter()
        for (k,u),a in active.items():
            if not reverse:
                if k not in top_by_index:
                    top_by_index[k]=top_image(shapes[k])
                for q,b in top_by_index[k].items(): observed[q+u-actual]+=a*b
            if k not in terminals:
                terminals[k]=terminal(shapes[k],reverse)
            for q,b in terminals[k].items(): hom[q+u-1]+=a*b
            if actual==n: continue
            if k not in next_by_index:
                out=[]
                for (new,v),m in transfer(shapes[k],reverse).items():
                    if new not in index:
                        index[new]=len(shapes)
                        shapes.append(new)
                    out.append((index[new],v,m))
                next_by_index[k]=out
            for j,v,b in next_by_index[k]: nxt[j,u+v]+=a*b
        assert dict(hom)==ranks[actual],(actual,dict(hom),ranks[actual])
        if not reverse: assert dict(observed)==returns[actual],(actual,observed,returns[actual])
        if actual%10==0 or actual==n:
            print('reverse' if reverse else 'forward','n',actual,'shapes',len(shapes),'largest',max(map(len,shapes)),'active classes',len(active),'seconds',round(monotonic()-start,3),flush=True)
        active=nxt
    transfer.cache_clear()
    terminal.cache_clear()
    top_image.cache_clear()
if __name__=='__main__':
    n=int(sys.argv[1]) if len(sys.argv)>1 else 150
    ranks,returns=series(150)
    for reverse in (False,True): check(n,ranks,reverse,returns)
    print("Graph ranks from both directions and the relative image in the forward computation agree through",n)
