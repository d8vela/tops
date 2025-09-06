from dataclasses import dataclass
from . import cath_level_code as clc

@dataclass
class CATHNumber:
    class_number: int
    architecture_number: int
    topology_number: int
    homology_number: int
    s35: int
    s95: int
    s100: int
    domain_id: str

    def get_code_for_name(self, name: clc.CathLevelCode) -> int:
        if name == clc.C:
            return self.class_number
        elif name == clc.A:
            return self.architecture_number
        elif name == clc.T:
            return self.topology_number
        elif name == clc.H:
            return self.homology_number
        elif name == clc.S:
            return self.s35
        elif name == clc.O:
            return self.s95
        elif name == clc.L:
            return self.s100
        else:
            return -1

    def get_full_code(self) -> str:
        return (
            f"{self.class_number}."
            f"{self.architecture_number}."
            f"{self.topology_number}."
            f"{self.homology_number}."
            f"{self.s35}."
            f"{self.s95}."
            f"{self.s100}"
        )

    def __str__(self) -> str:
        return f"{self.get_full_code()} {self.domain_id}"
