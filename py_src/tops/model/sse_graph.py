from typing import List

from .sse import SSE
from .hbond_set import HBondSet

class SSEGraph:

    def __init__(self):
        self.sses: List[SSE] = []
        self.hbond_sets: List[HBondSet] = []

    def add_sse(self, sse: SSE):
        self.sses.append(sse)

    def add_hbond_set(self, hbond_set: HBondSet):
        self.hbond_sets.append(hbond_set)

    def add_hbond_sets(self, hbond_sets: List[HBondSet]):
        self.hbond_sets.extend(hbond_sets)
