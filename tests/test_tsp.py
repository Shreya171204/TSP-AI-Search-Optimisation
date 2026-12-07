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
