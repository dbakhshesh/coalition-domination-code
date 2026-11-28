import sys, random, itertools, time
import networkx as nx
from cd_verify import closed_nb_masks, dominating_table, set_partitions
def bits(m): return [i for i in range(m.bit_length()) if m>>i&1]
def parts(m):
    el=bits(m);k=len(el);a=[0]*k
    def rec(i,mx):
        if i==k:
            bl=[0]*mx
            for j,b in enumerate(a): bl[b]|=1<<el[j]
            yield bl;return
        for b in range(mx+1):
            a[i]=b;yield from rec(i+1,max(mx,b+1))
    yield from rec(0,0)
def realised_in_maximal(G):
    nb=closed_nb_masks(G);n=len(nb);N,full=dominating_table(nb)
    dom=[N[S]==full for S in range(1<<n)];pc=[bin(S).count('1') for S in range(1<<n)]
    gamma=min(pc[S] for S in range(1,1<<n) if dom[S])
    if gamma<2: return None
    def info(bl):
        best=10**9
        for i,X in enumerate(bl):
            if dom[X]: return None
            has=False
            for j,Y in enumerate(bl):
                if j!=i and not dom[Y] and dom[X|Y]: has=True;best=min(best,pc[X|Y])
            if not has: return None
        return best
    cps=[]
    for bl in set_partitions(n):
        b=info(bl)
        if b is not None: cps.append((tuple(bl),b))
    cd=min(b for _,b in cps)
    cands=sorted([p for p,b in cps if b==cd],key=lambda p:-len(p))
    for p in cands:
        maximal=True
        for combo in itertools.product(*[list(parts(B)) for B in p]):
            sig=[x for part in combo for x in part]
            if len(sig)==len(p): continue
            if info(sig) is not None: maximal=False;break
        if maximal: return (gamma,cd,True)
    return (gamma,cd,False)
if __name__=="__main__":
    n=int(sys.argv[1]);num=int(sys.argv[2]);seed=int(sys.argv[3]);random.seed(seed)
    tot=0;bad=0;g3=0;cdne=0;t=time.time()
    while tot<num:
        p=random.choice([0.15,0.2,0.25,0.3,0.4])
        G=nx.gnp_random_graph(n,p,seed=random.randrange(10**9))
        r=realised_in_maximal(G)
        if r is None: continue
        tot+=1
        if r[0]>=3: g3+=1
        if r[0]!=r[1]: cdne+=1
        if not r[2]: bad+=1;print('COUNTEREXAMPLE',sorted(G.edges()),flush=True)
    print(n,'graphs',tot,'gamma>=3:',g3,'cd!=gamma:',cdne,'no maximal realising:',bad,round(time.time()-t,1),flush=True)
