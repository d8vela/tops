from .repetitive_structure import RepetitiveStructure
from .residue import Residue
from .hbond import HBond

class Helix(RepetitiveStructure):
    PHI_MIN = -110
    PHI_MAX = -30
    PSI_MIN = -80
    PSI_MAX = -20

    def __init__(self, residue: Residue = None):
        super().__init__(residue)

    def get_type_char(self) -> str:
        # Note: The original returned H/h based on orientation.
        # The base class now handles this via get_tops_symbol.
        return 'H'

    @staticmethod
    def torsions_match(residue: Residue) -> bool:
        return RepetitiveStructure.torsions_match(
            residue, Helix.PHI_MIN, Helix.PHI_MAX, Helix.PSI_MIN, Helix.PSI_MAX
        )

    @staticmethod
    def hbonds_match(residue: Residue) -> bool:
        return any(h.has_helix_residue_separation() for h in residue.get_hbond_iterator())

    def __str__(self):
        return f"Helix : {self.first_residue()} - {self.last_residue()}"

    def to_full_string(self) -> str:
        return f"Helix : {self.orientation} {self.first_residue()} - {self.last_residue()} {self.get_axis()}"
