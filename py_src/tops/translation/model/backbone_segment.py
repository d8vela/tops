from __future__ import annotations
from abc import ABC, abstractmethod
from typing import List, Iterator
import numpy as np

from .residue import Residue
from .axis import Axis

class BackboneSegment(ABC):

    def __init__(self, first_residue: Residue = None):
        self.residues: List[Residue] = []
        if first_residue:
            self.residues.append(first_residue)
        self.axis: Axis = None
        self.orientation: str = "None"
        self.number: int = 0

    @abstractmethod
    def to_full_string(self) -> str:
        pass

    @abstractmethod
    def get_type_char(self) -> str:
        pass

    def __lt__(self, other: BackboneSegment) -> bool:
        if not self.residues or not other.residues:
            return False
        return self.first_residue() < other.first_residue()

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, BackboneSegment):
            return NotImplemented
        if not self.residues:
            return not other.residues
        if not other.residues:
            return False
        return self.first_residue() == other.first_residue()

    def __hash__(self) -> int:
        return hash(tuple(self.residues))

    def __iter__(self) -> Iterator[Residue]:
        return iter(self.residues)

    def __len__(self) -> int:
        return len(self.residues)

    def first_pdb(self) -> int:
        return self.first_residue().pdb_number if self.residues else -1

    def last_pdb(self) -> int:
        return self.last_residue().pdb_number if self.residues else -1

    def first_residue(self) -> Residue:
        return self.residues[0]

    def last_residue(self) -> Residue:
        return self.residues[-1]

    def get_residue_by_absolute_number(self, number: int) -> Residue:
        for r in self.residues:
            if r.absolute_number == number:
                return r
        return None

    def bonded_to(self, other_residue: Residue) -> bool:
        return any(r.bonded_to(other_residue) for r in self)

    def merge_with(self, other: BackboneSegment):
        self.residues.extend(other.residues)
        self.residues.sort()
        self.axis = None

    def get_c_alpha_coordinates(self) -> List[np.ndarray]:
        return [r.get_coordinates("CA") for r in self if r.get_coordinates("CA") is not None]

    def get_tops_symbol(self) -> str:
        char = self.get_type_char()
        return char.upper() if self.orientation == "UP" else char.lower()

    def expand_by(self, residue: Residue):
        self.residues.append(residue)
        self.residues.sort()

    def contains(self, residue: Residue) -> bool:
        return self.first_residue().absolute_number <= residue.absolute_number <= self.last_residue().absolute_number

    def get_axis(self) -> Axis:
        if self.axis is None:
            self.calculate_axis()
        return self.axis

    def calculate_axis(self):
        if len(self.residues) < 2:
            self.axis = Axis()
            return

        start = self.first_residue().get_center()
        end = self.last_residue().get_center()
        if start is not None and end is not None:
            self.axis = Axis.from_start_and_end(start, end)
        else:
            self.axis = Axis()

    def determine_orientation(self, axis: Axis):
        angle = self.get_axis().angle_with_axis(axis)
        self.orientation = "UP" if angle <= 90 else "DOWN"

    def get_relative_orientation(self, other: BackboneSegment) -> str:
        angle = self.get_axis().angle_with_axis(other.get_axis())
        return 'P' if angle <= 90 else 'A'
