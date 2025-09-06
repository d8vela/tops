import re
from typing import List, Tuple

class TParser:
    """
    Parses a TOPS string in the format: Name VertexString EdgeString [Classification]
    """

    EDGE_PATTERN = re.compile(r"(\d+):(\d+)(\w)")

    def __init__(self, tops_string: str):
        self.current = tops_string
        parts = self.current.split()
        self.name = parts[0] if len(parts) > 0 else ""
        self.vertex_string = parts[1] if len(parts) > 1 else ""
        self.edge_string = parts[2] if len(parts) > 2 else ""
        self.classification = parts[3] if len(parts) > 3 else ""

    def get_vertex_string(self) -> str:
        return self.vertex_string

    def get_edges(self) -> List[Tuple[int, int, str]]:
        """
        Parses the edge string and returns a list of tuples.
        Each tuple represents an edge: (left_vertex_index, right_vertex_index, type).
        Note: Vertex indices in TOPS strings are usually 1-based, but this parser
        and the original Java returned 0-based indices from the string.
        The Topology class then uses these as 0-based indices into the vertex list.
        """
        edges = []
        for match in self.EDGE_PATTERN.finditer(self.edge_string):
            left = int(match.group(1))
            right = int(match.group(2))
            edge_type = match.group(3)
            edges.append((left, right, edge_type))
        return edges
