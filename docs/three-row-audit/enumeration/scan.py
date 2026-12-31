"""Reproduce arithmetic and scan local copies of the public OEIS stripped and names files.

Run directly with Python 3.9+ for the mathematical checks. For the optional
OEIS scan, put stripped.gz and names.gz in the directory containing this script,
or use the two dated filenames below. No network downloads are performed.
"""
import gzip
from pathlib import Path
from collections import defaultdict


def kong(x, N):
    # Coefficients in y in Kong's Appendix 2, p. 8.
    num=[1,-x,-2*x**2*(1+x),x**4,x**6]
    den=[1,-(1+3*x),-x*(1+x)*(5*x+2), x**2*(2*x+1)*(x-1), x**4*(5*x**2+3*x+2), x**6*(x-1),-x**9]
    out=[]
    for i in range(N+1):
        out.append((num[i] if i<len(num) else 0)-sum(v*out[i-j] for j,v in enumerate(den) if j and i>=j))
    return out
N=30
raw=kong(-1,N)
norm=[(-1)**n * v for n,v in enumerate(raw)]
totals=kong(1,N)


def dp(N):
    """Return the matching counts by length and size via incoming row masks."""
    z={(0,0):1}
    for n in range(N+1):
        yield [z.get((0,k),0) for k in range(3*n//2+1)]
        nxt=defaultdict(int)
        for (left,k),nmatch in z.items():
            for right in range(8):
                if left&right: continue
                cnt=k+bin(right).count('1')
                nxt[(right,cnt)]+=nmatch
                for pair in [3,6]:
                    if not (left|right)&pair: nxt[(right,cnt+1)]+=nmatch
        z=nxt
rows=list(dp(N))
for n,row in enumerate(rows):
    assert sum(row)==totals[n] and sum((-1)**k * v for k,v in enumerate(row))==raw[n]
assert norm[17] == -320 and min(norm[:17]) > 0
assert totals[17] == 16_841_658_983_944
print('signed',raw[:21]);print('normalized',norm[:21]);print('totals',totals[:18]);print('m(17,k)',rows[17])
def mul(a,b):
    p=[0]*min(len(a)+len(b)-1,N+1)
    for i,u in enumerate(a):
        for j,v in enumerate(b):
            if i+j<=N:p[i+j]+=u*v
    return p
def div(a,b):
    p=a+[0]*(N+1-len(a))
    assert b[0]==1
    for i in range(N+1):
        for j,d in enumerate(b[1:],1):
            if i>=j:p[i]-=d*p[i-j]
    return p

# Candidate Betti series from the draft, used only to generate search terms.
L=[1,-1,0,-1,1]
P=mul(mul(L,[1,0,1]),[1,-2,1,0,3,-3,1,1,2])
Q=mul(mul(mul(L,L),L),[1,-1,0,-1])
R=[0]*10+[2,2,2,8,10,6,2]
S=div(P,Q)
H=mul(S,div(R,Q))
B=div(P,[a-b for a,b in zip(Q+[0],R)])
assert norm==div(P,[a+b for a,b in zip(Q+[0],R)])
print('bottom',S[:21]);print('next',H[:21]);print('all',B[:21])
assert (S[10], H[10]) == (273, 2)
directory = Path(__file__).resolve().parent
files = []
for source in ("stripped", "names"):
    dated = directory / f"oeis-{source}-20261231.gz"
    files.append(dated if dated.exists() else directory / f"{source}.gz")
if not all(f.exists() for f in files):
    print("Numerical checks passed. Optional OEIS scan skipped because local data are missing.")
    raise SystemExit(0)
signals={'signed':raw,'normalized':norm,'absolute':list(map(abs,raw)), 'reduced':[-v for v in raw], 'unreduced':[1-v for v in raw], 'bottom':S,'next':H[10:],'all':B,'total':totals,'coefficients':[v for row in rows for v in row], 'coefficients_rev':[v for row in rows for v in row[::-1]]}
for key in ['signed','normalized','reduced','unreduced','bottom','next','all']:
    signals[key+'_even']=signals[key][::2]
    signals[key+'_odd']=signals[key][1::2]
signals['shifted']=[(-1)**n * (1-z) for n,z in enumerate(raw)]
signals['negative_normalized']=[-v for v in norm]
signals['negative_unreduced']=[v-1 for v in raw]
signals['excess_two']=mul(H,div(R,Q))[20:]
# Look for any eight consecutive terms in the first 25, independent of offset.
needles=defaultdict(set)
for label,seq in signals.items():
    for i in range(min(25,len(seq))-7):
        needles[tuple(map(str,seq[i:i+8]))].add(label)
hits=defaultdict(set)
partial=defaultdict(set)
count=0
with gzip.open(files[0],'rt',encoding='utf-8') as inp:
    for line in inp:
        if not line.startswith('A'):continue
        count+=1
        key,seq=line.rstrip().split(None,1)
        a=seq.strip(',').split(',')
        for i in range(len(a)-7):
            pat=tuple(a[i:i+8])
            if pat in needles:hits[key].update(needles[pat])
        for pat in [',31,55,94,163,',',31,-55,94,-163,',',-31,55,-94,163,',',432,673,993,1346,',',273,444,',',2822,6672,',',16841658983944,']:
            if pat in seq:partial[key].add(pat)
print('records', count, 'hits', hits)
with gzip.open(files[1],'rt',encoding='utf-8') as inp:
    for line in inp:
        if not line.startswith('A'):continue
        key,name=line.strip().split(None,1)
        if key in hits or key in partial:print(key,','.join(sorted(hits[key])),','.join(sorted(partial[key])),name)
