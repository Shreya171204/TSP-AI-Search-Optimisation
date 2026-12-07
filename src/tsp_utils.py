"""Shared route validation and distance helpers."""
import math


def route_distance(route, coordinates):
    """Return the length of a closed permutation route."""
    if sorted(route) != list(range(len(coordinates))):
        raise ValueError("Route must visit each city exactly once")
    return sum(math.dist(coordinates[a], coordinates[b])
               for a, b in zip(route, route[1:] + route[:1]))
