# Map of the proofs

This file shows where each statement of the paper (Version 1.0) is proved and what it depends on. The paper contains the full statements. "Hand" means a written proof, "computation" an exact finite computation described in `code/README.md`.

## Results taken from others

- **Erdős, Ko and Rado (1961)** and **Frankl and Wang (2024)**: intersecting families; used in Theorem 2.
- **Meshulam (2003)**: a topological form of Hall's theorem and a bound on connectivity; used in Lemma 25 and Lemma 26 and through them in Theorem 6, Proposition 2 and Theorem 7.
- **Christodoulou, Christoforidis, Mastrakoulis and Sgouritsa (2025)**: at most four agents, and two types of valuations; used in Theorem 5, Theorem 7 and in a consequence of Lemma 8.
- **AFTD formal development (2026)**, web pages, reported as verified in Lean 4, not rebuilt by us: the five-agent theorem (used in Theorem 5, Theorem 9, Theorem 10 and a consequence of Lemma 7) and the theorem on three types of menus (Theorem 8, used in Theorem 7). Lemma 1 and Lemma 5 are also theirs; the paper contains proofs.

## Statements

| Statement | Proved in | Depends on |
|:--|:--|:--|
| Lemma 1, Lemma 2 | Section 2, Section 3; hand | nothing outside the paper |
| Theorem 1 | Section 3; hand | Lemma 2 |
| Lemma 3, Theorem 2 | Section 4; hand | Erdős, Ko and Rado; Frankl and Wang |
| Lemma 4, Lemma 5, Lemma 6, Corollary 1, Lemma 7, Lemma 8, Lemma 9, Lemma 10 | Section 5; hand | for six rows, the consequence of Lemma 7 uses the five-agent theorem, and that of Lemma 8 for two reserved carriers the four-agent theorem |
| Theorem 3 | Section 5; hand | Lemma 10; for six rows there is also a computation (`code/stock`) |
| Theorem 4, Lemma 11, Lemma 12 | Section 5; hand | the lemmas before them; `code/stock/edge_colorings.py` confirms one step |
| Lemma 13, Lemma 14, Proposition 1 | Section 5; hand | the lemmas before them |
| Theorem 5 | Section 5; hand | Theorem 4, Proposition 1; five-agent theorem; four-agent theorem |
| Lemma 24, Theorem 21 | Appendix A; hand | nothing outside the paper |
| Lemma 25, Lemma 26 | Appendix A; hand | Meshulam (2003) |
| Lemma 15, Proposition 3, Lemma 16, Lemma 17, Theorem 6, Proposition 2 | Section 6; hand | Appendix A |
| Lemma 18, Lemma 19, Lemma 20, Theorem 22 | Section 7, Appendix B; hand | Appendix A, Section 6 |
| Theorem 7 | Section 7; hand | Theorem 8 (AFTD); both theorems of Christodoulou and coauthors; the lemmas of the row above |
| Theorem 9 | Appendix C; hand and computation | five-agent theorem; `code/support5_six_seven`, `code/support5_eight` |
| Theorem 10 | Appendix C; hand and computation | five-agent theorem; `code/rankcap4_six` |
| the lemmas and propositions of Appendix C (Lemma 27 to Lemma 43, Proposition 6 to Proposition 13) | Appendix C; hand and computation | five-agent theorem for Lemma 28 and Lemma 40; programs as in the table at the end of Appendix C |
| Lemma 21 | Section 9; hand | nothing outside the paper |
| Theorem 11 | Section 9; hand and computation | Lemma 21; `code/grid` |
| Theorem 12 | Section 9; hand | Lemma 21, Theorem 11 |
| Theorem 13 | Section 9; hand | Lemma 21 |
| Theorem 14 | Section 9; hand | Lemma 21; for three-by-three grids without extra zones Theorem 12, for two-by-two grids without extra zones Theorem 13 |
| Proposition 4, Corollary 2 | `supplement/graph_matching.md`, Section 9; computation | `code/graph_matching` |
| Lemma 22, Corollary 3 | Section 9; hand | nothing outside the paper |
| Theorem 15 | Section 9; computation | `code/triangle` |
| Theorem 16, Theorem 18, Lemma 23, Theorem 20 | Section 9; hand | nothing outside the paper; `code/rank_profiles/verify_crossed_geometry.py` checks the incidences of Theorem 20 |
| Theorem 17 | Section 9; computation | `code/field_planes` |
| Theorem 19 | Section 9; hand and computation | Lemma 23; `code/field_planes` |
| Proposition 5 | Section 9; hand and computation | `code/rank_profiles`, two different searches |

Two further facts in Section 10 and Section 11 rest on computation: the examples with 36 low goods (`code/low36`) and the auxiliary weighted objective (`code/auxiliary_objective`).
