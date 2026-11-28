# Code for "The Coalition Domination Number of a Graph"

Exhaustive (bit-mask, brute-force) verification code for every computer statement in the paper.
Definitions follow the paper: a c-partition has no non-singleton dominating block; every block is a
dominating singleton or a non-dominating set with a partner; cd(G) is the smallest coalition union
(gamma(G) >= 2); a c-partition is maximal if no proper refinement is a c-partition.

| file | what it checks | paper |
|---|---|---|
| cd_verify.py N | all graphs of order <= N (NetworkX atlas, N <= 7): cd = gamma, realisation in C-/min-order maximal/any maximal partition | Appendix A table, Conj. 3.1, Prop. 4.1 |
| trees_check.py a b | trees of order a..b: cd = gamma; realisation in a C(T)-partition | Sec. 4 |
| maxtrees.py N | trees of order <= N: a maximal c-partition containing a cd-coalition exists | Problem 4.3 |
| maxgraphs.py n num seed | random G(n,p) graphs: same question | Problem 4.3 (sampled evidence) |
| construct_check.py N | construction of Theorem 3.2 on all trees of order 4..N, every D and x | Thm 3.2, Cor 3.3 |
| cycles_check.py N | construction of Proposition 3.4 on C_n, 6 <= n <= N, every D and x | Prop. 3.4 |
| fourblock.py | graphs of order <= 7 for which no (D,x) makes the four blocks a c-partition | Sec. 3 remark |
| fam_check.py | C(T) for tree types (A),(B),(C); spiders S(2^k); K_{r,s}; the graphs G_1, G_2 | Prop. 4.1, 4.6, Ex. 4.8 |

Run everything: `sh run_all.sh` (Python 3.12, `pip install -r requirements.txt`).
`expected_output.txt` contains the output of that run.

Note: `maxgraphs.py` uses random graphs with fixed seeds; it is *sampling*, all other checks are exhaustive.
Licence: MIT. Please cite the paper when using the code.
