import re
from typing import Dict, List

from . import cath_level_code as clc
from .cath_level import CATHLevel
from .cath_number import CATHNumber
from .classification_tree import ClassificationTree
from .level_code import LevelCode


class CATHTree(ClassificationTree):

    def __init__(self):
        self.root = CATHLevel(clc.R, 0, None)
        self.domain_cath_number_map: Dict[str, CATHNumber] = {}

    def add_cath_number(self, cath_number: CATHNumber):
        self.root.add_cath_number(cath_number)
        self.domain_cath_number_map[cath_number.domain_id] = cath_number

    def remove_domain_id(self, domain_id: str):
        if domain_id in self.domain_cath_number_map:
            del self.domain_cath_number_map[domain_id]

    def get_number_for_domain_id(self, domain_id: str) -> str:
        cath_number = self.domain_cath_number_map.get(domain_id)
        if cath_number:
            return cath_number.get_full_code()
        return ""

    def is_domain_id_in_tree(self, domain_id: str) -> bool:
        return domain_id in self.domain_cath_number_map

    def get_highest_rep(self, domain_id: str) -> LevelCode:
        cath_number = self.domain_cath_number_map[domain_id]
        return self.root.get_highest_rep(cath_number)

    def get_reps(self, domain_id: str) -> List[LevelCode]:
        cath_number = self.domain_cath_number_map[domain_id]
        rep_codes: List[LevelCode] = []
        self.root.get_reps(cath_number, rep_codes)
        return rep_codes

    @classmethod
    def from_file(cls, filepath: str) -> "CATHTree":
        tree = CATHTree()
        line_pattern = re.compile(
            r"^(.{7})\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d).+$"
        )
        with open(filepath) as f:
            for line in f:
                match = line_pattern.match(line)
                if match:
                    cath_number = CATHNumber(
                        class_number=int(match.group(2)),
                        architecture_number=int(match.group(3)),
                        topology_number=int(match.group(4)),
                        homology_number=int(match.group(5)),
                        s35=int(match.group(6)),
                        s95=int(match.group(7)),
                        s100=int(match.group(8)),
                        domain_id=match.group(1),
                    )
                    tree.add_cath_number(cath_number)
        return tree
