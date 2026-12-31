"""A second ordering reproduces the larger critical counts in Section 8."""
from collections import Counter
from finite_certificate import FaceTree, add, pop

def second_order():
    # A distinct tiebreak. Check whether the reported pivot counts are attainable.
    n=10
    edges=[(u,u+h) for u in range(3*n) for h in (1,3)
           if (u%3<2 if h==1 else u+3<3*n)]
    tree=FaceTree(edges)
    critical=tree.critical()
    hist=Counter(map(pop,critical))
    print("Alternative edge order, critical counts",hist,flush=True)
    assert hist == {10:294,11:23}
    cols=tree.differential([f for f in critical if pop(f)==11])
    rank=0
    while any(cols):
        j,r=next((j,r) for j,c in enumerate(cols) for r,a in c.items() if abs(a)==1)
        pivot=cols.pop(j)
        rank+=1
        for v in cols:
            if r in v:
                scalar=v[r]*pivot[r]
                for i,a in pivot.items(): add(v,i,-scalar*a)
            assert r not in v
    print("Alternative order, unit pivot rank",rank)
    assert rank==21
if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    second_order()
