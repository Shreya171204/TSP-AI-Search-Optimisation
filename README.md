# Travelling Salesman Problem (TSP)

AI for Search and Optimisation (UFCEL1-15-M) – UWE Bristol

## About the project
Aim of this project to solve Travelling Salesman Project(TSP) using different search and optimisation algorithms to find the shortest possible route that visit every cities and returns to the start city.So,In this poject compares Hill Climbing, Tabu Search, Simulated Annealing and Genetic Algorithm based on the route distances,time and consistency across different city sizes.

## Implementation steps
1. Import Libraries : Python libraries Such as Pandas,numpy,Random,Math,Time,itertools and Matplotlib
2. Load Dataset : Loaded the 'cities 2.csv' file with their X and Y coordinates.
3. Calculate Distance : calculate the total route distance by using Euclidean distance with return                           to the start city
4. Generate Initial Solution : Created a random route that visits each cities exactlu once.
5. Stage 1 : Implement Search Algorithms
      ~ Hill Climbing
      ~ Tabu Search
      ~ Simulated Annealing
6. Testing : Tested different city sizes in each algorithm with 10,20,30,40 and 50 cities.
7. Comparison : Compared the algorithm based on the distance,execution time and consistency. Selected Hill Climbing as it has notice having shortest distances among rest of two.
8. Stage 2 : Implement Genetic Algorithm
            It has been done by using Population generation,fitness evalution,parent                             selection,crossover and mutation.Tested algorithm individually for different city sizes              and recorded the best route,initial distance,best distances and execution time.
9. Comparison : Compared Genetic Algorithm and Hill climbing to evaluate their performance.
10. Result : Created a visualise results to compare the distances,execution time and standard                     deviation,and stored the result in csv files and graphs in separate folders.
   

## Notebooks

| Notebook | Purpose |
|---|---|
| `01_Hill_Climbing.ipynb` | Improve a route by accepting shorter neighbouring routes. |
| `02_Tabu_Search.ipynb` | Memory-based local search |
| `03_Simulated_Annealing.ipynb` | Temperature-based search |
| `04_Genetic_Algorithm.ipynb` | Improve a population of routes over generations. |
| `05_Stage_1_Comparison.ipynb` | Compare the three single-solution algorithms. |
| `06_Stage_2_Comparison.ipynb` | Compare Hill Climbing and Genetic Algorithm. |


## Project folders
```text
TSP-AI-Search-Optimisation/
│
├── data/           # City coordinates
├── notebooks/      # Algorithm implementations and comparisons
├── figures/        # Experimental graphs
├── results/        # Recorded results
├── src/            # Supporting Python functions
├── tests/          # Unit tests
├── archive/        # Earlier experimental work
│
├── requirements.txt
├── verify_notebooks.py
├── verify_numerical_results.py
└── README.md
```
## How to run

Clone the repository and install the required libraries:

```bash
git clone https://github.com/Shreya171204/TSP-AI-Search-Optimisation.git
cd TSP-AI-Search-Optimisation
python -m pip install -r requirements.txt
jupyter lab
```
keep `data/cities.csv` in its orignial file and run individual algorithms and then compare file is seperate.

## Testing

```bash
python -m pytest tests -v
python verify_notebooks.py
```
Unit tests were used to check the correctness of the supporting functions, and notebook verification was used to check whether the notebooks run successfully.

## Results

All four algorithms were tested with 10, 20, 30, 40 and 50 cities. The results were compared based on best distance, average distance, execution time and standard deviation.

In Stage 1, Hill Climbing was selected because it produced the shortest route for 50 cities in the p comparison. In Stage 2, Hill Climbing was compared with the Genetic Algorithm to evaluate route quality,best distances and execution time.

Hill Climbing stops when no further improvement is found, while the Genetic Algorithm runs for 1,000 generations. Therefore, both algorithms may perform different amounts of computational work.

The current Stage 2 results are based on three runs for each city size instead of 30. Earlier experiments and parameter tuning are available in`archive/`.

## References and assistance

- UWE Bristol (2026), AI for Search and Optimisation assessment brief and module learning materials.
- ChatGPT was used to support code development, debugging, readability and documentation.
