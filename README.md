# Structural Barriers and Bounded-Locality Guarantees for Half-Maximin Share

Counterexample Structure, Heterogeneous Locality and Exact Geometry

**Work in progress.** The latest version is always in this repository: check here for updates.

Tohid Atashbar. Version 1.0, 28 December 2026. Not yet peer reviewed.

DOI: https://doi.org/10.5281/zenodo.25707725 (all versions); https://doi.org/10.5281/zenodo.25707726 (Version 1.0)

In plain words: indivisible goods are divided among agents. An agent's maximin share is the value she can secure for herself by cutting the goods into as many bundles as there are agents and taking the worst one. We ask whether everybody can always receive at least half of this value when valuations are subadditive, that is, when two bundles together are worth no more than the sum of their separate values. The general question is open for six or more agents. We translate it into a packing problem, show what a failure would have to look like, prove that no failure exists when all but two agents (in one case all but three) have simple local rules, and settle several specified arrangements of goods, some of them for arbitrarily many agents and some with the help of exact computation.

## Abstract

We study whether every agent can receive half of her maximin share of indivisible goods under normalized monotone subadditive valuations. The answer is yes for at most four agents and, by a formal proof of the AFTD project, for five; beyond five it is open. In a known equivalent form, each of n agents has n disjoint monotone self-dual local games, and each agent must receive a winning set. For n>=5, in every failure two agents together have n+2 disjoint winning sets, in one of three patterns. In a failure with the fewest agents this surplus grows logarithmically; this bound says nothing below about 1.2 x 10^129 agents and exceeds the first result only from about 10^257. Allocations exist for any number of agents if all but two have only games with at most four relevant goods, or, given an AFTD theorem on three types of agents, if all but three do and one of them has a winning set of at most two goods. Given the five-agent theorem, computer-assisted proofs cover six to eight agents if all games have at most five relevant goods, and six agents if, for five of them, minimal winning sets have at most four goods. We restrict six-agent failures and prove existence, partly by computer, for grid and finite-field arrangements. The general question remains open. The results are not yet peer reviewed.

## Contents

- `paper/`: the text (`structural_barriers_and_bounded_locality_for_half_maximin_share.pdf`) and its LaTeX source, one file with the reference list inside.
- `supplement/`: the description of one enumeration, the statement on graph matchings.
- `code/`: the programs, their certificates and their saved outputs. See `code/README.md`.
- `PROOF_MAP.md`: which statement is proved where and what it depends on.
- `CHANGES.md`: what each version added.

To rebuild the PDF, run `pdflatex` three times on the `.tex` file in `paper/`.

## Results and their status

For at most four agents the answer is known (Christodoulou and coauthors), and for five agents there is a formal proof of the AFTD project, which we did not rebuild. The equivalent packing problem (Lemma 1) is also known from that project.

Proved in the paper:

1. With five or more agents, every failure has two agents who together have two more disjoint winning sets than there are agents, in one of three patterns (Theorem 1). This carries information for six or more agents.
2. In a failure with the smallest number of agents, this surplus grows at least logarithmically in the number of agents (Theorem 2, with published theorems of Erdős, Ko and Rado and of Frankl and Wang). The bound says nothing below about 1.2 x 10^129 agents and improves on the first result only from about 10^257.
3. Allocations exist for any number of agents when all but two have local games with at most four relevant goods (Theorem 6, with published results of Meshulam).
4. Restrictions on the largest families of disjoint winning sets in a failure (Theorem 3, Theorem 4), and existence for the arrangements of Theorem 13, Theorem 16, Theorem 18 and Theorem 20, and for those of Theorem 14 except one case.

Proved given results of others:

5. Allocations exist for any number of agents when all but three have local games with at most four relevant goods and one of the three has a winning set of at most two goods (Theorem 7). This uses a theorem of the AFTD project on three types of menus and two theorems of Christodoulou and coauthors.
6. Theorem 5 on six agents, given the five-agent theorem and the four-agent theorem.

Computer-assisted:

7. Given the five-agent theorem: six, seven and eight agents whose local games have at most five relevant goods (Theorem 9), and six agents, five of whom have only minimal winning sets of at most four goods (Theorem 10). The proofs are in Appendix C.
8. The six-agent grid (Theorem 11) and Theorem 12, the triangle arrangement (Theorem 15), two pairs of punctured planes (Theorem 17), the nonlinear planes for eight agents (Theorem 19, for one of the two geometries only under a condition), the statement on six matchings (Proposition 4) and Proposition 5.

## Limits

Whether half of the maximin share can be guaranteed for six or more agents with arbitrary subadditive valuations remains open. The results on failures are necessary conditions, not existence results. The existence results hold for profiles of local games with the stated bounds or the stated geometry, and a general subadditive valuation need not lead to such games. The computer-assisted results depend on the correctness of the programs. No proof of ours was checked by a proof assistant.

## How to check

The proofs are in the paper; `PROOF_MAP.md` shows their order. The programs use exact integers and finite sets. Most need only Python 3, for example:

```
cd code/triangle
python3 verify_triangle.py
python3 verify_renumbering.py
python3 verify_drat.py triangle.renumbered.cnf triangle.drat
```

`code/README.md` gives the commands for every statement, the running times, and which programs need Node.js, the package z3 or a C++ compiler. The checks for Theorem 9 and Theorem 10 are in the folders `support5_six_seven`, `support5_eight` and `rankcap4_six`; there is no short version of them.

## How this work was carried out

The modeling work in this paper was carried out by the author with the use of three AI systems, Astra 6.3 (OpenAI), and Claude Fable 5.2 and Claude Opus 5.6 (Anthropic), along with his own AI modeling tool, Economic Modeling Studio ("The Studio"), https://github.com/tatashbar/Economic-Modeling-Studio, under the author's direction and step-by-step guidance. The author chose the problem, directed the work at each stage, decided which results to pursue and set the standards of verification. Under that direction the statements, their proofs, the programs and the text were obtained with these systems. A separate check of the whole text, part by part, closed a gap in the proof of Theorem 4 (the case of maximum stocks that use three rows), added hypotheses that were missing in Section 5, and led to the written proofs of Theorem 9 and Theorem 10 in Appendix C and to further credits to earlier work. The programs in the folder `code` were run again for this version, and every run ended with the stated result. The enumeration for the second statement of Proposition 4 was run in two stages: `mixed_666665_stage1.js` and `mixed_666665_stage2.js` are the programs `mixed_666665.js` and `mixed_666665_hitting.js` with changed loop bounds, and together they cover all cases, as `supplement/graph_matching.md` explains. The author is responsible for the content and for any errors. The results have not yet been peer reviewed.

The views expressed in this paper are those of the author and do not necessarily represent the views of the IMF, its Executive Board, or IMF management.

## Licence

Text, certificates and saved outputs: CC BY 4.0. Programs: MIT. See `LICENSE`.

## How to cite

Atashbar, T. (2026). *Structural Barriers and Bounded-Locality Guarantees for Half-Maximin Share: Counterexample Structure, Heterogeneous Locality and Exact Geometry.* Version 1.0, 28 December 2026. https://doi.org/10.5281/zenodo.25707726. https://github.com/tatashbar/half-maximin-share-structural-barriers. See `CITATION.cff`.

> This repository is part of the **experiments** I run in [my AI Studio](https://github.com/tatashbar/Economic-Modeling-Studio) using different AI models. I choose each problem, propose an approach, and guide the work step by step. I follow the main reasoning and decide whether to accept it, reject it, or suggest an alternative. I generally review the text and code at a high level, looking more closely when needed. So if you ask me about a specific detail later, I'll probably need to revisit it to refresh my memory. Any errors are mine. The results have not yet been peer reviewed.
