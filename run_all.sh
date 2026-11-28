#!/bin/sh
# Reproduces every computer statement of the paper "The Coalition Domination Number of a Graph".
# Total run time: a few minutes on one core.
set -e
echo "== 1. all graphs with <=7 vertices (Appendix A table)";            python3 cd_verify.py 7
echo "== 2. trees of order 4..10: cd = gamma, realisation in C-partition"; python3 trees_check.py 4 10
echo "== 3. Problem 4.3 on all trees of order <= 10";                    python3 maxtrees.py 10
echo "== 4. Theorem 3.2 construction, all trees of order 4..13";         python3 construct_check.py 13
echo "== 5. cycle construction, n = 6..24 (26 needs more memory)";       python3 cycles_check.py 24
echo "== 6. four-block construction on graphs of order <=7";             python3 fourblock.py
echo "== 7. tree types A,B,C and spiders";                               python3 fam_check.py
echo "== 8. random graphs, Problem 4.3 (orders 8, 9, 10)"
python3 maxgraphs.py 8 300 1
python3 maxgraphs.py 9 300 2
python3 maxgraphs.py 10 60 3
