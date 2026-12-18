# Unbounded GHZ dimension with rejection of one count reassignment

[PC-90267 proposal](https://github.com/OpenRSI-Foundation/physics-commons/issues/2601) · [Ten-page proof](proof.pdf) · [Check output](check_output.txt) · [Work log](log.md) · [Timed excerpts](trace.jsonl)

**Proposed affirmative answer.** Given any number of labels $d$, there are $N$ paths per group and $d$ disjoint perfect matchings of triplets. Every other selection of $N$ sources leaves at least two paths empty. One count reassignment cannot turn it into an accepted event. We give an existence bound $\log_2 N\le(2d+8)(2^{d+1}-3)$, not an efficient experimental design.

The proof is analytic. The central step adds one new matching. Two coprime divisibility tests exclude mixed selections apart from one new edge or one omitted new edge. In those two cases the cyclic orders of the synchronization ports matter.

1. [Statement and model](statement.md), [cyclic orders](orders.md).
2. [Synchronizing old labels](stack.md), [one-error proof](defects.md).
3. [Two kinds of layer](layers.md), [new matching and counts](counts.md), [exceptional edges](exceptions.md).
4. [Reusable ports and induction](induction.md), [size bound](size.md), [finite checks](checks.md).

## Reproduction

Use Python 3.12.3 with assertions enabled. No extra Python packages are needed. [build.py](build.py) gives random access to the triples by label and row instead of expanding the entire network. Even small label counts can have extremely large part sizes. For a three-label sample, the general construction and the shorter diagnostic example, respectively:

~~~sh
python3 -B build.py 3 --row 1
python3 -B build.py 3 --example --row 1
python3 -B audit.py
~~~

The optional [Boolean checks](occupancy.py) accept the path to CaDiCaL (tested with 2.1.2). They use the generated triples and label groups, without encoding the synchronization or residue proofs.

~~~sh
python3 -B occupancy.py 2 cadical
python3 -B occupancy.py 3 cadical
~~~

The two-label check is unrestricted; the three-label check tests the two surviving exceptional counts with the first two parts exact. These are finite diagnostics only. To regenerate the PDF use **python3 -B render.py** with Pandoc and pdfLaTeX including newtx, sourcesanspro, titlesec and fancyhdr.

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal contributions (50% each): supervision and computing resources. OpenAI Codex (gpt-6.3-astra xhigh) for research, derivation, code, checks and writing. Original text and data CC BY 4.0; original code Apache-2.0.
