import networkx as nx, itertools
from networkx.generators.atlas import graph_atlas_g
from cd_verify import closed_nb_masks, dominating_table
def test(G):
    nb=closed_nb_masks(G); n=len(nb); N,full=dominating_table(nb)
    dom=lambda S:N[S]==full
    pc=lambda S:bin(S).count('1')
    gam=min(pc(S) for S in range(1,1<<n) if dom(S))
    if gam<2: return None
    nodes=sorted(G.nodes()); idx={v:i for i,v in enumerate(nodes)}
    nbr=[0]*n
    for v in G:
        for w in G[v]: nbr[idx[v]]|=1<<idx[w]
    ok=False
    for D in range(1<<n):
        if pc(D)!=gam or not dom(D): continue
        for x in range(n):
            if not D>>x&1: continue
            A=1<<x; B=D&~A; R=full&~D
            WA=R&nbr[x]; WB=R&~nbr[x]
            blocks=[b for b in (A,B,WA,WB) if b]
            if any(dom(b) for b in blocks): continue
            if all(any(dom(b|c) for c in blocks if c!=b) for b in blocks) and dom(A|B):
                # require A,B partners
                ok=True;break
        if ok:break
    return ok
bad=[];tot=0
for G in graph_atlas_g():
    n=G.number_of_nodes()
    if n<2: continue
    if min(dict(G.degree()).values())<1: continue   # no isolated vertices
    r=test(G)
    if r is None: continue
    tot+=1
    if not r: bad.append(sorted(G.edges()))
print(tot,len(bad)); print(bad[:5])
