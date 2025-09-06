from abc import abstractmethod
from .backbone_segment import BackboneSegment
from .residue import Residue

class RepetitiveStructure(BackboneSegment):

    def __init__(self, residue: Residue = None):
        super().__init__(residue)

    @staticmethod
    def torsions_match(residue: Residue, phi_min: int, phi_max: int, psi_min: int, psi_max: int) -> bool:
        phi = residue.phi
        psi = residue.psi
        return phi_min < phi < phi_max and psi_min < psi < psi_max

    @abstractmethod
    def to_full_string(self) -> str:
        pass

    @abstractmethod
    def get_type_char(self) -> str:
        pass
