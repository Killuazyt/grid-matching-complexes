#!/usr/bin/env python3
"""Independent finite checks of the geometric markers and the small links.

Run with Python 3.9 or later. Tuples (column, row) encode graph vertices.
The sphere orientations are recovered from incidence constraints.
"""

from collections import Counter, defaultdict
from itertools import combinations, product
from math import comb


def check(ok):
    if not ok:
        raise ValueError('A geometric check failed')


def vertex(s):
    return int(s[1:]), 'abc'.index(s[0])


def edge(u, v):
    return tuple(sorted((u, v)))


def vertices(word):
    return tuple(map(vertex, word.split()))


def grid(n):
    all_vertices = set(product(range(1, n + 1), range(3)))
    edges = {edge(v, w) for v, w in combinations(all_vertices, 2)
             if abs(v[0]-w[0]) + abs(v[1]-w[1]) == 1}
    return all_vertices, edges


def endpoints(edges):
    return {v for pair in edges for v in pair}


def connected(points, adjacent):
    reached = {next(iter(points))}
    while True:
        more = {v for v in points - reached if any(adjacent(v, w) for w in reached)}
        if not more:
            return reached == points
        reached.update(more)


def boundary(face):
    for i in range(len(face)):
        yield face[:i] + face[i+1:], (-1 if i % 2 else 1)


def sphere_cycle():
    faces = {tuple(sorted((i, (i + 2) % 8, (i + 5) % 8))) for i in range(8)}
    faces.update([(0,2,4), (0,4,6), (1,3,5), (1,5,7)])
    ridge = defaultdict(list)
    for f in faces:
        for e, sign in boundary(f):
            check(e[1] - e[0] not in (1, 7))
            ridge[e].append((f, sign))
    check(len(faces) == 12 and len(ridge) == 18)
    check(all(len(xs) == 2 for xs in ridge.values()))
    for v in range(8):
        link = {tuple(i for i in f if i != v) for f in faces if v in f}
        degrees = Counter(i for pair in link for i in pair)
        check(all(d == 2 for d in degrees.values()))
        check(connected(set(degrees), lambda u,w: edge(u,w) in link))
    oriented = {(0,2,5): 1}
    stack = list(oriented)
    while stack:
        f = stack.pop()
        for e, sign in boundary(f):
            for h, coeff in ridge[e]:
                if h == f:
                    continue
                expected = -oriented[f] * sign * coeff
                if h not in oriented:
                    oriented[h] = expected
                    stack.append(h)
                check(oriented[h] == expected)
    check(len(oriented) == 12)
    return oriented


def pieces():
    words = ['b3 b2 a2 a1 b1 c1 c2 c3', 'b6 b5 b4 c4 c5 c6 c7 b7',
             'c9 c10 b10 a10 a9 b9 b8 c8', 'a3 a4 a5', 'a6 a7 a8']
    cells = []
    for word in words:
        v = vertices(word)
        w = v[1:] + (v[:1] if len(v) == 8 else ())
        cells.append(tuple(map(edge, v, w)))
    return cells


def reflected(pair):
    return edge(*((x, 2-y) for x,y in pair))


def shifted(pair, col):
    return edge(*((x + col, y) for x,y in pair))


def marked(cells):
    result = set()
    for w in cells:
        for i in ((0,2,5) if len(w) == 8 else (1,)):
            result.add(w[i])
    return result


def chain(cells):
    antiprism = sphere_cycle()
    options = [list((tuple(w[i] for i in f), sign) for f,sign in antiprism.items())
               if len(w) == 8 else [((w[0],), -1), ((w[1],), 1)] for w in cells]
    result = {}
    for terms in product(*options):
        raw = []
        coefficient = 1
        for f, sign in terms:
            raw.extend(f)
            coefficient *= sign
        check(len(raw) == 11 and len(endpoints(raw)) == 22)
        coefficient *= (-1)**sum(u > v for u,v in combinations(raw, 2))
        f = tuple(sorted(raw))
        check(f not in result)
        result[f] = coefficient
    check(len(result) == 6912)
    b = Counter()
    for f, value in result.items():
        for g, sign in boundary(f):
            b[g] += value * sign
    check(not any(b.values()))
    return result


def ten_columns():
    v, edges = grid(10)
    cells = pieces()
    drawing = ['b2 b3','a1 a2','c1 c2','b5 b6','b4 c4','c6 c7',
               'c9 c10','b10 a10','b8 b9','a4 a5','a7 a8']
    thick = {edge(*vertices(w)) for w in drawing}
    empty = set(vertices('b1 a3 c3 c5 a6 b7 c8 a9'))
    check(v == endpoints(e for w in cells for e in w))
    check(sum(len(endpoints(w)) for w in cells) == len(v))
    check(marked(cells) == thick and empty == v - endpoints(thick))
    table = {}
    cycles = []
    for label, groups in (('+',cells), ('-', [tuple(map(reflected,w)) for w in cells])):
        support = {e for w in groups for e in w}
        marker = marked(groups)
        check(len(support) == 28 and marker <= support <= edges)
        check(all(endpoints(marker) & set(e) for e in edges))
        check({u for u in v - endpoints(marker) if u[0] in (1,10)} == {(1,1)})
        table[label] = marker, support
        cycles.append(chain(groups))
    for a,b,row in (('+','-','c'), ('-','+','a')):
        check(edge(*vertices('b4 '+row+'4')) in table[a][0] - table[b][1])
    matrix = [[cycle.get(tuple(sorted(marker)),0) for cycle in cycles]
              for marker, _ in table.values()]
    check([[abs(x) for x in row] for row in matrix] == [[1,0],[0,1]])
    print('Signed join chains have zero boundary, each with 6912 terms. Pairing', matrix)
    return table


def words(width):
    if width == 0:
        yield ''
    else:
        for letter, size in (('+',10), ('-',10), ('I',1)):
            if size <= width:
                for tail in words(width-size):
                    yield letter + tail


def seam_check(table):
    tested = 0
    for n in range(3,31):
        _, edges = grid(n)
        earlier = []
        tally = Counter()
        for word in words(n):
            k = word.count('+') + word.count('-')
            tally[k] += 1
            marker, support = set(), set()
            offset, parity = 0, 0
            for letter in word:
                if letter == 'I':
                    choices = (edge((1,1),(1,2)), edge((1,0),(1,1)))
                    target, whole = {choices[parity]}, choices
                    width, parity = 1, 1-parity
                else:
                    target, whole = table[letter]
                    width, parity = 10, 0
                marker.update(shifted(e,offset) for e in target)
                support.update(shifted(e,offset) for e in whole)
                offset += width
            check(offset == n and marker <= support <= edges)
            check(len(marker) == n+k and len(endpoints(marker)) == 2*len(marker))
            used = endpoints(marker)
            check(all(used & set(e) for e in edges))
            check(all(m - support for m in earlier))
            earlier.append(marker)
            tested += 1
        check(tally == {j: 2**j * comb(n-9*j,j) for j in range(n//10 + 1)})
    print(f'Maximality, ordering, and multiplicity checked for {tested} words through n=30.')


def links():
    declared = (
        ('14','89 56'), ('23','47 89 56 14'), ('25','47 89 14'),
        ('36','47 89 12 14 25'), ('45','89 12 23 36'),
        ('58','47 12 14 23 36'), ('69','47 12 14 23 25 45 58'),
        ('78','12 56 14 23 25 36 45 69'))
    past = '47 89 12 56'.split()
    check(len(set(''.join(past))) == 8)
    for current, expected in declared:
        live = [p for p in past if set(p).isdisjoint(current)]
        check(live == expected.split())
        check(connected(set(live),lambda p,q: set(p).isdisjoint(q)))
        past.append(current)
    check(set(past) == {''.join(map(str,sorted(3*r+c for c,r in pair)))
                        for pair in grid(3)[1]})
    print('The eight 3-column links agree in order and are connected.')


if __name__ == '__main__':
    seam_check(ten_columns())
    links()
