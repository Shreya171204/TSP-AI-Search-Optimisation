# TSP AI Search and Optimisation

Comparison of Hill Climbing (HC), Tabu Search, Simulated Annealing and Genetic Algorithm (GA) for the closed Euclidean Travelling Salesman Problem (TSP). Each route visits every selected city once and returns to its starting city.

## Repository structure

- `notebooks/01_Hill_Climbing.ipynb` to `04_Genetic_Algorithm.ipynb`: preliminary algorithm implementations.
- `notebooks/05_Parameter_Tuning.ipynb`: HC and GA parameter tuning.
- `notebooks/06_Experimental_Comparison.ipynb`: final comparison and statistical analysis.
- `data/`: dataset instructions and local dataset location.
- `results/`: raw tuning and evaluation records, selected settings, summary statistics, best routes and hypothesis tests.
- `figures/`: five saved performance graphs.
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

GA achieves approximately 21.91% shorter mean distance on the 50-city instance. HC has lower mean distances at 10–30 cities. These empirical results do not prove global optimality. Runtime depends on hardware and random subsets contribute to distance variation.

## Verification and limitations

All 16 unit tests passed in the verification environment. All 200 tuning distances, 300 final trial distances and 10 best-route distances were independently recalculated from the supplied coordinates and agreed within floating-point precision. Raw CSVs are included alongside the summary tables and figures recovered from saved notebook outputs. Full fresh execution of all six notebooks after the dataset path changes remains to be verified. The tests cover route validation, preliminary GA crossover and mutation, and HC swap neighbours; they do not cover every operator in the final experiment.

## Responsible use

Use the authorised course dataset and respect its redistribution conditions. Do not publish third-party code or teaching materials without permission. Review source provenance and disclose AI assistance accurately under university policy. No redistribution licence is asserted for the course dataset.
