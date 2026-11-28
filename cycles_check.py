# Verify the construction of Proposition (cycles): for C_n, n>=6, EVERY minimum dominating set D and EVERY x in D
import sys
import networkx as nx
from cd_verify import closed_nb_masks, dominating_table
def check(n):
    G=nx.cycle_graph(n); nb=closed_nb_masks(G); N,full=dominating_table(nb)
    dom=lambda S:N[S]==full; pc=lambda S:bin(S).count('1')
    k=-(-n//3); cases=0
    for D in range(1<<n):
        if pc(D)!=k or not dom(D): continue
        for x in range(n):
            if not D>>x&1: continue
            A=1<<x; B=D&~A; R=full&~D
            NX=nb[x]&~A
            WA=R&NX; WB=R&~NX
            blocks=[A,B,WA,WB]
            assert all(blocks),(n,D,x)
            assert not any(dom(b) for b in blocks),(n,D,x)
            assert dom(A|B) and dom(B|WA) and dom(A|WB),(n,D,x)
            cases+=1
    return cases
for n in range(6,int(sys.argv[1])+1):
    print(n,check(n),flush=True)
