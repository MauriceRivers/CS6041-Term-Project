# CS 6041 — Track B: Measuring Regular-Expression Performance

**Student:** Maurice Rivers  
**Course:** CS 6041 — Theory of Computation  
**Track:** B — Measure Something

## Research question

How does input length affect the matching time of simple and ambiguous regular-expression patterns in Python's `re` engine? The study measures performance rather than claiming a direct DFA-versus-NFA benchmark.

## Background

DFAs and NFAs recognize regular languages. A DFA can process a string with one transition per character; a backtracking regular-expression implementation may revisit alternatives. All tested patterns use regular-language operators. Python's `re` engine is the tested implementation; findings should not be generalized to all regex engines.

## Contents

- `regex_experiment.py` — compiles four patterns, times `fullmatch` with `perf_counter_ns`, and writes CSV measurements.
- `plot_results.py` — regenerates four SVG graphs from `results/timings.csv`.
- `test_regex_experiment.py` — checks match behavior, selected language equivalences, timing function, and CSV consistency.
- `results/timings.csv` — archived final-report measurements, **24 configurations / 168 timed calls**.
- `results/november_timings.csv` — earlier measurements retained for provenance.
- `results/environment.txt` — Python and platform recorded for the archived final run.
- `results/*.svg` — figures generated from the final CSV.

## Running the project

Requires Python 3.9+; uses only its standard library.

```bash
python -m unittest -v
python regex_experiment.py
python plot_results.py
```

Run `python3` instead of `python` if necessary. Open SVG plots in any browser and the CSV in a spreadsheet. **Back up `results/timings.csv` before rerunning**: the script overwrites the archived file with new measurements from your machine.

## Experiment

All strings have `n` copies of `a` plus one suffix character; input length is `n+1`. Each compiled pattern is timed using seven consecutive `fullmatch` calls, recording the median elapsed nanoseconds. Pattern compilation and input construction are outside the timed region.

| Case | Pattern | Suffix | n values | Expected match |
| --- | --- | --- | --- | --- |
| Simple success | `a+b` | `b` | 10, 100, 1000, 5000, 10000 | Yes |
| Simple failure | `a+b` | `c` | 10, 100, 1000, 5000, 10000 | No |
| Nested quantifier | `(a+)+$` | `!` | 4,6,8,10,12,14,16,18 | No |
| Ambiguous alternation | `(a|aa)+$` | `!` | 4,8,12,16,20,24 | No |

Inputs for the potentially expensive cases are intentionally short to keep the test safe.

## Observations from the archived run

The largest simple successful match (n=10,000) took **0.002894 ms**; the failed simple case at n=10,000 took **0.008282 ms**. The nested-quantifier case increased from **0.000641 ms** (n=4) to **8.152619 ms** (n=18). Ambiguous alternation reached **6.260079 ms** at n=24. This is consistent with costly backtracking on rejected inputs. Small elapsed times are noisy; the experiment does not measure internal engine state transitions or prove an asymptotic bound.

## Limits and reproducibility

Only one engine, controlled synthetic inputs, and one hosted Linux environment were tested. CPU scheduling, runtime version, timer overhead, and pattern optimizations affect exact results. The archived final run used **Python 3.13.5, Linux x86-64**. No raw per-trial timings, confidence intervals, randomized test order, or comparison against another engine were collected. The four automated tests verify the data and program behavior, **not** the exact performance values.

## Sources

1. Michael Sipser, *Introduction to the Theory of Computation*, 3rd ed., 2013.
2. Hopcroft, Motwani, and Ullman, *Introduction to Automata Theory, Languages, and Computation*, 3rd ed., 2006.
3. Ken Thompson, “Regular Expression Search Algorithm,” *Communications of the ACM* 11(6), 1968, 419–422. https://doi.org/10.1145/363347.363387
4. Python Software Foundation, [re — Regular expression operations](https://docs.python.org/3/library/re.html).

## Academic transparency

The original project materials, code development, experiments, analysis, and drafting involved AI assistance. Review your course syllabus and describe that assistance as required. The archived measurements were obtained in a hosted execution environment, not on the student's personal computer.
