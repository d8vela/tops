from __future__ import annotations
from typing import TYPE_CHECKING

from .backbone_segment import BackboneSegment
if TYPE_CHECKING:
    from .domain import Domain

class Edge:

    def __init__(self, first: BackboneSegment, second: BackboneSegment, type: str):
        self.first = first
        self.second = second
        self.type = type

    def __lt__(self, other: Edge) -> bool:
        if self.first == other.first:
            return self.second < other.second
        return self.first < other.first

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Edge):
            return NotImplemented
        return self.first == other.first and self.second == other.second

    def __hash__(self) -> int:
        return hash((self.first, self.second, self.type))

    def merge_with(self, chiral: Edge):
        if chiral.type == 'R':
            self.type = 'Z'
        else:
            self.type = 'X'

    def contained_in(self, domain: Domain) -> bool:
        return domain.contains(self.first) and domain.contains(self.second)

    def __str__(self):
        return f"{self.first.number}:{self.second.number}{self.type}"
