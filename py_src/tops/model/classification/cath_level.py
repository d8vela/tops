from __future__ import annotations
from typing import List, Optional

from . import cath_level_code as clc
from .cath_number import CATHNumber
from .level_code import LevelCode

class CATHLevel:

    def __init__(self, name: clc.CathLevelCode, code: int, rep_name: Optional[str]):
        self.name = name
        self.code = code
        self.rep_name = rep_name
        self.children: List[CATHLevel] = []
        self.domain_ids: List[str] = []

        self.child_level_name = clc.D
        if self.name != clc.D:
            level_index = clc.values.index(self.name)
            if level_index + 1 < len(clc.values):
                self.child_level_name = clc.values[level_index + 1]

    def add_cath_number(self, cath_number: CATHNumber):
        if self.child_level_name == clc.D:
            self.domain_ids.append(cath_number.domain_id)
            return

        child_level_code = cath_number.get_code_for_name(self.child_level_name)
        child_level = self.get_child_level(child_level_code)

        if child_level is None:
            child_level = CATHLevel(
                self.child_level_name, child_level_code, cath_number.domain_id
            )
            self.children.append(child_level)

        child_level.add_cath_number(cath_number)

    def get_child_level(self, code: int) -> Optional[CATHLevel]:
        for child in self.children:
            if child.code == code:
                return child
        return None

    def get_highest_rep(self, cath_number: CATHNumber) -> LevelCode:
        if self.name != clc.R and self.rep_name == cath_number.domain_id:
            return self.name

        if self.child_level_name == clc.D:
            return clc.D

        child_level_code = cath_number.get_code_for_name(self.child_level_name)
        child_level = self.get_child_level(child_level_code)

        if child_level is None:
            # Should not happen if the tree is built correctly
            return clc.R
        else:
            return child_level.get_highest_rep(cath_number)

    def get_reps(self, cath_number: CATHNumber, rep_codes: List[LevelCode]):
        if self.name != clc.R and self.rep_name == cath_number.domain_id:
            rep_codes.append(self.name)

        if self.child_level_name == clc.D:
            return

        child_level_code = cath_number.get_code_for_name(self.child_level_name)
        child_level = self.get_child_level(child_level_code)

        if child_level is not None:
            child_level.get_reps(cath_number, rep_codes)

    def __str__(self):
        if self.name != clc.R:
            return f"{self.name.get_name()} {self.code} rep : {self.rep_name}"
        return "ROOT"
