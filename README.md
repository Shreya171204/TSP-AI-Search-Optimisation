# TSP AI Search and Optimisation

Comparison of Hill Climbing (HC), Tabu Search, Simulated Annealing and Genetic Algorithm (GA) for closed Euclidean TSP tours. Notebooks 01-04 are preliminary implementations; 05 tunes HC and GA; 06 evaluates tuned variants.

## Setup
Install dependencies with `python -m pip install -r requirements.txt`. Place the authorised course CSV (City, X, Y) at `data/cities.csv`. Open Jupyter and run notebooks in order, particularly 05 before 06. Run `python -m pytest` from the repository root.

## Evaluation
Tuning uses 10 seeds (10-19) on 30 and 50 cities. Final evaluation uses 30 seeds (100-129) per size and algorithm, 10/20/30/40/50 cities, up to 20,000 evaluations per run. Each paired trial shares its sampled cities. At 50 cities only the ordering changes. Wilcoxon signed-rank tests use Holm correction. Selected HC uses 2-opt and restarts; GA uses population 100, mutation 0.2 and tournament 3.

## Results and limitations
Saved notebook outputs show HC has lower mean distance at 10-30 cities and GA at 40-50. At 50 cities mean distances are 938.71 (HC) and 733.05 (GA). These are empirical results, not proof of optimality. Random subsets contribute to distance variation. Summary CSVs and figures are recovered from saved notebook outputs; displayed precision may be rounded. Raw trial CSVs and best routes must be copied from the original Jupyter results folder. Dataset paths were adjusted for this layout after execution; full notebooks have not been rerun here.

## Responsible use
Do not redistribute course data or third-party code without permission. Review source provenance and disclose AI assistance accurately according to university policy before publication.
