# Unbounded GHZ dimension with rejection of one count reassignment

**For reviewers of [#2668](https://github.com/OpenRSI-Foundation/physics-commons/issues/2668):** [Expanded local arguments](details.md) · [New small checks](checks-supplement.md) · [Redacted tool activity](trace/README.md) · [Original submission](https://github.com/DelicateNorman/pc-90267/tree/e71076406fbb78cde02d30ff074e03398799db0d). The theorem and seven-page proof are unchanged.

[PC-90267](https://github.com/OpenRSI-Foundation/physics-commons/issues/2601) · [Seven-page proof](eventual.pdf) · [Generator](eventual.py) · [Independent checks](eventual-checks.md) · [Outputs](check_output.txt) · [Work log](log.md) · [Timed excerpts](trace.jsonl)

**Proposed affirmative answer, at every sufficiently large size.** For each $d\ge2$ and every integer $N>F(d)$ we construct $d$ edge-disjoint perfect matchings of triples on three parts with $N$ paths each. Every other selection of $N$ sources leaves at least two paths empty. One count reassignment cannot turn it into an accepted event.

Put $k=\lceil\log_2 d\rceil$ and $s=3k+2$. For the first $s$ primes $p_i$ exceeding $12k+2$, set $M=\prod_i p_i$. A sufficient threshold is
$$
 F(d)=(s-1)M-\sum_{i=1}^s M/p_i,\qquad \log F(d)=3k\log k+O(k\log\log k).
$$
The starting size is not optimized. The lower bound on page 7 applies only to the specified class of doubling methods. The proof does not decide whether polynomial size is possible in general.

1. [Statement and attribution](eventual.md), [single-cycle synchronization](strong.md) and [strong ports](strong-layers.md).
2. [Two families](strong-families.md), [minority edge](strong-lone.md), [all sufficiently large sizes](all-sizes.md), [growth and a method limitation](method-limit.md).

Use Python 3.12.3, assertions enabled, standard library only. The generator prints the first guaranteed size. The second example also computes the last row of label 1 at that size, without enumerating the whole system.

~~~sh
python3 -B eventual.py 2
python3 -B eventual.py 2 25234196 1 25234195
python3 -B eventual_audit.py
~~~

To build the main PDF use **python3 -B render.py --eventual** with the TeX tools below.

## Earlier shared-factor proof (single size for each dimension)

[PC-90267 proposal](https://github.com/OpenRSI-Foundation/physics-commons/issues/2601) · [Self-contained eight-page proof](sharing.pdf) · [Independent checks](sharing-checks.md) · [Outputs](check_output.txt) · [Work log](log.md) · [Timed excerpts](trace.jsonl)

**Previous existence estimate.** Given any number of labels $d$, put $k=\lceil\log_2 d\rceil$. We construct $d$ edge-disjoint perfect matchings of triplets on three parts, each with $N$ paths, where
$$
 N\le\big(2(k+3)^3\big)^{6k+2}.
$$
Every other selection of $N$ sources leaves at least two paths empty. A single count reassignment cannot turn it into an accepted event. The size is an existence bound for each label count, not a claim for all path counts or a practical optical resource estimate.

The earlier proof uses many types of layers. Each supplies one divisibility test. A long run of correct layers must include every test, even with one hole and one double. The only possible mixed cases have a single edge from one family. Different sets of moving positions let us exclude these cases too.

1. [Statement](sharing.md), [short cyclic orders](short.md), [synchronization](stack.md) and [one-error proof](defects.md).
2. [Layer types](many.md), [two families](families.md), [single minority edge](lone.md), [ports and size bound](budget.md).

Use Python 3.12.3 with assertions enabled, standard library only. [sharing.py](sharing.py) takes three integers: label count, zero-based label and zero-based row. It computes one source without expanding the network. The [inverse](recover.py) reconstructs its row from any of its three paths and its label. To regenerate the PDF use **python3 -B render.py --sharing** with the TeX tools below.

~~~sh
python3 -B sharing.py 37 33 12345
python3 -B sharing_audit.py
python3 -B cut.py
~~~

## Earlier constructions and their diagnostic examples

The [ten-page proof](proof.pdf) and [three-page addendum](doubling.pdf) give weaker size bounds and use different parameters. Neither is needed to read the seven-page proof.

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
