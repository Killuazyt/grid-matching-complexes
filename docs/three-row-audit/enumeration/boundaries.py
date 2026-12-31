"""Check open and periodic signed dimer counts at width three."""
def mat(a,b):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]
def run(cycle):
    # The additional edge across a periodic width has mask 5.
    pairs=[3,6]+([5] if cycle else [])
    def weight(left,right):
        if left&right:return 0
        return (-1)**bin(right).count('1')*(1-sum((left|right)&p==0 for p in pairs))
    a=[[weight(i,j) for j in range(8)] for i in range(8)]
    v=[[int(i==j) for j in range(8)] for i in range(8)]
    traced=[];empty=[]
    for i in range(1,11):
        v=mat(v,a)
        traced.append(sum(v[j][j] for j in range(8)))
        empty.append(v[0][0])
    print('width', 'cyclic' if cycle else 'open')
    print('length open n=3..10',empty[2:])
    print('length cyclic n=3..10',traced[2:])
    if cycle:
        assert traced[2:]==[-26,44,-92,188,-338,572,-818,668]
    else:
        assert empty[2:]==[-5,9,-16,31,-55,94,-163,271]
run(False)
run(True)
