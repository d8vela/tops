from __future__ import annotations
import numpy as np

from .axis import Axis

class Plane:

    def __init__(self, point: np.ndarray, normal: np.ndarray):
        self.normal = normal / np.linalg.norm(normal)
        self.distance_from_zero = np.dot(self.normal, point)

    @classmethod
    def from_three_points(cls, a: np.ndarray, b: np.ndarray, c: np.ndarray) -> Plane:
        ab = b - a
        bc = c - b
        normal = np.cross(ab, bc)
        return cls(a, normal)

    @classmethod
    def from_axis(cls, axis: Axis) -> Plane:
        return cls(axis.centroid, axis.axis_vector)

    def distance(self, point: np.ndarray) -> float:
        return np.dot(self.normal, point) - self.distance_from_zero

    def project(self, point: np.ndarray) -> np.ndarray:
        distance = self.distance(point)
        return point - (distance * self.normal)

    def __str__(self):
        return f"{self.normal}, {self.distance_from_zero}"
