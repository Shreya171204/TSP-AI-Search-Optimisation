"""Shared route validation and distance helpers."""

import math
from numbers import Integral


def route_distance(route, coordinates):
    """Return the length of a closed route containing every city once."""
    route = list(route)
    n = len(coordinates)
    if not all(isinstance(city, Integral) and not isinstance(city, bool)
               for city in route):
        raise ValueError("City indices must be integers")
    if n == 0 or sorted(route) != list(range(n)):
        raise ValueError("Route must visit each city exactly once")
    return sum(
        math.dist(coordinates[a], coordinates[b])
        for a, b in zip(route, route[1:] + route[:1])
    )
