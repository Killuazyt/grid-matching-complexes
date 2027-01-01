from itertools import combinations, product


def count(n):
    R = [sum(n[j - 1] for j in range(1, 8) if j & i) for i in (1, 2, 4)]
    P = D = 0
    both = []
    for a, b in combinations(range(3), 2):
        x = sum(n[j - 1] for j in range(1, 8) if j & (1 << a) and j & (1 << b))
        D += R[a] * R[b] - x
        P += R[a] * (R[b] > 0) - x * (R[b] == 1) + R[b] * (R[a] > 0) - x * (R[a] == 1)
        both.append(x)
    F = n[-1] * (n[-1] - 1)
    T = R[0] * R[1] * R[2] - sum(x * y for x, y in zip(both, R[::-1])) + 2 * n[-1]
    M = 1 + sum(R) + D + T
    return R, P, D, F, T, M


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without optimization to enable checks")
    bad = []
    for n in product(range(5), repeat=7):
        R, P, D, F, T, M = count(n)
        if 7 * P + 5 * (D - F) > 8 * M:
            bad.append((n, R, P, D, F, T, M))
    print(len(bad), bad[:20])
