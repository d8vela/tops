from typing import List, Collection
import numpy as np
from scipy.linalg import eigh

from .model.axis import Axis
from .model.plane import Plane

def least_square_plane(points: List[np.ndarray]) -> Plane:
    a = least_square_axis(points)
    return Plane(a.centroid, a.axis_vector)

def chirality(a: np.ndarray, b: np.ndarray, c: np.ndarray, v: np.ndarray) -> str:
    ac = c - a
    normal = np.cross(ac, v)
    plane = Plane(a, normal)
    distance_to_plane = plane.distance(b)
    if distance_to_plane < 0.0:
        return 'L'
    else:
        return 'R'

def average_points(points: Collection[np.ndarray]) -> np.ndarray:
    return np.mean(np.array(list(points)), axis=0)

def least_square_axis(points: List[np.ndarray]) -> Axis:
    num_points = len(points)
    if num_points == 0:
        return Axis()
    if num_points < 2:
        return Axis(points[0], points[0])
    if num_points == 2:
        return Axis.from_start_and_end(points[0], points[1])

    point_matrix = np.array(points)
    centroid = np.mean(point_matrix, axis=0)

    centered_matrix = point_matrix - centroid

    # In PCA, the principal components are the eigenvectors of the covariance matrix.
    # The covariance matrix is A.T @ A / (n-1)
    # We can just use A.T @ A since we only need the eigenvectors.
    symmetric_matrix = centered_matrix.T @ centered_matrix

    # Use eigh for symmetric matrices. It's faster and more stable.
    # It also guarantees the eigenvalues are real and eigenvectors are orthogonal.
    eigenvalues, eigenvectors = eigh(symmetric_matrix)

    # The principal component is the eigenvector associated with the largest eigenvalue.
    principal_eigenvector = eigenvectors[:, -1]

    return Axis(centroid, principal_eigenvector)

def angle(a: np.ndarray, b: np.ndarray, c: np.ndarray) -> float:
    ab = a - b
    cb = c - b
    dot_product = np.dot(ab, cb)
    norm_product = np.linalg.norm(ab) * np.linalg.norm(cb)
    return np.rad2deg(np.arccos(dot_product / norm_product))

def scale_point(point: np.ndarray, axis: np.ndarray, centroid: np.ndarray) -> np.ndarray:
    """
    Projects a point onto a line defined by an axis and a centroid.
    Python equivalent of: centroid + (axis * (axis * (point - centroid)))
    """
    point_vector = point - centroid
    projection_length = np.dot(axis, point_vector)
    return centroid + (projection_length * axis)

def torsion(a: np.ndarray, b: np.ndarray, c: np.ndarray, d: np.ndarray) -> float:
    if a is None or b is None or c is None or d is None:
        return 0.0

    ab = b - a
    bc = c - b
    cd = d - c

    # Normals to the planes defined by (a,b,c) and (b,c,d)
    n1 = np.cross(ab, bc)
    n2 = np.cross(bc, cd)

    # The angle between the normals is the torsion angle
    angle_val = angle(n1, np.zeros(3), n2)

    # The sign of the torsion is determined by the dot product of one normal
    # with the vector defining the other plane.
    if np.dot(n1, cd) < 0:
        return -angle_val
    else:
        return angle_val
