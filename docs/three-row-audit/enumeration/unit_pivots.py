"""Certify Smith diagonal by explicit row and column additions over the integers.
Also certify that one square minor has determinant +1 or -1.
"""
from pathlib import Path
A=[list(map(int,line.split()[1:])) for line in Path('descending_integer.txt').read_text().splitlines()]
n,m=len(A),len(A[0])
assert [i for i,row in enumerate(A,1) if not any(row)]==[4,19]
assert all(len(r)==m for r in A)
I=set(range(n))
J=set(range(m))
steps=[]
B=[r[:] for r in A]
while I and J:
    pivot=next(((i,j) for i in sorted(I) for j in sorted(J) if abs(A[i][j])==1),None)
    if pivot is None:
        break
    i,j=pivot
    s=A[i][j]
    steps.append((i,j,s))
    for a in sorted(I-{i}):
        x=A[a][j]*s
        if x:
            A[a]=[u-x*v for u,v in zip(A[a],A[i])]
    assert sum(abs(A[a][j]) for a in range(n))==1
    # All other entries in column j are zero. Elementary column additions
    # clearing row i now only change that row.
    for b in J-{j}:
        A[i][b]=0
    I.remove(i)
    J.remove(j)
assert all(A[i][j]==0 for i in I for j in J)
assert sum(abs(x) for r in A for x in r)==len(steps)
print("unit pivots",len(steps),"remaining",len(I),len(J))
print("rows, one-based",*[i+1 for i,_,_ in steps])
print("columns, one-based",*[j+1 for _,j,_ in steps])
submatrix=[[B[i][j] for _,j,_ in steps] for i,_,_ in steps]
det=1
for k in range(len(submatrix)):
    s=submatrix[k][k]
    assert abs(s)==1
    det*=s
    for i in range(k+1,len(submatrix)):
        x=submatrix[i][k]*s
        submatrix[i]=[u-x*v for u,v in zip(submatrix[i],submatrix[k])]
print("minor determinant",det)
assert len(steps)==28 and det == -1
