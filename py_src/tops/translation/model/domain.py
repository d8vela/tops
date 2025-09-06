from __future__ import annotations
from typing import List, TYPE_CHECKING

from .domain_segment import DomainSegment

if TYPE_CHECKING:
    from .backbone_segment import BackboneSegment

class Domain:

    def __init__(self, number: int):
        self.number = number
        self.segments: List[DomainSegment] = []

    def is_empty(self) -> bool:
        return not self.segments

    def get_id(self) -> str:
        return str(self.number)

    def add_segment(self, start: int, end: int):
        self.segments.append(DomainSegment(start, end))

    def contains(self, backbone_segment: BackboneSegment) -> bool:
        if self.is_empty():
            return True
        return any(s.contains(backbone_segment) for s in self.segments)

    def filter(self, backbone_segments: List[BackboneSegment]) -> List[BackboneSegment]:
        segments_in_domain = []
        for segment in self.segments:
            segments_in_domain.extend(segment.filter(backbone_segments))
        return segments_in_domain

    def __str__(self):
        return f"{self.number} " + " ".join(map(str, self.segments))
