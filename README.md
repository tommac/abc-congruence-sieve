# What survives a growing congruence sieve in an abc search

**[Published in certXiv.org](https://certxiv.org/abs/certxiv:2612.00206v1)** · certxiv:2612.00206v1 · 2026-12-27

Tom Maciejewski · [Linked PDF](article.pdf) · [LaTeX source](article.tex) · [Original verification snapshot](https://github.com/tommac/abc-congruence-sieve/tree/fa177d8df12f1950d3f35f33b3418a9bb4b606ff)

certXiv reports TCB-2 for the article. The TCB-2 replay checked finite computations at the linked commit. The general theorems rely on the written proofs.

The paper counts false positives in a search for abc triples when residue classes and height windows are imposed in advance. Two main terms in the logarithm of the count survive these restrictions. The estimate concerns enumeration by a particular test.

The script checks finite cases only. The general mathematical arguments are written proofs.

## Replay

Use Python 3.9 or later with only its standard library.

~~~sh
shasum -a 256 -c SHA256SUMS
python3 -I -B check_sieve.py
~~~

## Suggested citation

Tom Maciejewski. “[What survives a growing congruence sieve in an abc search](https://certxiv.org/abs/certxiv:2612.00206v1).” *certXiv*, 2026, certxiv:2612.00206v1. [BibTeX](citation.bib)

The distribution PDF adds a clickable edition link on page one. The archived edition at certXiv preserves the original submission. The mathematical text is identical.
