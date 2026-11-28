#!/usr/bin/env python3
"""
Exhaustive verification code for the paper
"The Coalition Domination Number of a Graph".

Everything is brute force over *all* set partitions of the vertex set, using
bitmasks.  A graph with n vertices is given by closed-neighbourhood masks.

Definitions used (identical to the paper)
  * X dominates G  iff  N[X] = V.
  * A partition pi of V is a c-partition iff every block is either a singleton
    that dominates G, or a NON-dominating set having a partner, i.e. another
    block Y (non-dominating) with X u Y dominating.  A non-singleton
    dominating block is not allowed.
  * C(G)  = max order of a c-partition.
  * c(G)  = min order of a *maximal* c-partition (one that has no proper
            refinement which is again a c-partition).
  * cd(G) = min |X u Y| over coalitions {X,Y} in some c-partition (gamma>=2).
"""
import sys, itertools, time
import networkx as nx


def closed_nb_masks(G):
    nodes = sorted(G.nodes())
    idx = {v: i for i, v in enumerate(nodes)}
    nb = [0] * len(nodes)
    for v in nodes:
        m = 1 << idx[v]
        for w in G[v]:
            m |= 1 << idx[w]
        nb[idx[v]] = m
    return nb


def dominating_table(nb):
    n = len(nb)
    full = (1 << n) - 1
    N = [0] * (1 << n)
    for S in range(1, 1 << n):
        low = S & -S
        N[S] = N[S ^ low] | nb[low.bit_length() - 1]
    return N, full


def set_partitions(n):
    """restricted growth strings -> list of block masks"""
    a = [0] * n

    def rec(i, m):
        if i == n:
            blocks = [0] * m
            for v, b in enumerate(a):
                blocks[b] |= 1 << v
            yield blocks
            return
        for b in range(m + 1):
            a[i] = b
            yield from rec(i + 1, max(m, b + 1))

    yield from rec(0, 0)


def analyse(G, want_maximality=True):
    """return dict with gamma, cd, C, c, flags, or None if gamma<2"""
    nb = closed_nb_masks(G)
    n = len(nb)
    N, full = dominating_table(nb)
    dom = [N[S] == full for S in range(1 << n)]
    gamma = min(bin(S).count("1") for S in range(1, 1 << n) if dom[S])
    if gamma < 2:
        return None
    cps = []  # (blocks tuple, min coalition union size)
    for blocks in set_partitions(n):
        ok = True
        best = 10 ** 9
        for i, X in enumerate(blocks):
            if dom[X]:
                ok = False  # gamma>=2: no singleton dominates, so any dominating block is illegal
                break
            has = False
            for j, Y in enumerate(blocks):
                if j != i and not dom[Y] and dom[X | Y]:
                    has = True
                    s = bin(X | Y).count("1")
                    if s < best:
                        best = s
            if not has:
                ok = False
                break
        if ok:
            cps.append((tuple(blocks), best))
    cd = min(b for _, b in cps)
    C = max(len(p) for p, _ in cps)
    res = dict(n=n, gamma=gamma, cd=cd, C=C, num_cp=len(cps))
    res["real_in_Cmax"] = any(len(p) == C and b == cd for p, b in cps)
    if want_maximality:
        # refinement test among c-partitions only
        def refines(sig, pi):  # sig refines pi (sig != pi)
            for B in sig:
                if not any(B & ~P == 0 for P in pi):
                    return False
            return True

        maximal = []
        for p, b in cps:
            is_max = True
            for q, _ in cps:
                if len(q) > len(p) and refines(q, p):
                    is_max = False
                    break
            if is_max:
                maximal.append((p, b))
        cmin = min(len(p) for p, _ in maximal)
        res["c"] = cmin
        res["real_in_cmin"] = any(len(p) == cmin and b == cd for p, b in maximal)
        res["real_in_some_maximal"] = any(b == cd for p, b in maximal)
        res["cps"] = cps
    return res


if __name__ == "__main__":
    t0 = time.time()
    maxn = int(sys.argv[1]) if len(sys.argv) > 1 else 6
    from networkx.generators.atlas import graph_atlas_g
    tot = 0
    cnt = {k: 0 for k in range(1, 8)}
    bad_conj = []
    not_Cmax = []
    not_cmin = []
    not_any_max = []
    for G in graph_atlas_g():
        n = G.number_of_nodes()
        if n == 0 or n > maxn:
            continue
        r = analyse(G)
        if r is None:
            continue
        tot += 1
        cnt[n] += 1
        if r["cd"] != r["gamma"]:
            bad_conj.append(G)
        if not r["real_in_Cmax"]:
            not_Cmax.append(G)
        if not r["real_in_cmin"]:
            not_cmin.append(G)
        if not r["real_in_some_maximal"]:
            not_any_max.append(G)
    print("max n", maxn, "graphs with gamma>=2 (up to iso):", tot, cnt)
    print("cd != gamma:", len(bad_conj))
    print("cd not realised in a C-partition:", len(not_Cmax))
    print("cd not realised in a minimum-order maximal partition:", len(not_cmin))
    print("cd not realised in ANY maximal c-partition:", len(not_any_max))
    print("time", time.time() - t0)
