# Perfect transfer by hard collisions

Read [the note](proof.pdf) for the model, open threshold question and proposed results. The launch and target masses equal one. Every other mass must be strictly between one third and one in a counterexample. All gaps must start positive and contacts occur one pair at a time.

## Reproduction

Run `sh run.sh` and compare with [output.txt](output.txt). Tested on Python 3.12.3 with python-flint 0.9.0, SymPy 1.14.0 and mpmath. To regenerate the demonstrations run `python3 -B build.py`. For the plot use `python3 -B figure.py` with NumPy and Matplotlib. Compile proof.tex with pdfLaTeX and paths.png, using TeX Live with newtx.

## Challenge format

Run `python3 -B check.py trial.json` on one record. An optional second argument sets the bit precision, with default 400 and minimum 160. A failure can mean insufficient precision. Use exactly the five keys of one record in [examples.json](examples.json).

- `poly` gives an irreducible polynomial over the rationals in ascending degree order. All polynomial coefficients are rational strings, for example "1" or "-5/4".
- `bracket` gives two rational strings isolating a real root. The signs at the endpoints must differ, and an interval evaluation must bound the derivative away from zero throughout. Use a narrow bracket. For rational-only data one may take polynomial ["0","1"] and bracket ["-1","1"].
- `middle` is a nonempty list of interior masses from left to right. Each is a polynomial, in the same format, evaluated at the specified real root. The two unit endpoints are implicit.
- `gaps` gives all initial free gaps, one more than the number of interior masses. Each gap is a polynomial in the same root.
- `word` lists integer edge indices, starting at zero for the leftmost pair.

The program computes all velocities and the gap evolution over the exact field. At every event the prescribed pair must close in positive time while all other gaps remain positive at the event. It checks strict inequalities by ball arithmetic and equalities by polynomial reduction. In particular the final velocities must match exactly.

With no arguments, check.py instead tests the eight examples with the lower cutoff removed. These demonstrations, including the unequal-mass three-particle example, fail the strict challenge.

## Further tests

- algebra.py checks the moving-pair formulas by symbolic identities.
- small.py proves the exclusion through eight particles by rational box subdivision and checks the nine-particle example that passes the necessary test alone.
- controls.py tests malformed data, impossible orders, changed masses and insufficient minimum mass.
- direct.py independently computes all event times and velocities at 110 decimal digits using the trigonometric profile.
- search.py optionally repeats the symmetric search with NumPy and SciPy. Results in search.txt are exploratory and can vary with platform.
- audit.md, log.md and actions.jsonl give limitations, a short account and technical excerpts.

## Credit and reuse

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST) contributed equally as proposers, 50% each, including supervision and computing resources. OpenAI Codex (gpt-6.3-astra high) assisted with research, derivations, checks, programming, graphics and writing.

Original text, data and figures are licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Code is licensed under [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0).
