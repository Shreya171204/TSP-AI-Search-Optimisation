# Travelling Salesman Problem (TSP)

AI for Search and Optimisation (UFCEL1-15-M) – UWE Bristol

## About the project
Aim of this project to solve Travelling Salesman Project(TSP) using different search and optimisation algorithms to find the shortest possible route that visit every cities and returns to the start city. So,In this project compares Hill Climbing, Tabu Search, Simulated Annealing and Genetic Algorithm based on the route distances, time and consistency across different city sizes.

## Implementation steps
1. Import Libraries : Python libraries Such as Pandas, numpy, Random, Math, Time, itertools and Matplotlib
2. Load Dataset : Loaded the 'cities 2.csv' file with their X and Y coordinates.
3. Calculate Distance : calculate the total route distance by using Euclidean distance with return                           to the start city
4. Generate Initial Solution : Created a random route that visits each cities exactly once.
5. Stage 1 : Implement Search Algorithms
      ~ Hill Climbing
      ~ Tabu Search
      ~ Simulated Annealing
6. Testing : Tested different city sizes in each algorithm with 10,20,30,40 and 50 cities.
7. Comparison : Compared the algorithm based on the distance, execution time and consistency. Selected Hill Climbing as it has notice having shortest distances among rest of two.
8. Stage 2 : Implement Genetic Algorithm
            It has been done by using Population generation, fitness evalution, parent selection, crossover and mutation. Tested algorithm individually for different city sizes and recorded the best route, initial distance, best distances and execution time.
9. Comparison : Compared Genetic Algorithm and Hill climbing to evaluate their performance.
10. Result : Created a visualise results to compare the distances, execution time and standard                     deviation,and stored the result in csv files and graphs in separate folders.
   

# Project Folders

```text
TSP-AI-Search-Optimisation/
│
├── data/
│   └── cities.csv
│
├── notebooks/
│   ├── 01_Hill_Climbing.ipynb
│   ├── 02_Tabu_Search.ipynb
│   ├── 03_Simulated_Annealing.ipynb
│   ├── 04_Genetic_Algorithm.ipynb
│   ├── 05_Stage_1_Comparison.ipynb
│   └── 06_Stage_2_Comparison.ipynb
│
├── figures/                 # graphically representation
│
├── results/
│   ├── Stage_1/
│   │   ├── stage1_runs.csv
│   │   └── stage1_summary.csv
│   │
│   ├── Stage_2/
│   │   ├── stage2_runs.csv
│   │   ├── stage2_summary.csv
│   │   └── stage2_best_routes.csv
│   │
│   └── README.md
│
├── src/                     # Supporting Python functions
├── tests/                   # Unit tests
│
├── .gitignore
├── requirements.txt
├── verify_notebooks.py
└── README.md
```
# How to run

Clone the repository and install the required libraries:

```bash
git clone https://github.com/Shreya171204/TSP-AI-Search-Optimisation.git
cd TSP-AI-Search-Optimisation
python -m pip install -r requirements.txt
jupyter lab
```
keep `data/cities.csv` in its orignial file and run individual algorithms and then compare file is seperate.

# Testing

```bash
python -m pytest tests -v
python verify_notebooks.py
```
Unit tests were used to check the correctness of the supporting functions, and notebook verification was used to check whether the notebooks run successfully.

# Comparison

All four algorithms were tested with 10, 20, 30, 40 and 50 cities. The comparison was based on best distance, average distance, execution time, Initial distance and standard deviation.

### Stage 1 – Search Algorithm Comparison

| Criteria | Hill Climbing | Tabu Search | Simulated Annealing |
|---|---|---|---|
| Search method | Local search | Memory-based search | Probability-based search |
| Approach | Accepts better routes | Uses a tabu list | Accepts some worse routes |
| Advantage | Simple and easy to implement | Avoids repeating recent moves | Can escape local optima |
| Disadvantage | Can get stuck in a local optimum | Requires additional computation | Depends on temperature and cooling rate |
| Stopping condition | No further improvement | Non-improving iteration limit | Fixed iteration limit |
| Selected for Stage 2 | Yes | No | No |

**Why Hill Climbing?**

Hill Climbing was selected because it produced the shortest route for 50 cities in the preliminary comparison. It is also simple to implement and provides a suitable baseline for comparison with the Genetic Algorithm.

View Stage 1 Results : (results/Stage_1/)

View Stage 1 Graphs : (figures/05_Stage_1_Comparison/)

### Stage 2 – Hill Climbing vs Genetic Algorithm

| Criteria | Hill Climbing | Genetic Algorithm |
|---|---|---|
| Search method | Single-solution search | Population-based search |
| Initial solution | One random route | Population of 100 routes |
| Improvement method | Swapping cities | Selection, crossover and mutation |
| Search space exploration | Limited | Wider exploration |
| Local optimum | Can get stuck | Can explore alternative solutions |
| Average distance | Higher | Lower |
| Computational cost | Generally lower | Generally higher |
| Stopping condition | No further improvement | 1,000 generations |

The Genetic Algorithm produced a lower average distance than Hill Climbing across all five tested city sizes. It explores multiple routes using selection, crossover and mutation, which helps it find better solutions.

View Stage 2 Results : (results/Stage_2/)

View Stage 2 Graphs : (figures/06_Stage_2_Comparison/)

Hill Climbing stops when no further improvement is found, while the Genetic Algorithm runs for 1,000 generations. Therefore, both algorithms may perform different amounts of computational work.

The Stage 2 comparison is based on three runs for each city size instead of 30.

# Conclusion

This project compared four search and optimisation algorithms for solving the Travelling Salesman Problem.
Hill Climbing was selected from Stage 1 and compared with the Genetic Algorithm in Stage 2. The Genetic Algorithm achieved better average route distances across all tested city sizes, although it requires more computational work.
Based on the result, the Genetic Algorithm was the preferred method for finding shorter routes, while Hill Climbing remains a useful option when simplicity and computational efficiency are important. Neither algorithm guarantees the shortest possible route.

# References and assistance

- UWE Bristol (2026), AI for Search and Optimisation assessment brief and module learning materials.
- ChatGPT was used to support code development, debugging, readability and documentation.
