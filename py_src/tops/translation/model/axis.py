from __future__ import annotations
import numpy as np

from .. import geometer

class Axis:

    ANGLE_DELTA = 5.0

    def __init__(self, centroid: np.ndarray = None, axis_vector: np.ndarray = None):
        if centroid is None:
            self.centroid = np.zeros(3)
        else:
            self.centroid = centroid

        if axis_vector is None:
            self.axis_vector = np.zeros(3)
        else:
            self.axis_vector = axis_vector

        self.start = self.centroid
        self.end = self.centroid

    @classmethod
    def from_start_and_end(cls, start: np.ndarray, end: np.ndarray) -> Axis:
        centroid = (start + end) / 2
        axis_vector = end - start
        axis_vector /= np.linalg.norm(axis_vector)
        instance = cls(centroid, axis_vector)
        instance.start = start
        instance.end = end
        return instance

    def set_start(self, start: np.ndarray):
        self.start = geometer.scale_point(start, self.axis_vector, self.centroid)

    def set_end(self, end: np.ndarray):
        self.end = geometer.scale_point(end, self.axis_vector, self.centroid)

    def angle(self, other_vector: np.ndarray) -> float:
        dot_product = np.dot(self.axis_vector, other_vector)
        norm_product = np.linalg.norm(self.axis_vector) * np.linalg.norm(other_vector)
        return np.rad2deg(np.arccos(dot_product / norm_product))

    def angle_with_axis(self, other: Axis) -> float:
        return self.angle(other.axis_vector)

    def is_approximately_linear_to(self, other: Axis) -> bool:
        return (self.angle_with_axis(other) - Axis.ANGLE_DELTA) < 0

    def __str__(self):
        return (
            f"[{self.start}, {self.end}], "
            f"[{self.centroid}, {self.axis_vector}]"
        )
