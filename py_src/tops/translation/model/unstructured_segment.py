from .backbone_segment import BackboneSegment
from .residue import Residue

class UnstructuredSegment(BackboneSegment):

    def __init__(self, residue: Residue = None):
        super().__init__(residue)

    def get_type_char(self) -> str:
        return 'U'

    def __str__(self):
        return f"Unstructured from {self.first_pdb()} to {self.last_pdb()}"

    def to_full_string(self) -> str:
        return str(self)
