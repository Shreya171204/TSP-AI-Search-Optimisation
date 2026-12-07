"""Basic objective-function tests."""
import pytest
from src.tsp_utils import route_distance


def test_square():
    """A unit square has perimeter four."""
    assert route_distance([0, 1, 2, 3], [(0, 0), (1, 0), (1, 1), (0, 1)]) == 4


def test_duplicate():
    """Reject a repeated city."""
    with pytest.raises(ValueError):
        route_distance([0, 0], [(0, 0), (1, 0)])


def notebook_functions(prefix):
    """Load actual notebook function definitions without running experiments."""
    import ast
    import itertools
    import json
    import math
    import random
    from pathlib import Path

    path = next((Path(__file__).resolve().parents[1] / 'notebooks').glob(
        prefix + '*.ipynb'))
    namespace = dict(random=random, math=math, itertools=itertools)
    for cell in json.loads(path.read_text(encoding='utf-8'))['cells']:
        if cell['cell_type'] == 'code':
            tree = ast.parse(''.join(cell['source']))
            tree.body = [node for node in tree.body
                         if isinstance(node, ast.FunctionDef)]
            exec(compile(tree, str(path), 'exec'), namespace)
    return namespace


@pytest.mark.parametrize('seed', range(10))
def test_crossover_and_mutation(seed):
    """Ordered crossover and swap mutation preserve city permutations."""
    import random

    functions = notebook_functions('04_')
    random.seed(seed)
    first = list(range(10))
    second = first[::-1]
    child = functions['crossover'](first, second)
    assert sorted(child) == first
    assert first == list(range(10))
    before = child.copy()
    mutated = functions['mutation'](child)
    assert sorted(mutated) == first
    assert sum(a != b for a, b in zip(before, mutated)) == 2


def test_hill_neighbours():
    """All six square swap neighbours are distinct valid permutations."""
    route = list(range(4))
    neighbours = list(notebook_functions('01_')['neighbours'](route))
    assert len({tuple(item) for item in neighbours}) == 6
    assert all(sorted(item) == route for item in neighbours)
    assert route == list(range(4))


@pytest.mark.parametrize('route', [[0, 1], [0, 1, 2, 3, 4], [0, 1, 2, 9]])
def test_invalid_route(route):
    """Reject missing, extra and out-of-range city indices."""
    with pytest.raises(ValueError):
        route_distance(route, [(0, 0), (1, 0), (1, 1), (0, 1)])
