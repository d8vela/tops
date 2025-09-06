from __future__ import annotations
from typing import List

from .vertex import Vertex

class Edge:

    def __init__(self, left: Vertex, right: Vertex, type: str):
        self.left = left
        self.right = right
        self.type = type
        self.s1 = 0
        self.s2 = 0
        self.e1 = 0
        self.e2 = 0
        self.match_list: List[Edge] = []
        self.match_pointer = 0
        self.range_minimum = -1
        self.range_maximum = -1
        self.moved = False

    def range_matches(self, other_edge_or_left: Edge | int, right: int = None) -> bool:
        if isinstance(other_edge_or_left, Edge):
            left_pos = other_edge_or_left.left.pos
            right_pos = other_edge_or_left.right.pos
        else:
            left_pos = other_edge_or_left
            right_pos = right

        intermediate_vertices = (right_pos - left_pos) - 1
        min_matches = (self.range_minimum == -1 or
                       intermediate_vertices >= self.range_minimum)
        max_matches = (self.range_maximum == -1 or
                       intermediate_vertices <= self.range_maximum)
        return min_matches and max_matches

    def is_hbond(self) -> bool:
        return (self.type in "APZX" and
                self.left.type.upper() == 'E')

    def is_chiral(self) -> bool:
        return self.type in "RLZX"

    def matches(self, te: Edge) -> bool:
        # Label match check
        if self.type != te.type:
            if self.type == 'P' and te.type not in "ZX":
                return False
            elif self.type == 'R' and te.type != 'Z':
                return False
            elif self.type == 'L' and te.type != 'X':
                return False
            elif self.type in "AZX":
                return False

        # Index match check
        if not (self.s1 <= te.s1 and self.s2 <= te.s2 and
                self.e1 <= te.e1 and self.e2 <= te.e2):
            return False

        # Vertex match check
        return (self.left.vertex_matches(te.left) and
                self.right.vertex_matches(te.right))

    def already_matched(self, t: Edge) -> bool:
        return self.left.matched_to(t.left) and self.right.matched_to(t.right)

    def add_match(self, e_to_add: Edge):
        self.match_list.append(e_to_add)

    def set_end_matches(self, curr: Edge):
        self.left.set_match(curr.left)
        self.right.set_match(curr.right)

    def get_current_match(self) -> Edge:
        return self.match_list[self.match_pointer]

    def has_more_matches(self) -> bool:
        return self.match_pointer < len(self.match_list)

    def move_match_ptr(self):
        self.match_pointer += 1

    def reset(self):
        self.match_list = []
        self.match_pointer = 0

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Edge):
            return NotImplemented
        return self.left.p == other.left.p and self.right.p == other.right.p

    def __lt__(self, other: Edge) -> bool:
        if self.left.p == other.left.p:
            return self.right.p < other.right.p
        return self.left.p < other.left.p

    def __hash__(self) -> int:
        return hash((self.left, self.right))

    def __str__(self):
        return f"{self.left.p}:{self.right.p}{self.type}"

    def __repr__(self):
        return str(self)
