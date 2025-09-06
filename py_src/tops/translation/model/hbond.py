from __future__ import annotations
from typing import Optional, TYPE_CHECKING

if TYPE_CHECKING:
    from .residue import Residue

class HBond:

    def __init__(
        self,
        donor: Residue,
        acceptor: Residue,
        distance: Optional[float] = None,
        nho_angle: Optional[float] = None,
        hoc_angle: Optional[float] = None,
        energy: Optional[float] = None,
    ):
        self.donor = donor
        self.acceptor = acceptor
        self.distance = distance
        self.nho_angle = nho_angle
        self.hoc_angle = hoc_angle
        self.energy = energy

    def get_partner(self, residue: Residue) -> Residue:
        return self.acceptor if residue == self.donor else self.donor

    def contains(self, residue: Residue) -> bool:
        return self.donor == residue or self.acceptor == residue

    @property
    def residue_separation(self) -> int:
        return abs(self.donor.absolute_number - self.acceptor.absolute_number)

    def has_helix_residue_separation(self) -> bool:
        return self.residue_separation == 4

    def has_sheet_residue_separation(self) -> bool:
        return self.residue_separation > 4

    def residue_is_acceptor(self, residue: Residue) -> bool:
        return self.acceptor == residue

    def residue_is_donor(self, residue: Residue) -> bool:
        return self.donor == residue

    def __str__(self):
        return (
            f"{self.donor} - {self.acceptor} "
            f"({self.distance}, {self.nho_angle}, {self.hoc_angle}) [{self.energy}]"
        )

    def __lt__(self, other: "HBond"):
        if self.donor.absolute_number == other.donor.absolute_number:
            return self.acceptor.absolute_number < other.acceptor.absolute_number
        return self.donor.absolute_number < other.donor.absolute_number
