from __future__ import annotations
from typing import Set, List, Optional

from .hbond import HBond
from .sse import SSE

class HBondSet:

    def __init__(self):
        self.hbonds: Set[HBond] = set()
        self.start: Optional[SSE] = None
        self.end: Optional[SSE] = None

    def add_hbond(self, hbond: HBond):
        self.hbonds.add(hbond)

    def __str__(self) -> str:
        hbond_list = sorted(self.hbonds,
            key=lambda b: (b.amino_pos, b.carboxyl_pos))
        return f"{self.start}:{self.end} {hbond_list}"

    def __len__(self) -> int:
        return len(self.hbonds)
