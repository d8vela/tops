from typing import List, Iterator, Dict
import numpy as np

from .. import geometer
from .axis import Axis
from .residue import Residue
from .hbond import HBond
from .sheet import Sheet
from .backbone_segment import BackboneSegment
from .helix import Helix
from .strand import Strand
from .unstructured_segment import UnstructuredSegment
from .terminus import Terminus
from .edge import Edge
from .domain import Domain
from tops.model import HBondSet # This is from the other model

class Chain:

    def __init__(self, label: str = ""):
        self.label = label
        self.residues: List[Residue] = []
        self.hbonds: List[HBond] = []
        self.sheets: List[Sheet] = []
        self.backbone_segments: List[BackboneSegment] = []
        self.chiralities: List[Edge] = []
        self.domains: List[Domain] = []
        self.center: np.ndarray = None
        self.type: str = None

    def __iter__(self) -> Iterator[BackboneSegment]:
        return iter(self.backbone_segments)

    def length(self) -> int:
        return len(self.residues)

    def is_dna(self) -> bool:
        return self.residues[0].is_dna() if self.residues else False

    def create_residue(self, pdb_number: int, residue_type: str) -> Residue:
        r = Residue(len(self.residues), pdb_number, residue_type)
        self.residues.append(r)
        return r

    def get_residue_by_pdb_numbering(self, pdb_residue_number: int) -> Residue:
        for r in self.residues:
            if r.pdb_number == pdb_residue_number:
                return r
        return None

    def has_residue_by_pdb_numbering(self, pdb_residue_number: int) -> bool:
        return self.get_residue_by_pdb_numbering(pdb_residue_number) is not None

    def get_residue_by_absolute_numbering(self, i: int) -> Residue:
        return self.residues[i] if i < len(self.residues) else None

    def residue_iterator(self) -> Iterator[Residue]:
        return iter(self.residues)

    def hbond_iterator(self) -> Iterator[HBond]:
        return iter(sorted(self.hbonds))

    def get_axis(self) -> Axis:
        centroids = [seg.get_axis().centroid for seg in self.backbone_segments]
        return geometer.least_square_axis(centroids)

    def calculate_torsions(self):
        if len(self.residues) < 3:
            return

        for i in range(1, len(self.residues) - 1):
            prev_res = self.residues[i-1]
            this_res = self.residues[i]
            next_res = self.residues[i+1]

            prev_C = prev_res.get_coordinates("C")
            this_N = this_res.get_coordinates("N")
            this_CA = this_res.get_coordinates("CA")
            this_C = this_res.get_coordinates("C")
            next_N = next_res.get_coordinates("N")

            if prev_C is not None and this_N is not None and this_CA is not None and this_C is not None:
                phi = geometer.torsion(prev_C, this_N, this_CA, this_C)
                this_res.phi = phi

            if this_N is not None and this_CA is not None and this_C is not None and next_N is not None:
                psi = geometer.torsion(this_N, this_CA, this_C, next_N)
                this_res.psi = psi

    def find_orientations(self):
        chain_axis = self.get_axis()
        for segment in self.backbone_segments:
            segment.determine_orientation(chain_axis)

    def to_tops_string(self, domain: Domain) -> str:
        name = f"{self.label}{domain.get_id()}"

        if domain.is_empty():
            segments_in_domain = self.backbone_segments
        else:
            segments_in_domain = domain.filter(self.backbone_segments)

        segments_in_domain.insert(0, Terminus("N Terminus", 'N'))
        segments_in_domain.append(Terminus("C Terminus", 'C'))

        vertex_string = ""
        vertex_number = 0
        for i, segment in enumerate(segments_in_domain):
            if not isinstance(segment, UnstructuredSegment):
                segment.number = vertex_number
                vertex_string += segment.get_tops_symbol()
                vertex_number += 1

        edges = []
        for sheet in self.sheets:
            edges.extend(sheet.to_tops_edges(domain))

        # This part is tricky - merging chiralities with h-bond edges
        # For now, just add them
        edges.extend(self.chiralities)

        edge_string = "".join(str(e) for e in sorted(edges))

        return f"{name} {vertex_string} {edge_string}"
