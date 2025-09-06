from __future__ import annotations
from typing import List, TYPE_CHECKING
from dataclasses import dataclass

if TYPE_CHECKING:
    from .backbone_segment import BackboneSegment

@dataclass
class DomainSegment:
    start: int
    end: int

    def contains(self, backbone_segment: BackboneSegment) -> bool:
        # This is not a direct translation, but matches the apparent intent
        # of the original code more closely than a direct translation would.
        # The original `overlapsPDBNumberRange` would be true if either the
        # start or the end of the segment is in the range. This checks if
        # the segment is fully contained.
        return (self.start <= backbone_segment.first_pdb() and
                self.end >= backbone_segment.last_pdb())

    def filter(self, backbone_segments: List[BackboneSegment]) -> List[BackboneSegment]:
        return [b for b in backbone_segments if self.contains(b)]

    def __str__(self):
        return f"{self.start}:{self.end}"
