from __future__ import annotations
import numpy as np

class Vertex:

    INDEX_MAP = {
        'L': 0, 'R': 1, 'P': 2, 'A': 3,
        'l': 4, 'r': 5, 'p': 6, 'a': 7
    }

    def __init__(self, type: str, p: int):
        self.type = type
        self.p = p
        self.match_pos: Vertex = None
        self.v_index = np.zeros(8, dtype=int)

    @classmethod
    def from_other(cls, other: Vertex) -> Vertex:
        new_vertex = cls(other.type, other.p)
        new_vertex.v_index = np.copy(other.v_index)
        return new_vertex

    def __lt__(self, other: Vertex) -> bool:
        return self.p < other.p

    @property
    def pos(self) -> int:
        return self.p

    @pos.setter
    def pos(self, value: int):
        self.p = value

    @property
    def match(self) -> int:
        return self.match_pos.p if self.match_pos else 0

    def set_match(self, v_to_match: Vertex):
        self.match_pos = v_to_match

    def reset_match(self):
        self.match_pos = None

    def matched_to(self, other: Vertex) -> bool:
        return self.match_pos is None or self.match_pos.p == other.p

    def set_index(self, t: str):
        if t in self.INDEX_MAP:
            self.v_index[self.INDEX_MAP[t]] += 1
        elif t == 'X':
            self.v_index[self.INDEX_MAP['L']] += 1
            self.v_index[self.INDEX_MAP['P']] += 1
        elif t == 'Z':
            self.v_index[self.INDEX_MAP['R']] += 1
            self.v_index[self.INDEX_MAP['P']] += 1
        elif t == 'x':
            self.v_index[self.INDEX_MAP['l']] += 1
            self.v_index[self.INDEX_MAP['p']] += 1
        elif t == 'z':
            self.v_index[self.INDEX_MAP['r']] += 1
            self.v_index[self.INDEX_MAP['p']] += 1

    def vertex_matches(self, vt: Vertex) -> bool:
        if self.type != vt.type:
            return False
        # Check if the connectivity of this vertex (a pattern) is a subset
        # of the connectivity of the target vertex vt.
        return all(self.v_index <= vt.v_index)

    def flip(self):
        self.type = self.type.lower() if self.type.isupper() else self.type.upper()

    def __str__(self):
        return f"{self.type}:{self.p}"

    def __repr__(self):
        return str(self)
