# UCS751 - Assignment 2

**Name:** Aakash Chandra  
**Roll no:** 102317242  
**Course:** UCS751 - Modeling and Simulation  

## What is in this repo

```
Assignment-2-Solution.pdf   full written solutions (5 questions)
code/                       one small Python script per question
```

## How to run the code

Only plain Python 3 is needed. No installs.

```
cd code
python q1_inventory.py
python q2_prng_tests.py
python q3_variates.py
python q4_automata.py
python q5_batch_av.py
```

The scripts re-check the hand calculations in the solution document.

## Questions and key results

| Q | Topic | Key result |
|---|-------|-----------|
| 1 | Inventory simulation (M = 12, N = 4) | Total demand 32, lost sales 6, total cost Rs 648 |
| 2 | Chi-square and runs up-and-down tests | chi-square = 1.6 (critical 7.815); Z0 = -1.668 (critical 1.96); neither rejects |
| 3 | Box-Muller, Poisson, Weibull, Erlang | Poisson (mean 1.5) gives N = 3; others in the document |
| 4 | Moore machine, Petri net properties, Nagel-Schreckenberg | Ticket machine design; one NaSch step on the 12-cell road |
| 5 | Batch means CI, antithetic variates, V and V | 95% CI = (2.847, 3.353) minutes; Var = (sigma^2/2)(1 + rho) |

## Assumptions

- Order quantity on each review day is M minus ending inventory.
- Normal scaling uses sigma = 8 (variance 64), so X = 50 + 8Z.
- Runs test uses mu = (2N-1)/3 and sigma^2 = (16N-29)/90.
