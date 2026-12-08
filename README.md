- notebooks/05_Stage_1_Comparison.ipynb: Comparison of Hill Climbing, Tabu Search and Simulated Annealing.
- notebooks/06_Stage_2_Comparison.ipynb: Comparison of Hill Climbing and Genetic Algorithm.
- archive/: Previous parameter tuning and experimental comparison.# TSP AI Search and Optimisation

Comparison of Hill Climbing (HC), Tabu Search, Simulated Annealing and Genetic Algorithm (GA) for the closed Euclidean Travelling Salesman Problem (TSP). Each route visits every selected city once and returns to its starting city.

## Repository structure

- `notebooks/01_Hill_Climbing.ipynb` to `04_Genetic_Algorithm.ipynb`: preliminary algorithm implementations.
- notebooks/05_Stage_1_Comparison.ipynb: Comparison of Hill Climbing, Tabu Search and Simulated Annealing.
- notebooks/06_Stage_2_Comparison.ipynb: Comparison of Hill Climbing and Genetic Algorithm.
- archive/: Previous parameter tuning and experimental comparison.
- `data/`: dataset instructions and local dataset location.
- `results/`: raw tuning and evaluation records, selected settings, summary statistics, best routes and hypothesis tests.
- `figures/`: saved performance graphs.
- `src/` and `tests/`: supporting utilities and unit tests.

## Setup and execution

From the repository root, install dependencies and launch Jupyter:

```bash
python -m pip install -r requirements.txt
python -m jupyter lab
```

The supplied dataset is located at `data/cities.csv` with columns `City`, `X`, `Y`. Run notebooks 01–04 for the preliminary comparison, then 05 before 06. Use Restart Kernel and Run All Cells. Running the experiments may overwrite saved results; retain a copy if needed.

Run the unit tests from the repository root:

```bash
python -m pytest tests -v
```

To execute all six notebooks in a temporary copy without overwriting saved results:

```bash
python verify_notebooks.py
```

## Experimental methodology

Tuning uses seeds 10–19 on 30 and 50 cities (200 records). Final evaluation uses seeds 100–129 for each of five city sizes (10, 20, 30, 40 and 50), with 30 runs per algorithm per size (300 records). Paired trials share the same sampled cities. At 50 cities the full dataset is used. The evaluation budget is 20,000 route evaluations. Selected HC uses 2-opt and random restarts; GA uses population 100, mutation probability 0.2 and tournament size 3. Paired Wilcoxon signed-rank tests use Holm correction.

## Results

| Cities | HC mean distance | GA mean distance |
|---:|---:|---:|
| 10 | 294.92 | 295.93 |
| 20 | 386.18 | 391.66 |
| 30 | 461.25 | 493.26 |
| 40 | 617.70 | 603.28 |
| 50 | 938.71 | 733.05 |

GA achieves approximately 21.91% shorter mean distance on the 50-city instance. HC has lower mean distances at 10–30 cities. These empirical results do not prove global optimality. Runtime depends on hardware; the timer excludes distance-matrix construction. Random subsets contribute to distance variation. The Holm-adjusted paired tests indicate differences favouring HC at 20 and 30 cities and GA at 50 cities, but do not establish significant differences at 10 or 40 cities.

## Verification and limitations

The original archive includes a recorded numerical reproducibility pass for seven CSV files, excluding runtime. The tests cover route validation, preliminary GA crossover and mutation, and HC swap neighbours; they do not cover every operator in the final experiment. See the review verification record accompanying this revision for the checks actually executed. The original saved results are retained unless explicitly regenerated.

The HC tuning grid does not include 2-opt without restarts, so the effects of both changes cannot be fully separated. The GA grid varies population size, mutation probability and tournament size, but not the types of crossover or mutation. These results are not evidence of universal superiority or certified optimality.

## Code provenance and AI assistance

The original author/source of the preliminary implementations has not been established during this review. The student must confirm whether authorised module worksheets or other permitted sources were used and cite those sources accurately. In particular, the Tabu Search and Simulated Annealing implementations require provenance review. If any implementation contains unauthorised copied code, it must not be submitted. No changes in this revision are intended to disguise source similarity.

ChatGPT assisted this revision with documentation review, input validation and experimental reporting. The student's full disclosure must also describe any earlier AI assistance accurately, in accordance with the assessment brief. The student must understand and be able to explain the code.

## Academic references

The original report cites Johnson, D. S. and McGeoch, L. A. (1997), *The traveling salesman problem: A case study in local optimization*, in *Local Search in Combinatorial Optimization*, pp. 215–310. This is a background reference, not a verified source attribution for the repository code. Add the actual sources consulted for the algorithms, operators and statistical methods before submission.

## Software and dataset licensing

Dependencies are listed in `requirements.txt`; consult each project's licence for the installed version. The course dataset is present in the original archive. Redistribution permission has not been verified; do not publish it without permission. The assessment requires individual work and restricts copying code from online sources. Confirm the repository's visibility and any redistribution conditions with the module tutor.
