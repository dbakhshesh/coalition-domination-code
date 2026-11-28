import sys, itertools, time
import networkx as nx
from cd_verify import closed_nb_masks, dominating_table, set_partitions

def bits(m): return [i for i in range(m.bit_length()) if m>>i&1]
def part_of_mask(m):
    el=bits(m)
    k=len(el)
    # set partitions of el via RGS
    a=[0]*k
    def rec(i,mx):
        if i==k:
            bl=[0]*mx
            for j,b in enumerate(a): bl[b]|=1<<el[j]
            yield bl; return
        for b in range(mx+1):
            a[i]=b; yield from rec(i+1,max(mx,b+1))
    yield from rec(0,0)

def run(T):
    nb=closed_nb_masks(T); n=len(nb); N,full=dominating_table(nb)
    dom=[N[S]==full for S in range(1<<n)]; pc=[bin(S).count('1') for S in range(1<<n)]
    gamma=min(pc[S] for S in range(1,1<<n) if dom[S])
    if gamma<2: return None
    def info(blocks):
        best=10**9
        for i,X in enumerate(blocks):
            if dom[X]: return None
            has=False
            for j,Y in enumerate(blocks):
                if j!=i and not dom[Y] and dom[X|Y]:
                    has=True; best=min(best,pc[X|Y])
            if not has: return None
        return best
    cps=[]
    for bl in set_partitions(n):
        b=info(bl)
        if b is not None: cps.append((tuple(bl),b))
    cd=min(b for _,b in cps)
    cands=sorted([p for p,b in cps if b==cd],key=lambda p:-len(p))
    for p in cands:
        # refinements
        opts=[list(part_of_mask(B)) for B in p]
        maximal=True
        for combo in itertools.product(*opts):
            sig=[x for part in combo for x in part]
            if len(sig)==len(p): continue
            if info(sig) is not None: maximal=False;break
        if maximal: return (gamma,cd,True)
    return (gamma,cd,False)

for n in range(4,int(sys.argv[1])+1):
    t=time.time(); tot=0; bad=0
    for T in nx.nonisomorphic_trees(n):
        r=run(T)
        if r is None: continue
        tot+=1
        if not r[2]: bad+=1
    print(n,tot,'no maximal realising partition:',bad,round(time.time()-t,1),flush=True)
