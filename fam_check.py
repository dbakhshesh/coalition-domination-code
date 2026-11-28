import networkx as nx
from cd_verify import analyse
def typeA(p,q):
    G=nx.Graph(); G.add_edge('u','v')
    for i in range(p): G.add_edge('u',f'a{i}')
    for j in range(q): G.add_edge('v',f'b{j}')
    return G
def typeB(p,q):
    G=nx.Graph(); G.add_edges_from([('u','w'),('w','v')])
    for i in range(p): G.add_edge('u',f'a{i}')
    for j in range(q): G.add_edge('v',f'b{j}')
    return G
def typeC(p,q):
    G=nx.Graph(); G.add_edges_from([('u','a'),('a','b'),('b','v')])
    for i in range(p): G.add_edge('u',f'x{i}')
    for j in range(q): G.add_edge('v',f'y{j}')
    return G
def spider(k):
    G=nx.Graph()
    for i in range(k): G.add_edges_from([('c',f'a{i}'),(f'a{i}',f'l{i}')])
    return G
for name,f,rng in (('A',typeA,range(1,5)),('B',typeB,range(1,5)),('C',typeC,range(1,4))):
    out=[]
    for p in rng:
        for q in rng:
            if p>q: continue
            G=f(p,q)
            if G.number_of_nodes()>10: continue
            r=analyse(G,want_maximality=False)
            out.append((p,q,r['gamma'],r['C'],r['cd'],r['real_in_Cmax']))
    print(name,out)
for k in (3,4,5):
    G=spider(k); r=analyse(G,want_maximality=False)
    cps=r['cps'] if 'cps' in r else None
    print('spider',k,{x:r[x] for x in ('n','gamma','cd','C','real_in_Cmax')})
G=spider(3); r=analyse(G,want_maximality=True); print('spider3 realised in some maximal:',r['real_in_some_maximal'], 'c=',r['c'])
# K_{1,s}, K_{r,s}
for s in (2,3,4): 
    print('K1,%d'%s, analyse(nx.star_graph(s),want_maximality=False))
for r_,s_ in ((2,2),(2,3),(3,3),(2,4)):
    print('K%d,%d'%(r_,s_), {x:analyse(nx.complete_bipartite_graph(r_,s_),False)[x] for x in ('gamma','cd','C')})
# smallest example for c(G) clause
from networkx.generators.atlas import graph_atlas_g
best=None
for G in graph_atlas_g():
    n=G.number_of_nodes()
    if n<2: continue
    r=analyse(G)
    if r is None: continue
    if not r['real_in_cmin']:
        if best is None or (n,G.number_of_edges())<(best[0],best[1]): best=(n,G.number_of_edges(),sorted(G.edges()),r['gamma'],r['cd'],r['C'],r['c'],r['real_in_Cmax'])
print('smallest graph with cd not realised in min-order maximal partition:',best)
