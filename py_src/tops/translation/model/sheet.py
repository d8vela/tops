from __future__ import annotations
import logging
from typing import Dict, List, Iterator
from collections import defaultdict
import numpy as np

from .backbone_segment import BackboneSegment
from .axis import Axis
from .edge import Edge
from .domain import Domain

class Sheet:

    def __init__(self, number: int, first: BackboneSegment = None, second: BackboneSegment = None):
        self.log = logging.getLogger(self.__class__.__name__)
        self.number = number
        self.strand_map: Dict[BackboneSegment, List[BackboneSegment]] = defaultdict(list)
        self.axis: Axis = None
        if first and second:
            self.add_pair(first, second)

    def add_pair(self, first: BackboneSegment, second: BackboneSegment):
        if first < second:
            self.strand_map[first].append(second)
        else:
            self.strand_map[second].append(first)

    def get_partners(self, key: BackboneSegment) -> List[BackboneSegment]:
        return self.strand_map.get(key, [])

    def calculate_centroid(self) -> np.ndarray:
        centers = [s.get_axis().centroid for s in self.strand_map.keys()]
        return np.mean(centers, axis=0)

    def __iter__(self) -> Iterator[BackboneSegment]:
        return iter(self.strand_map.keys())

    def chain_order_iterator(self) -> Iterator[BackboneSegment]:
        chain_order = set(self.strand_map.keys())
        for partners in self.strand_map.values():
            chain_order.update(partners)
        return iter(sorted(list(chain_order)))

    def contains(self, strand: BackboneSegment) -> bool:
        if strand in self.strand_map:
            return True
        for partners in self.strand_map.values():
            if strand in partners:
                return True
        return False

    def assign_orientations_to_strands(self):
        sheet_vector = np.zeros(3)
        for strand in self:
            if strand.orientation == "None":
                strand.orientation = "UP"

            for partner in self.get_partners(strand):
                self._assign_orientations(strand, partner)

                # Add to the average vector, or subtract if DOWN
                if partner.orientation == "UP":
                    sheet_vector += partner.get_axis().axis_vector
                else:
                    sheet_vector -= partner.get_axis().axis_vector
                self.log.info(f"orientation {strand} -> {partner}")

        norm = np.linalg.norm(sheet_vector)
        if norm > 0:
            sheet_vector /= norm

        self.axis = Axis(self.calculate_centroid(), sheet_vector)

    def _assign_orientations(self, strand: BackboneSegment, partner: BackboneSegment):
        relative_orientation = strand.get_relative_orientation(partner)
        if relative_orientation == 'P':
            if strand.orientation != "None":
                partner.orientation = strand.orientation
            elif partner.orientation != "None":
                strand.orientation = partner.orientation
            else:
                self.log.info(f"No orientation known for {strand} and {partner}")
        else: # Antiparallel
            if strand.orientation == "UP":
                partner.orientation = "DOWN"
            elif strand.orientation == "DOWN":
                partner.orientation = "UP"
            elif partner.orientation == "UP":
                strand.orientation = "DOWN"
            elif partner.orientation == "DOWN":
                strand.orientation = "UP"
            else:
                self.log.info(f"No orientation known for {strand} and {partner}")

    def to_tops_edges(self, domain: Domain) -> List[Edge]:
        edges = []
        seen_pairs = set()

        for strand, partners in self.strand_map.items():
            if not domain.contains(strand):
                continue

            for partner in partners:
                if not domain.contains(partner):
                    continue

                # Ensure we only process each pair once
                if strand < partner:
                    s1, s2 = strand, partner
                else:
                    s1, s2 = partner, strand

                if (s1, s2) in seen_pairs:
                    continue
                seen_pairs.add((s1, s2))

                relative_orientation = s1.get_relative_orientation(s2)
                edges.append(Edge(s1, s2, relative_orientation))

        return edges

    def __str__(self):
        parts = [f"Sheet ({self.number}) ["]
        for strand, partners in self.strand_map.items():
            parts.append(f"\t{strand} -> {partners}")
        parts.append("]")
        return "\n".join(parts)
