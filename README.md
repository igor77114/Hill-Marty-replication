# Replication and sensitivity analysis of Hill & Marty (2008) multicore speedup models

Author: Mutagoma Igor (student ID 77114)
Student Research Challenge, Architecture of Computers (CII3SE003CI), Vistula University, winter 2026/27.

This repository is the reproducibility package for the research paper
*Replicating Hill and Marty's Multicore Speedup Models: A Sensitivity Analysis*.
The study is analytic: it uses no empirical data and no human participants. All inputs are model parameters.

## What the study does
- Reproduces six quantitative statements from Hill & Marty (2008), *Computer*, 41(7), 33-38, https://doi.org/10.1109/MC.2008.209
- Varies the core-performance exponent alpha in perf(r) = r^alpha and the share of the chip budget lost to non-core resources.
- Tests whether the ordering dynamic >= asymmetric >= symmetric holds (numerically and algebraically).

Model (f = parallel fraction, n = chip budget in base-core equivalents, r = big-core size):

    S_sym  = 1 / ( (1-f)/perf(r) + f*r / (perf(r)*n) )
    S_asym = 1 / ( (1-f)/perf(r) + f / (perf(r) + n - r) )
    S_dyn  = 1 / ( (1-f)/perf(r) + f / n )

## Files
| File | Purpose |
|---|---|
| `hill_marty_model.xlsx` | Spreadsheet with live formulas. Sheets: Explorer (change f, n, alpha), Sweep (96 scenarios), Replication (published vs computed), Summary (tables used in the paper). |
| `model.py` | Independent Python implementation of the three models. |
| `analysis.py` | Sensitivity sweeps and the ranking test; writes `results.json`. |
| `verify.py` | Compares all 96 spreadsheet scenarios with the Python results. |
| `figs.py` | Draws the three figures (`fig1_speedup_vs_r.png`, `fig2_vs_f.png`, `fig3_alpha.png`). |
| `scen.json` | Scenario list used by `verify.py`. |

## How to reproduce
1. Open `hill_marty_model.xlsx` and read the Replication and Summary sheets (no code needed).
2. Or, with Python 3: `pip install -r requirements.txt`, then run `python3 analysis.py`, `python3 verify.py` and `python3 figs.py` in this folder.
   `verify.py` should report `scenarios checked: 96 mismatches: 0`.

## Main findings
- Four of five published speedup values are reproduced within rounding precision; one published value (165) differs by 0.75 from the computed 165.7. The published best design for n = 1,024 (a 345-BCE core) is confirmed.
- The ordering dynamic >= asymmetric >= symmetric holds in all 16,128 tested configurations and follows algebraically from perf(r) <= r.
- Absolute speedups and best core sizes depend strongly on alpha (for n = 256, f = 0.975: best symmetric speedup 38.2 at alpha = 0.3 versus 81.1 at alpha = 0.7).

## Limitations
Analytic model only: no hardware measurements, no power or synchronization terms, and alpha and the non-core share are exploration assumptions, not measured values.

## Declaration of generative AI use
I used Claude (Anthropic) to plan the study, build the spreadsheet and Python scripts, run the calculations, draw the figures and draft the text. I read Hill and Marty (2008), skimmed their 2017 retrospective, and wrote the research question and hypotheses in my own words before the analysis. Results and reference details were cross-checked against an independent Python implementation and publisher or author pages. I take full responsibility for the content.
