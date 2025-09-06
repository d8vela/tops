from __future__ import annotations
from typing import Dict, List, Optional, Iterator
import numpy as np

from .. import geometer
from .hbond import HBond

class Residue:

    STANDARD_AMINO_ACIDS = {
        "ALA", "ARG", "ASP", "ASN", "CYS", "GLN", "GLU", "GLY", "HIS",
        "ILE", "LEU", "LYS", "MET", "PHE", "PRO", "SER", "THR", "TRP",
        "TYR", "VAL"
    }

    BASES = {"A", "C", "G", "T"}

    def __init__(self, absolute_number: int, pdb_number: int, type: str = "None"):
        self.atoms: Dict[str, np.ndarray] = {}
        self.hbonds: List[HBond] = []
        self.phi: float = 0.0
        self.psi: float = 0.0
        self.environment: str = "None"

        self.absolute_number = absolute_number
        self.pdb_number = pdb_number
        self.type = type.strip()

        if self.is_base():
            self.polymer_type = "DNA"
        else:
            self.polymer_type = "Protein"

    def is_pro(self) -> bool:
        return self.type == "PRO"

    def is_base(self) -> bool:
        return self.type in Residue.BASES

    def is_standard_amino_acid(self) -> bool:
        return self.type in Residue.STANDARD_AMINO_ACIDS

    def is_dna(self) -> bool:
        return self.polymer_type == "DNA"

    def add_hbond(self, hbond: HBond):
        self.hbonds.append(hbond)

    def get_hbond_iterator(self) -> Iterator[HBond]:
        return iter(self.hbonds)

    def get_n_terminal_hbonds(self) -> List[HBond]:
        return [h for h in self.hbonds if h.residue_is_donor(self)]

    def get_c_terminal_hbonds(self) -> List[HBond]:
        return [h for h in self.hbonds if h.residue_is_acceptor(self)]

    def get_hbond_partners(self) -> List[int]:
        return [h.get_partner(self).absolute_number for h in self.hbonds]

    def bonded_to(self, other: Residue) -> bool:
        return any(h.contains(other) for h in self.hbonds)

    def set_atom(self, atom_type: str, coordinates: np.ndarray):
        self.atoms[atom_type] = coordinates

    def set_atom_from_string(self, atom_type: str, xyz: str):
        coords = self.parse_xyz(xyz)
        if coords is not None:
            self.set_atom(atom_type, coords)

    def parse_xyz(self, xyz: str) -> Optional[np.ndarray]:
        try:
            return np.fromstring(xyz, sep=' ', count=3)
        except (ValueError, IndexError):
            # Handle cases with malformed coordinate strings
            return None

    def get_center(self) -> Optional[np.ndarray]:
        if "CA" in self.atoms:
            return self.atoms["CA"]
        elif self.atoms:
            return self.calculate_center_of_mass()
        else:
            return None

    def calculate_center_of_mass(self) -> np.ndarray:
        return geometer.average_points(self.atoms.values())

    def get_coordinates(self, atom_type: str) -> Optional[np.ndarray]:
        return self.atoms.get(atom_type)

    def __lt__(self, other: Residue):
        return self.absolute_number < other.absolute_number

    def __str__(self):
        return f"{self.type} {self.pdb_number}"
