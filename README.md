# Unbounded GHZ dimension with rejection of one count reassignment

[PC-90267 proposal](https://github.com/OpenRSI-Foundation/physics-commons/issues/2601) · [Self-contained eight-page proof](sharing.pdf) · [Independent checks](sharing-checks.md) · [Outputs](check_output.txt) · [Work log](log.md) · [Timed excerpts](trace.jsonl)

**Proposed affirmative answer.** Given any number of labels $d$, put $k=\lceil\log_2 d\rceil$. We construct $d$ edge-disjoint perfect matchings of triplets on three parts, each with $N$ paths, where
$$
 N\le\big(2(k+3)^3\big)^{6k+2}.
$$
Every other selection of $N$ sources leaves at least two paths empty. A single count reassignment cannot turn it into an accepted event. The size is an existence bound for each label count, not a claim for all path counts or a practical optical resource estimate.

The main proof uses many types of layers. Each supplies one divisibility test. A long run of correct layers must include every test, even with one hole and one double. The only possible mixed cases have a single edge from one family. Different sets of moving positions let us exclude these cases too.

1. [Statement](sharing.md), [short cyclic orders](short.md), [synchronization](stack.md) and [one-error proof](defects.md).
2. [Layer types](many.md), [two families](families.md), [single minority edge](lone.md), [ports and size bound](budget.md).

Use Python 3.12.3 with assertions enabled, standard library only. [sharing.py](sharing.py) takes three integers: label count, zero-based label and zero-based row. It computes one source without expanding the network. The [inverse](recover.py) reconstructs its row from any of its three paths and its label. To regenerate the PDF use **python3 -B render.py --sharing** with the TeX tools below.

~~~sh
python3 -B sharing.py 37 33 12345
python3 -B sharing_audit.py
python3 -B cut.py
~~~

## Earlier constructions and their diagnostic examples

The [ten-page proof](proof.pdf) and [three-page addendum](doubling.pdf) give weaker size bounds and use different parameters. Neither is needed to read the main proof above.

The first construction adds one new matching. Two coprime divisibility tests exclude mixed selections apart from one new edge or one omitted new edge. In those two cases the cyclic orders of the synchronization ports matter.

The addendum doubles the number of labels instead. Two copies of the synchronized system use different sets of active ports. A minority edge that moves to a third layer would force a deficit in an untouched cell there. To read just the stronger argument, use pages 1–6 of the main proof, the run argument on page 7, the prime count on page 9 and the addendum.

1. [Statement and model](statement.md), [cyclic orders](orders.md).
2. [Synchronizing old labels](stack.md), [one-error proof](defects.md).
3. [Two kinds of layer](layers.md), [new matching and counts](counts.md), [exceptional edges](exceptions.md).
4. [Reusable ports and induction](induction.md), [size bound](size.md), [finite checks](checks.md).
5. [Doubling the label set](double.md), [mixed selections](minority.md), [retaining ports and bounding size](doubling-bound.md).

### Reproduction of the earlier versions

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

The two-label check is unrestricted; the three-label check tests the two surviving exceptional counts with the first two parts exact. These are finite diagnostics only. For the stronger bound, [double.py](double.py) takes the number of labels and a zero-based row. [Double audit](double_audit.py) checks the two cell maps and counts for a four-label example with 4,725 vertices per part (two-label leaves 5 and 3, p=5, q=7 and L=9). [Branch checks](branch.py) test each possible minority family on the raw triples with A and B counts exact, plus satisfiable controls.

~~~sh
python3 -B double.py 5 100
python3 -B double_audit.py
python3 -B branch.py cadical
~~~

To regenerate the PDFs use **python3 -B render.py** and **python3 -B render.py --double** with Pandoc and pdfLaTeX including newtx, sourcesanspro, titlesec and fancyhdr.

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal contributions (50% each): supervision and computing resources. OpenAI Codex (gpt-6.3-astra xhigh) for research, derivation, code, checks and writing. Original text and data CC BY 4.0; original code Apache-2.0.
