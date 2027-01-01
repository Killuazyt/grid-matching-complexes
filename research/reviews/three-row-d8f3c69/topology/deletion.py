from functools import lru_cache
from collections import Counter

E = []
for a in range(0, 30, 3):
    b, c = a+1, a+2
    E += [(a,b), (a,a+3), (b,c), (c,c+3), (b,b+3)]
E = [e for e in E if max(e)<30]
A = [{j for j,f in enumerate(E) if i!=j and set(e)&set(f)}
     for i,e in enumerate(E)]
special = {0x7fffffce0000:35, 0x7f437fce0000:28,
           0x7fffff398000:37, 0x7f11ff398000:26}

@lru_cache(None)
def U(S):
    if not S:
        return Counter({0:1})
    d = {i:len(A[i]&S) for i in S}
    q = min(S, key=lambda i:(d[i],i))
    if d[q]==0:
        return Counter()
    i = min(A[q]&S, key=lambda j:(-d[j],j))
    i = special.get(sum(1<<j for j in S), i)
    assert i in S
    T = S-{i}
    return U(T) + Counter({k+1:v for k,v in U(T-A[i]).items()})

for n in range(1,11):
    print(n, sorted(U(frozenset(range(5*(10-n),47))).items()))
print(U.cache_info().misses)
