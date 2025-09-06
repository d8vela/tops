from __future__ import annotations
from typing import List

from .tparser import TParser
from .vertex import Vertex
from .edge import Edge

class Pattern:

    def __init__(self, tops_string: str = None):
        self.name = "pattern"
        self.vertices: List[Vertex] = []
        self.edges: List[Edge] = []
        self.classification = ""

        if tops_string:
            self._parse(tops_string)
            self._set_indices()

    def _parse(self, tops_string: str):
        parser = TParser(tops_string)
        self.name = parser.name
        self.classification = parser.classification

        vertex_chars = parser.get_vertices()
        for i, v_char in enumerate(vertex_chars):
            self.vertices.append(Vertex(v_char, i))

        edge_defs = parser.get_edges()
        for left_idx, right_idx, edge_type in edge_defs:
            if left_idx < len(self.vertices) and right_idx < len(self.vertices):
                left_vertex = self.vertices[left_idx]
                right_vertex = self.vertices[right_idx]

                # Update vertex connectivity index
                left_vertex.set_index(edge_type.lower())
                right_vertex.set_index(edge_type)

                self.edges.append(Edge(left_vertex, right_vertex, edge_type))

        self.edges.sort()

    def _set_indices(self):
        """
        Calculates the edge signatures (s1, s2, e1, e2) by comparing all pairs of edges.
        """
        for i in range(len(self.edges)):
            ei = self.edges[i]
            il = ei.left.p
            ir = ei.right.p
            for j in range(i + 1, len(self.edges)):
                ej = self.edges[j]
                jl = ej.left.p
                jr = ej.right.p
                if il == jl:
                    ei.s2 += 1
                    ej.s1 += 1
                if ir == jl:
                    ei.e1 += 1
                    ej.s1 += 1
                if ir == jr:
                    ei.e1 += 1
                    ej.e1 += 1

    def preprocess(self, target: Pattern) -> bool:
        """
        Finds all possible matches for each edge in this pattern against a target pattern.
        This is a crucial filtering step before the main matching algorithm.
        """
        if len(self.edges) > len(target.edges):
            return False

        for p_edge in self.edges:
            found_match_for_edge = False
            for t_edge in target.edges:
                if p_edge.matches(t_edge):
                    p_edge.add_match(t_edge)
                    found_match_for_edge = True

            if not found_match_for_edge:
                return False # No matches found for this pattern edge, so no overall match is possible

        return True

    def get_matches(self) -> List[int]:
        # Return the match positions for each vertex (ignoring N and C termini if they exist)
        # This assumes vertices are matched in order.
        # A more robust implementation might need a map if vertices are not just 'N', 'C' and sequence.
        start_index = 1 if self.vertices and self.vertices[0].type == 'N' else 0
        end_index = len(self.vertices) - 1 if self.vertices and self.vertices[-1].type == 'C' else len(self.vertices)

        matches = []
        for i in range(start_index, end_index):
            matches.append(self.vertices[i].match)
        return matches

    def reset(self):
        for edge in self.edges:
            edge.reset()
        for vertex in self.vertices:
            vertex.reset_match()

    def __str__(self):
        vertex_str = "".join(v.type for v in self.vertices)
        edge_str = "".join(map(str, self.edges))
        return f"{self.name} {vertex_str} {edge_str}"

    def __len__(self):
        return len(self.vertices)
