from .repetitive_structure import RepetitiveStructure
from .residue import Residue
from .hbond import HBond

class Strand(RepetitiveStructure):
    PHI_MIN = -170
    PHI_MAX = -60
    PSI_MIN = 110
    PSI_MAX = 180

    def __init__(self, residue: Residue = None):
        super().__init__(residue)

    def get_type_char(self) -> str:
        return 'E'

    @staticmethod
    def torsions_match(residue: Residue) -> bool:
        return RepetitiveStructure.torsions_match(
            residue, Strand.PHI_MIN, Strand.PHI_MAX, Strand.PSI_MIN, Strand.PSI_MAX
        )

    @staticmethod
    def hbonds_match(residue: Residue) -> bool:
        return any(h.has_sheet_residue_separation() for h in residue.get_hbond_iterator())

    def __str__(self):
        return f"Strand : {self.first_residue()} - {self.last_residue()}"

    def to_full_string(self) -> str:
        return f"Strand : {self.orientation} {self.first_residue()} - {self.last_residue()} {self.get_axis()}"
