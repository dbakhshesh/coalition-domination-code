# Verify the construction of Theorem 3.5 (partition {A,B,W_A,W_B}) on ALL trees of order 4..N,
# for EVERY minimum dominating set D containing all support vertices and EVERY x in D.
import sys, itertools
import networkx as nx
from cd_verify import closed_nb_masks, dominating_table

def check_tree(T):
    T=nx.convert_node_labels_to_integers(T,ordering='sorted')
    n=T.number_of_nodes(); nb=closed_nb_masks(T); N,full=dominating_table(nb)
    dom=lambda S: N[S]==full
    pc=lambda S: bin(S).count('1')
    gam=min(pc(S) for S in range(1,1<<n) if dom(S))
    if gam<2: return None
    supports=0
    for v in T:
        if T.degree(v)==1:
            supports|=1<<next(iter(T[v]))
    gsets=[S for S in range(1<<n) if pc(S)==gam and dom(S)]
    withsup=[S for S in gsets if S&supports==supports]
    assert withsup, "no gamma-set containing all support vertices"
    stats=dict(cases=0, nonempty4=0, c4=0, extra=0)
    for D in withsup:
        for x in [v for v in range(n) if D>>v&1]:
            dist=nx.single_source_shortest_path_length(T,x)
            A=1<<x; B=D&~A
            R=full&~D
            WA=0; WB=0
            for w in range(n):
                if R>>w&1:
                    if dist[w]==1: WA|=1<<w
                    else: WB|=1<<w
            blocks=[A,B,WA,WB]
            assert all(blocks), ("empty block",sorted(T.edges()),D,x)
            for X in blocks: assert not dom(X)
            def co(X,Y): return dom(X|Y)
            for X in blocks:
                assert any(co(X,Y) for Y in blocks if Y!=X)
            # 4-cycle A-B-WA-WB-A
            assert co(A,B) and co(B,WA) and co(WA,WB) and co(WB,A)
            assert dom(R)   # Ore
            extra = co(A,WA) or co(B,WB)
            stats['cases']+=1; stats['c4']+=1; stats['nonempty4']+=1
            stats['extra']+= 1 if extra else 0
    return stats

if __name__=="__main__":
    Nmax=int(sys.argv[1])
    tot=dict(trees=0,cases=0,extra=0)
    for n in range(4,Nmax+1):
        for T in nx.nonisomorphic_trees(n):
            s=check_tree(T)
            if s is None: continue
            tot['trees']+=1; tot['cases']+=s['cases']; tot['extra']+=s['extra']
        print(n,tot,flush=True)
