from __future__ import annotations
from enum import Enum
from typing import List

from .residue import Residue

class SSE:

    class Type(Enum):
        ALPHA_HELIX = "H"
        HELIX_310 = "G"
        PI_HELIX = "I"
        EXTENDED = "E"
        TURN = "T"
        ISO_BRIDGE = "B"
        S_BEND = "S"
        UNKNOWN = "U"

        @classmethod
        def from_code(cls, code: str) -> SSE.Type:
            for member in cls:
                if member.value == code:
                    return member
            return cls.UNKNOWN

    def __init__(self, pdb_index: int, sse_type: SSE.Type):
        self.sse_type = sse_type
        self.residues: List[Residue] = []
        # TODO: is this used?
        self.pdb_index = pdb_index

    def add_residue(self, residue: Residue):
        self.residues.append(residue)

    def contains_residue(self, residue_index: int) -> bool:
        for residue in self.residues:
            if residue.residue_number == residue_index:
                return True
        return False

    @property
    def start(self) -> int:
        return self.residues[0].residue_number

    def __str__(self) -> str:
        if self.residues:
            return (
                f"{self.sse_type.value} "
                f"[{self.residues[0].residue_number} - "
                f"{self.residues[-1].residue_number}]"
            )
        else:
            return f"{self.sse_type.value} []"

    def __repr__(self) -> str:
        return str(self)
