import sys, time
import networkx as nx
from cd_verify import closed_nb_masks, dominating_table, set_partitions

def analyse_fast(G):
    nb = closed_nb_masks(G); n=len(nb)
    N, full = dominating_table(nb)
    dom=[N[S]==full for S in range(1<<n)]
    pc=[bin(S).count('1') for S in range(1<<n)]
    gamma=min(pc[S] for S in range(1,1<<n) if dom[S])
    if gamma<2: return None
    C=0; cd=10**9; realC=False; bestC=10**9
    for blocks in set_partitions(n):
        m=len(blocks)
        ok=True; best=10**9
        for i,X in enumerate(blocks):
            if dom[X]: ok=False;break
            has=False
            for j,Y in enumerate(blocks):
                if j!=i and not dom[Y] and dom[X|Y]:
                    has=True
                    s=pc[X|Y]
                    if s<best: best=s
            if not has: ok=False;break
        if ok:
            if best<cd: cd=best
            if m>C: C=m; bestC=best
            elif m==C and best<bestC: bestC=best
    return dict(n=n,gamma=gamma,cd=cd,C=C,real=(bestC==cd))

if __name__=="__main__":
    N0=int(sys.argv[1]); N1=int(sys.argv[2])
    for n in range(N0,N1+1):
        t=time.time(); tot=0; badconj=0; exc=[]
        for T in nx.nonisomorphic_trees(n):
            r=analyse_fast(T)
            if r is None: continue
            tot+=1
            if r['cd']!=r['gamma']: badconj+=1
            if not r['real']: exc.append((sorted(T.edges()),r['gamma'],r['C'],r['cd']))
        print(n,'trees gamma>=2:',tot,'cd!=gamma:',badconj,'not realised in C-partition:',len(exc),
              'gammas of exceptions:',sorted(set(e[1] for e in exc)),'time',round(time.time()-t,1),flush=True)
        for e in exc[:20]: print('   ',e,flush=True)
