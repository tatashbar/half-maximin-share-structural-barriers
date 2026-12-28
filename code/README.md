# Programs, certificates and saved outputs

All computations are exact: integers, fractions, finite sets. No program needs a network connection. The numbers of the statements are those of the paper, Version 1.0. A program that ends without an error and prints a line with `OK` has made all its checks. The folder `output` in each folder (or the file `output.log`) holds saved outputs. The table at the end gives the running time and the expected last line of every program.

Run each command inside the folder named in its heading. `python3` is Python 3.10 or later, standard library only, unless something else is said. Do not use the option `-O`, which switches the checks off. The times in the sections are for one ordinary desktop computer; those in the table at the end were measured when up to nine programs ran at the same time.

## support5_six_seven: Theorem 9, six and seven agents

- `python3 verify_local_support5.py` (seconds). Lists all monotone self-dual games on one to five goods (1, 2, 4, 12 and 81) and finds the seven types.
- `python3 verify_near_saturation.py` (seconds). The pair lemma for largest rainbows of three, four and five pairs: 192, 385 and 646 starting configurations, none can be completed. It is needed for seven and for eight agents; the proof for six agents uses only the first program.

The argument that leads to these finite lists is in Appendix C. Expected last lines: `OK all 7 relevant types ...` and `OK independent near-saturation replay ...`.

## support5_eight: Theorem 9, eight agents

- `python3 verify_q4_q5.py 4 5` (about two minutes). Lists the occupancy states for largest rainbows of four and five pairs and checks the facts used in the final exchange steps. The states that remain are excluded by the written argument, not by the program.
- `python3 verify_q6.py 8` (seconds). Largest rainbow of six pairs.
- `python3 verify_pair_profiles.py 4 4 5 5 5 7200` (about one minute). Five rows with 4, 4, 5, 5 and 5 disjoint pairs have a rainbow of four pairs. The last number is a time limit in seconds.
- `python3 verify_near_saturation_q5.py near_saturation_q5_cases.json full` (about three minutes). Seven rows with eight disjoint pairs each have a rainbow of six pairs.

The argument is in Appendix C. The last step for largest rainbows of four and five pairs is a written argument there, not a program. For eight agents the theorem needs the runs of `verify_q4_q5.py`, `verify_q6.py` and `verify_near_saturation_q5.py` and, from the folder `support5_six_seven`, both programs there. The run with 4 4 5 5 5 is a further check that the proof does not use for Theorem 9; it is needed for Theorem 10.

## rankcap4_six: Theorem 10

- `python3 verify_rank_profiles.py` (about one minute). 201,376 rank profiles; 80 and then 39 remain open after the counting steps, and one after the lemmas below.
- `python3 verify_near_saturation.py` and `python3 verify_five_by_three_pairs.py` (seconds each).
- `python3 verify_pair_profiles.py P 1200` for the nine profiles P = `4 4 4 5 5`, `4 4 5 5 5`, `4 5 5 5 5`, `4 4 4 4 6`, `4 4 4 5 6`, `4 4 5 5 6`, `4 4 4 6 6`, `4 4 5 6 6`, `4 4 6 6 6`.
- `python3 verify_saturation.py T 600` for the thirteen types T = AAAAA, AAAAB, AAABB, AABBB, ABBBB, AAAAC, AAAAD, AAABC, AAABD, AABBC, AABBD, ABBBC, ABBBD.
- `python3 verify_colored.py 3600` (about four minutes; it took over 20 minutes on a computer busy with other runs). 34,560 colored pair systems, none can be completed.

The whole folder takes 10 to 20 minutes on an idle computer. A run that reaches its time limit proves nothing. The argument is in Appendix C. The theorem needs all these runs.

## four_rows: a second proof for four rows with bounded games

The paper uses the four-agent theorem of Christodoulou and coauthors instead and does not need this certificate.

- `python3 verify_four_rows.py` (seconds). Reads `four_rows_certificate.gz` and checks every step.

Claim certified: take four rows with three pairwise disjoint local games each. If no four disjoint winners, one per row, exist, then every local game of one row is also a local game of each other row. The certificate assumes one game that is absent from another row and derives a contradiction. Its rules are: a whole block wins (I); a set is assumed to win (A); if three rows have disjoint winners, the trace of their union in every block of the fourth row wins, since otherwise the rest of the block would serve that row (D); symmetries that keep the first two rows and the marked block (S); two disjoint sets cannot both win in one game, which also turns a contradiction from an assumed set into the statement that its complement wins (X). The closing step (Z) uses the same claim for three rows with two games each, which has a short written proof: let a game of row b on the block B1 not be a game of row a, let A0, A1 be the blocks of a, B0 the other block of b, and C0, C1 those of c, all filled up so that the blocks of a row cover all goods. For some q the row b wins with the part of A_q in B0, and for some r the row a wins with the part of A_(1-q) in C_r. If there is no full packing, row c wins with the part of C_(1-r) in A_q and B0, which avoids A_(1-q) and B1. The games of a and b on these two blocks differ, so a and b have disjoint winners there, a contradiction.

## stock: Theorem 3 for six agents, a step of Theorem 4, and a counting check

- `python3 stock_closure.py` (about one minute) writes `stock_closure.json`: 670 of the 924 count profiles of six rows are excluded, and the largest sum among the others is 19. `python3 verify_stock_closure.py` (about half a minute) checks this file.
- `python3 edge_colorings.py` (seconds): the edge colorings in the case of four roles in the proof of Theorem 4. None exists. With the option `--z3` the four systems of the text are decided again by the solver z3 (Python package `z3-solver`).
- `node transition_count_check.js` (Node.js). Largest number of ordered pairs in the transition argument for five to nine blocks: 15, 24, 35, 48, 63.

## grid: Theorem 11, on which Theorem 12 and Theorem 14 for r = 3 without extra zones rest

- `python3 verify_grid.py` and `python3 verify_grid_sets.py` (seconds). Two programs for the same certificates `grid_n6_certificates.json`: 18 unions, 4 diagonal partitions (the program prints "4 line partitions"), 16 profiles. Parts II and III of the proof are written arguments and have no program.

## triangle: Theorem 15

- `python3 verify_triangle.py` (one to two minutes). Rebuilds the 294 packings of `triangle_fullgrid_core.json` and checks that they give exactly the 706 variables and 1,683 clauses of `triangle.cnf`.
- `python3 verify_renumbering.py` (seconds). The file `triangle.renumbered.cnf` is the same formula with other variable numbers.
- `python3 verify_drat.py triangle.renumbered.cnf triangle.drat` (seconds). Checks the proof that the formula has no solution. The file `triangle.drat` contains the 88 added clauses only; the deletion lines of the original file were removed, because the proof does not need them.
- `python3 solve_with_z3.py triangle_fullgrid_core.json` is optional; it needs the Z3 library under its Linux name `libz3.so.4`.

## field_planes: Theorem 17 and Theorem 19

- `python3 verify_f7_first.py` or `node verify_f7_first.js` (seconds): Theorem 17, geometry I. The Python program reads the certificate from the second line of the JavaScript file.
- `python3 verify_f7_second.py` (seconds): Theorem 17, geometry II, from the paths in `f7_second_paths.txt`. The C++ program `f7_second_paths.cpp` finds these paths: `g++ -O3 -std=c++17 f7_second_paths.cpp -o f7_second_paths`.
- `python3 verify_f8.py`, or `node verify_f8_delta7.js` and `node verify_f8_delta12.js` (seconds): the certificates for Theorem 19, geometries III and IV. The counting that fixes the core types is a written argument.

## rank_profiles: the rank profiles and the crossed construction in Section 9

- `python3 verify_rank_profiles.py` (seconds): the two rank vectors with twelve and thirteen carriers.
- `python3 verify_rank_profile_bound.py` (about eight minutes): Proposition 5. It builds the 6,192 constraints and shows by a complete search that no set of at most eleven hosts meets all of them.
- `rank_bound_second.cpp`: a second program for the same bound, with another construction of the constraints and another search (under one minute): `g++ -O2 -std=c++17 -static rank_bound_second.cpp -o rank_bound_second && ./rank_bound_second`.
- `python3 rank_constraints.py` (under one minute): writes the constraints and a formula for at most eleven hosts. It does not decide the formula.
- `python3 verify_crossed_geometry.py` (seconds): the incidences of Theorem 20. The exclusions are written arguments in the paper.

## graph_matching: Proposition 4 (all need Node.js)

- `node six_by_six.js`: the first statement of Proposition 4 (six matchings of six edges). `node six_by_six_orbits.js`: a check of its symmetry reduction.
- `node mixed_666665_stage1.js` and `node mixed_666665_stage2.js`: the second statement (one of the six matchings has five edges). The two stages together cover all cases: stage 1 takes all cases in which the matching of five edges belongs to one of the four rows of the largest rainbow, and the first eight types of the other cases; stage 2 takes the last two types. They are the runs made for this version. `mixed_666665.js` and `mixed_666665_hitting.js` are the same two programs with the full loops; each covers all cases, but they were not run in this form. `supplement/graph_matching.md` says which lines differ.
- `node five_by_five.js`: five matchings with five edges, which the second statement uses. `node four_by_five.js`: four matchings with five edges.

A line with `COUNTER` would show a counterexample; there is none. `mixed_666665.json` in the folder `output` collects the counts of the two stages.

## auxiliary_objective: the weighted objective in Section 11

- `python3 verify_dp.py instance.json` (seconds) and `python3 verify_exhaustive.py` (about two minutes; it compiles `enumerate.cpp` and needs `g++`; it makes a temporary folder inside this folder and removes it). Five agents, twelve goods, unique critical weights (4, 5, 5, 5, 5)/24, largest score 35, and 34 when every agent is served.
- `python3 list_all_optima.py` (seconds) writes again `all_optimal_allocations.csv` (7,744 allocations) and `optimal_summary.json`.
- `g++ -O3 -std=c++17 -static count_optimal_assignments.cpp -o count_optimal && ./count_optimal < instance.txt`: the same counts by listing all assignments.

The instance has an allocation that serves every agent; it is a counterexample only to the auxiliary objective.

## low36: the two examples with 36 low goods in Section 10

- `python3 verify_low36.py` (seconds). Prints `SAT? False` for both: the listed packings exclude every choice of local games in these two arrangements.

## Times and expected last lines

| Folder | Program | Time | Last line |
|:--|:--|:--|:--|
| support5_six_seven | `verify_local_support5.py` | 21 s | `OK all 7 relevant types` |
| support5_six_seven | `verify_near_saturation.py` | 16 s | `OK independent near-saturation replay` |
| support5_eight | `verify_q4_q5.py 4 5` | 144 s | `OK q5 final unique low state rich3, double-core2, singleton-core3` |
| support5_eight | `verify_q6.py 8` | 9 s | `OK 8 [308, 1, 0]` |
| support5_eight | `verify_pair_profiles.py 4 4 5 5 5 7200` | 197 s | OK (4, 4, 5, 5, 5) ... |
| support5_eight | `verify_near_saturation_q5.py ... full` | 220 s | `OK independent full ...` |
| rankcap4_six | `verify_rank_profiles.py` | 113 s | `OK only homogeneous full-pair maximum4 unresolved` |
| rankcap4_six | `verify_near_saturation.py` | 25 s | `OK independent near-saturation replay` |
| rankcap4_six | `verify_five_by_three_pairs.py` | 11 s | `OK independent exact five rows of three pairs ...` |
| rankcap4_six | `verify_pair_profiles.py, nine profiles` | 20 to 447 s each | OK (4, 4, 4, 4, 6) ..., and so on with the profile |
| rankcap4_six | `verify_saturation.py, thirteen types` | 26 to 124 s each | `OK AAAAA ..., and so on with the type` |
| rankcap4_six | `verify_colored.py 3600` | 864 s | `OK Counter({'extend': 60310, 'capacity_reject': 44742, 'normalized': 34560}) ...` |
| four_rows | `verify_four_rows.py` | 9 s | `OK four-row certificate ...` |
| stock | `stock_closure.py` | 53 s | `total zeros 670 max 19 ...` |
| stock | `verify_stock_closure.py` | 26 s | `OK all 670 DAG entries and exact 254-survivor saturation; ...` |
| stock | `edge_colorings.py --z3` | 3 s | `OK z3 agrees` |
| stock | `transition_count_check.js` | 53 s | `{"n":9,"total":504,"best":63,"nodes":4760}` |
| grid | `verify_grid.py` | 21 s | `OK: 18 unions, ... 16 exact Horn contradictions.` |
| grid | `verify_grid_sets.py` | 18 s | `OK independent set replay ... 262 total authenticated derivation nodes` |
| triangle | `verify_triangle.py` | 135 s | `OK independent physical global signature replay 294 descriptors 706 nonconstant variables 1683 exact matching clauses` |
| triangle | `verify_renumbering.py` | 12 s | `OK exact triangle clause-by-clause bijective renumber mapping 706 used variables 1683 clauses` |
| triangle | `verify_drat.py` | 15 s | `EXACT DRAT OK ... proof adds 88 deletions 0 ...` |
| triangle | `solve_with_z3.py` | 7 s | `UNSAT` |
| field_planes | `verify_f7_first.py, verify_f7_first.js` | 10 s, 15 s | OK ... stock implications (8) |
| field_planes | `f7_second_paths (C++)` | 6 s | `SCC contradiction 23` |
| field_planes | `verify_f7_second.py` | 13 s | `OK independent second punctured F7 short two-way implications ...` |
| field_planes | `verify_f8.py` | 18 s | `OK independent GF8 set/DP check ...` |
| field_planes | `verify_f8_delta7.js, verify_f8_delta12.js` | 8 s, 17 s | `OK delta 7 types 70 disjoint star worlds 560; OK delta 12 types 70 disjoint star worlds 910` |
| rank_profiles | `verify_rank_profiles.py` | 23 s | `OK exact profile 13 forced trace plus four stock ...` |
| rank_profiles | `verify_rank_profile_bound.py` | 446 s | a set of twelve carriers meets all constraints: ... (the line before says that none of eleven does) |
| rank_profiles | `rank_bound_second (C++)` | 15 s | hitting set of size <= 12: EXISTS, nodes 68646 (for 11 it says NONE) |
| rank_profiles | `rank_constraints.py` | 88 s | `rank bound CNF 402 6913 written; satisfiability not decided` |
| rank_profiles | `verify_crossed_geometry.py` | 11 s | `OK independent K4 crossed-core intersections ...` |
| graph_matching | `six_by_six.js` | 1152 s | a line with "THEOREM":true, finalCases 8 and completionNodes 546306 |
| graph_matching | `six_by_six_orbits.js` | 987 s | one line with "OK":true |
| graph_matching | `mixed_666665_stage1.js` | 1065 s | FULL: true, then the counts |
| graph_matching | `mixed_666665_stage2.js` | 621 s | FULL: true, then the counts |
| graph_matching | `five_by_five.js` | 16 s | FULL: true, then the counts |
| graph_matching | `four_by_five.js` | 39 s | FULL: true, then the counts |
| auxiliary_objective | `verify_dp.py instance.json` | 16 s | a JSON text that ends with "det": -525 |
| auxiliary_objective | `verify_exhaustive.py` | 90 s | `OK 720 complete count vectors, 21 serving, weighted maximum 35, serving maximum 34, and one line of explanation` |
| auxiliary_objective | `list_all_optima.py` | 37 s | a JSON text that ends with "best_serving_integer_score": 34 |
| auxiliary_objective | `count_optimal_assignments (C++)` | 44 s | serving witness ... |
| low36 | `verify_low36.py` | 13 s | ... SAT? False ..., for both files |

## What was changed for this repository

Folders and files have new names, and the paths inside the programs follow them; most programs now find their data next to themselves. The word that marks success is `OK` in the programs and in the saved outputs. `f7_second_paths.cpp` has one more header line, `triangle.drat` has lost its deletion lines, and `verify_exhaustive.py` links the C++ program statically. No computation was changed. The programs that searched for the certificates are not included, because the checks do not need them.
