import os
from heapq import heappush, heappop


def main():
    for k in os.listdir("/input"):
        if k.endswith(".in"):
            break
    A = list(map(int, open("/input/" + k, "rb").read().split()))
    n, m, q = A[0], A[1], A[2]
    p = 3
    G = [[] for _ in range(n)]
    for _ in range(m):
        u = A[p]
        v = A[p + 1]
        w = A[p + 2]
        p += 3
        G[u].append((v, w))
    R = [-1] * q
    B = {}
    for i in range(q):
        s = A[p]
        t = A[p + 1]
        p += 2
        if s == t:
            R[i] = 0
        else:
            g = B.get(s)
            if g is None:
                B[s] = [(t, i)]
            else:
                g.append((t, i))
    if B and m:
        D = [0] * n
        S = [0] * n
        W = [0] * n
        K = 0
        P = heappush
        O = heappop
        for s, l in B.items():
            K += 1
            T = {}
            for t, i in l:
                x = T.get(t)
                if x is None:
                    T[t] = [i]
                else:
                    x.append(i)
            r = len(T)
            for t in T:
                W[t] = K
            D[s] = 0
            S[s] = K
            h = [(0, s)]
            while h:
                d, u = O(h)
                if S[u] != K or D[u] != d:
                    continue
                if W[u] == K:
                    for i in T[u]:
                        R[i] = d
                    r -= 1
                    if r == 0:
                        break
                for v, w in G[u]:
                    nd = d + w
                    if S[v] != K or nd < D[v]:
                        S[v] = K
                        D[v] = nd
                        P(h, (nd, v))
    os.makedirs("/output", exist_ok=True)
    with open("/output/" + k[:-3] + ".out", "w") as f:
        f.write("\n".join(map(str, R)))
        f.write("\n")


main()
