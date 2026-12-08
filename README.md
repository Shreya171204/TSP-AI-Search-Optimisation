# Travelling Salesman Problem (TSP)

AI for Search and Optimisation (UFCEL1-15-M) – UWE Bristol

## About the project

The aim is to find a short route that visits every city once and returns to the starting city. The dataset contains 50 cities with X and Y coordinates. I used Euclidean distance to calculate the total route length.

## Implementation steps

1. Load the city data using pandas.
2. Represent a route as a list of city indices.
3. Calculate the total distance, including the return to the first city.
4. Implement Hill Climbing, Tabu Search and Simulated Annealing.
5. Compare the three algorithms in Stage 1 and select Hill Climbing for Stage 2.
6. Implement the Genetic Algorithm using parent selection, ordered crossover and swap mutation.
7. Compare Hill Climbing and Genetic Algorithm in Stage 2.
8. Record the results and organise the graphs by algorithm and city size.

## Notebooks

| Notebook | Purpose |
|---|---|
| `01_Hill_Climbing.ipynb` | Improve a route by accepting shorter neighbouring routes. |
| `02_Tabu_Search.ipynb` | Use a tabu list to restrict recently used moves. |
| `03_Simulated_Annealing.ipynb` | Allow some worse moves to escape local optima. |
| `04_Genetic_Algorithm.ipynb` | Improve a population of routes over generations. |
| `05_Stage_1_Comparison.ipynb` | Compare the three single-solution algorithms. |
| `06_Stage_2_Comparison.ipynb` | Compare Hill Climbing and Genetic Algorithm. |

## How to run

Clone the repository and install the required libraries:

```bash
git clone https://github.com/Shreya171204/TSP-AI-Search-Optimisation.git
cd TSP-AI-Search-Optimisation
python -m pip install -r requirements.txt
jupyter lab
```

Open the `notebooks` folder and run the cells in order. Keep `data/cities.csv` in its original location. Run notebooks 01–04 for individual results, followed by 05 and 06 for the comparisons.

## Results

The algorithms are tested with 10, 20, 30, 40 and 50 cities. The comparisons use best distance, average distance, execution time and standard deviation. Random seeds are used to make the experiments reproducible.

Hill Climbing was selected for Stage 2 based on the preliminary Stage 1 results for the full 50-city dataset. The Genetic Algorithm is compared against it to investigate the trade-off between route quality and running time.

The current Stage 2 comparison graphs are based on three runs per city size. They are preliminary results, not the full 30-run experiment required by the assessment. The current comparison notebooks also use different stopping conditions. Earlier tuning and experimental work is retained in `archive/`.

## Project folders

- `data/` – city dataset.
- `notebooks/` – algorithm and comparison notebooks.
- `figures/` – output graphs grouped by algorithm and comparison stage.
- `results/` – saved experimental results.
- `src/` – supporting Python functions.
- `tests/` – unit tests.
- `archive/` – earlier tuning and comparison notebooks.

## Testing

```bash
python -m pytest tests -v
python verify_notebooks.py
```

The numerical verification script relates to the earlier experimental results; it does not establish that the latest comparison meets the full experimental protocol.

## References and assistance

- UWE Bristol (2026), AI for Search and Optimisation assessment brief and module learning materials.
- Reference repository: [Travel Salesman Project](https://github.com/ramy-glitch/Travel_salesman_project).
- ChatGPT was used to support code development, debugging, readability and documentation.
