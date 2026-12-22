# A joint equidistribution theorem for the patterns 2314 and 3124

## In short

Write the numbers 1 to n in some order. Two things can be read off.

- **A pattern.** The order `2 5 3 1 4` contains the pattern 2314, because the numbers 2, 3, 1, 4 stand in it from left to right, relatively ordered like 2314. They need not be neighbours. The order `1 5 3 2 4` contains no such four numbers. We say that it *avoids* 2314.
- **A descent.** This is a place where a number is followed by a smaller one. `2 5 3 1 4` has two descents, 5 to 3 and 3 to 1. The numbers 5 and 3 are its *descent tops*.

**The theorem: 2314 and 3124 are indistinguishable by descent tops.** Choose any length and any set of numbers. Exactly as many orders of that length with this set of descent tops avoid 2314 as avoid 3124. This stays true if we also fix the set of *right-to-left maxima*, the numbers that are larger than everything to their right.

The joint statement gives two cases of a conjecture of Alexander Burstein, which sorts the 24 patterns of length four by descent tops (Conjecture 11). We found no earlier proof of these two cases. The theorem also gives the link that Oleksandr Hroskopf's thesis leaves open in its conjecture on the number of descents (Conjecture 29).

- **What is proved here:** the theorem for 2314 and 3124, and the same equality of descent-top sets for 2431 and 3241. Both proofs are by hand and complete.
- **What depends on others:** the two full conjectures. They also need published theorems and, for Burstein's, preprints from October 2026 that have not been refereed. One article (Zhou, Zang and Yan) we could not read, and we rely on Burstein's restatement of it. We did not check those proofs. The tables below list every ingredient.
- **Status:** one AI referee checked the proof notes step by step, with its own programs, and found no error. A second AI referee read a draft of this paper, including the step to 2431 and 3241, with its own programs up to length 10. It found no mathematical error and asked for changes of wording and credit, which we made. Not checked in Lean, not peer reviewed. No human expert has reviewed it.

## The results

1. **Theorem 1.** For every n and all sets S and R, the permutations of length n that avoid 2314, with descent-top set S and right-to-left maximum value set R, are as many as those that avoid 3124 with the same S and R.
2. **Corollary 3.** For every length, 3241 and 2431 have the same distribution of descent-top sets, also jointly with the values of the right-to-left minima.
3. **Corollary 4, Burstein's Conjecture 11, given the results in the first table.** The classes with more than one pattern are {1243, 3412}, {1423, 2413}, {2143, 3421}, {2314, 3124} and {2431, 3142, 3241, 4132}. Conjecture 12 in the same paper, the corresponding statement for descent bottoms, follows in the same way.
4. **Corollary 5, Hroskopf's Conjecture 29, given the results in the second table.** By the number of descents, the 24 patterns form four classes of five patterns and four single patterns.
5. **Limits.** The equality fails at length 5 if the *positions* of the right-to-left maxima are fixed too. It also fails on some non-square Ferrers boards.

**For Burstein's Conjecture 11**

| Patterns | Source | Status |
|---|---|---|
| 1243, 3412 | Zhang and Zhao, Theorem 1.3 | preprint, proof not checked |
| 1423, 2413 | Zhou, Zang and Yan | journal article, not read; cited as restated by Burstein, Theorem 18 |
| 2143, 3421 | Dong, Liu and Zhao, Theorem 1.1; Zhang and Zhao, Theorem 1.2 | two preprints, proofs not checked |
| 2314, 3124 | this paper | proved here |
| 2431, 3241 | this paper | proved here |
| 3142, 3241, 4132 | Zhou, Zang and Yan | journal article, not read; cited as restated by Burstein, Theorem 18 |

**For Hroskopf's Conjecture 29** (the other patterns follow by symmetry)

| Patterns | Source | Status |
|---|---|---|
| 1423, 2413, 2314 | Bloom, Theorem 2.1 and Corollary 2.1 | published, used and not re-proved |
| 1243, 2341 | Yan, Ge and Zhang, Theorem 1.3 | published, used and not re-proved |
| 1432, 2143 | Hroskopf, Theorem 10 | thesis; separate computer-assisted check in the paper |
| 2314, 3124 | this paper | proved here |

Martin Klazar's report on the thesis asks about one sentence on p. 23. There is a small slip in that sentence. Naming a different position repairs it, and the rest of the argument is not affected. The paper gives the details.

In both cases an exact count shows that the listed classes are different: lengths up to 8 suffice for descent-top sets, and lengths up to 7 for the number of descents.

## How the proof works

Read a permutation from its largest number down. The numbers still to come lie in gaps between those already read, and avoiding a pattern is a rule about which gap may be used next. A small identity between these rules removes the descents from the problem. What remains is to count fillings of a staircase-shaped diagram. The two patterns lead to two families of fillings, and both are built by the same kind of machine, with words in two letters as its states. Two changes of variables turn one machine into the other. The proof shows that the numbers are equal, but it does not give a direct matching of the permutations.

## Guide

| Path | Contents |
|---|---|
| [paper/paper.pdf](paper/paper.pdf) | The draft paper. **Start here**: Section 1 has the results, Section 2 the idea and a small example |
| [check/verify.py](check/verify.py) | Theorem 1 up to length 8, compared with the transfer rules of the proof |
| [check/classes.cpp](check/classes.cpp) | The classes for descent tops and descent bottoms, and Corollary 3, up to length 9 |
| [check/classification.py](check/classification.py) | The classes for the number of descents, and the finite check of Hroskopf's Theorem 10 |
| [check/examples.py](check/examples.py) | The examples and small tables in the paper, and a second program for the descent-top classes up to length 8 |
| [check/referee/](check/referee/) | The first referee's own programs, described below |
| [check/run.sh](check/run.sh) | Runs everything and compares the output with the `.log` files |

The referee's programs, each with its output in a `.log` file of the same name. Logs ending in `-all` are from the larger runs.

| Program | What it does |
|---|---|
| `joint.cpp` | Theorem 1 for every pair of sets, up to length 11 (up to 13 in the larger run) |
| `slots.py` | The rules for gaps against direct counting, and the identity that removes the descents (Section 3) |
| `fillings.py` | The translation into fillings, the three families, and the rules for the machines (Sections 4 and 5) |
| `algebra.py` | The operator identities behind the two changes of variables (Sections 6 and 7) |
| `sequences.cpp` | The three machines for all sequences of up to 20 steps |
| `witness.py` | An example where two families differ if the row sums are fixed (Remark 21) |
| `boards.py` | Ferrers boards and positions of right-to-left maxima (Section 8). `NE` is the orientation used in the paper |
| `classification.py`, `klazar.py` | The classes for the number of descents, Hroskopf's Theorem 10, and the sentence on p. 23 |

We renamed four of the referee's files and changed comments, output labels and import names. In `algebra.py` the printed range of the last test is corrected. The computations are unchanged.

## Check it yourself

```sh
sh check/run.sh         # about half a minute on one core, should end with ALL CHECKS PASS
sh check/run.sh all     # also the largest ranges: about five minutes and 3.5 GB of memory
cd paper && tectonic -X compile paper.tex
```

This needs Python 3.10 or later and a C++20 compiler, and no packages. The proofs of Theorem 1 and Corollary 3 do not depend on the programs. The separation of the classes, and our check of Hroskopf's Theorem 10, do.

## Credit and prior work

- **The conjectures:** A. Burstein, [DMTCS 26:1 (2025), Article 8](https://doi.org/10.46298/dmtcs.12636), [arXiv:2306.08065](https://arxiv.org/abs/2306.08065), with a check up to length 10. The paper also points out that the pairs 2431, 3241 and 2314, 3124 are related by turning values upside down, which is the relation that Corollary 3 uses. The problem is also stated in a [Dagstuhl report](https://drops.dagstuhl.de/storage/04dagstuhl-reports/volume13/issue03/23121/html/DagRep.13.3.49/DagRep.13.3.49.html). O. Hroskopf, [thesis, Charles University, 2026](https://hdl.handle.net/20.500.11956/213336).
- **Parts of the theorem that follow from earlier work:** all descent-top sets that omit the largest number (Burstein, Theorems 1 and 3), the case of exactly one descent (J. B. Gil and J. A. Tomasko, [arXiv:2112.03338](https://arxiv.org/abs/2112.03338)), and hence all sets with a single descent top, and right-to-left maxima alone, without descents (Z. Stankova and J. West, [2002](https://doi.org/10.1023/A:1015016625432); A. M. Baxter, [arXiv:1201.4767](https://arxiv.org/abs/1201.4767)).
- **The other cases of the classifications:** R. D. P. Zhou, Y. Zang and S. H. F. Yan, [JCTA 204 (2024)](https://doi.org/10.1016/j.jcta.2024.105863). Y. Dong, L. L. Liu and T. Zhao, [arXiv:2610.01077](https://arxiv.org/abs/2610.01077). Z.-R. Zhang and H. Zhao, [arXiv:2610.30975](https://arxiv.org/abs/2610.30975). J. Bloom, [arXiv:1305.6616](https://arxiv.org/abs/1305.6616). S. H. F. Yan, H. Ge and Y. Zhang, [arXiv:1410.2933](https://arxiv.org/abs/1410.2933).
- **One step of the proof** is contained in Theorem 12 of T. Guo, C. Krattenthaler and Y. Zhang, [arXiv:1802.09856](https://arxiv.org/abs/1802.09856). The idea comes from there. The paper gives its own proof, found by the first AI referee.
- **Close neighbours:** N. Castronuovo, [arXiv:2611.30791](https://arxiv.org/abs/2611.30791), has the same pair on involutions, where the equality is immediate. Z. Yang and F. Zhao, [arXiv:2612.10924](https://arxiv.org/abs/2612.10924), refine other equivalences. Y. Wang, Q. Fang, S. Fu, S. Kitaev and H. Li, [arXiv:2502.10128](https://arxiv.org/abs/2502.10128), have the same pair by the number of descents for a different kind of pattern, in which the first three numbers must be neighbours. Neither result contains the other.
- **No conflict:** a [public disproof](https://itsdavis.com/solved-conjectures/results/burstein-descent-top-shape-wilf/proof/) of Burstein's Conjectures 16 and 17 concerns non-square boards. Our theorem is about ordinary permutations.

**What the searches found.** Three searches on 22 December 2026, one for the proof notes and two by separate AI sessions, covered arXiv, DataCite, Zenodo, zbMATH Open, OEIS, Semantic Scholar, and public lists of open problems and AI-assisted results. They found no proof of the theorem, of its versions for descent-top sets or for the number of descents at all lengths, or of the link between 2431 and the rest of its class. This is all we mean when we say that we found no earlier proof.

**The searches have limits.** Queries for citing works were rate-limited. Work that is not indexed, or that mentions the subject only inside the text, can be missed. That we found nothing does not prove priority. If you know of earlier work, please open an issue.

**What was not read.** The article of Zhou, Zang and Yan was not accessible to us. Of several other papers only the cited statements were consulted. Section 11 of the paper says which. The referees had only the texts of Hroskopf, Bloom, and Zhang and Zhao, and the second one also Klazar's report.

## What is still open

- A checked proof of the whole of Burstein's Conjecture 11. Two of its five classes rest on preprints.
- Hroskopf's Conjecture 30: the same equality for the number of descents when 231 and 312 are both followed by any common pattern of larger numbers. The theorem here covers a single larger number.
- An explicit one-to-one matching between the two families of permutations.
- A Lean formalisation.

## Use of AI

The target was found, and the proofs, programs and text were written, by AI systems (OpenAI's GPT-6.3 Astra and Anthropic's Claude models) under the direction of Finnegan Norris.

## Cite

See [CITATION.cff](CITATION.cff). Please also cite Burstein and Hroskopf for the conjectures.

## Licence

Code and logs: Apache 2.0 ([LICENSE](LICENSE)). Paper: CC BY 4.0 ([LICENSE-paper](LICENSE-paper)).
