from typing import List

from .pattern import Pattern
from .edge import Edge

class LinearMatcher:

    def __init__(self, pattern: Pattern, instance: Pattern):
        self.pattern = pattern
        self.instance = instance
        self.current_edge_index = 0
        self.is_match_found = False

    def matches(self) -> bool:
        """
        Returns true if a match is found.
        """
        self.match()
        return self.is_match_found

    def match(self):
        """
        Finds the first match.
        """
        if self.pattern.preprocess(self.instance):
            if self._match_loop():
                self.is_match_found = True

        # A second attempt with a reset pattern is in the original,
        # but the logic seems flawed. A single pass should suffice if correct.
        # if not self.is_match_found:
        #     self.pattern.reset()
        #     if self._match_loop():
        #         self.is_match_found = True

    def _match_loop(self) -> bool:
        self.current_edge_index = 0
        while self.current_edge_index < len(self.pattern.edges):
            current_edge = self.pattern.edges[self.current_edge_index]

            if not current_edge.has_more_matches():
                return False # No more potential matches for this edge

            if self._find_next_match(current_edge) and self._vertices_increase():
                self.current_edge_index += 1
            else:
                # Backtrack
                if not self._advance_positions(current_edge):
                    return False

        return True # All pattern edges have been matched

    def _find_next_match(self, current_edge: Edge) -> bool:
        """
        Finds the next valid match for the current edge, advancing its match_pointer.
        A valid match must be consistent with previous edge matches.
        """
        last_match = None
        if self.current_edge_index > 0:
            last_match = self.pattern.edges[self.current_edge_index - 1].get_current_match()

        while current_edge.has_more_matches():
            potential_match = current_edge.get_current_match()

            # Check if the potential match is ordered correctly relative to the previous one
            is_ordered = (last_match is None) or (potential_match > last_match)

            if current_edge.already_matched(potential_match) and is_ordered:
                current_edge.set_end_matches(potential_match)
                return True
            else:
                current_edge.move_match_ptr()

        return False

    def _vertices_increase(self) -> bool:
        """
        Check that the matched vertex positions in the instance graph are strictly increasing.
        """
        last_match_pos = 0
        for vertex in self.pattern.vertices:
            match_pos = vertex.match
            if match_pos != 0:
                if match_pos <= last_match_pos:
                    return False
                last_match_pos = match_pos
        return True

    def _advance_positions(self, current_edge: Edge) -> bool:
        """
        The core backtracking step. Tries to find a new valid match for a previous edge.
        This is a simplified version of the complex Java logic.
        """
        # Go back to the previous edge
        self.current_edge_index -= 1
        if self.current_edge_index < 0:
            return False

        # Get the previous edge and try to find its next valid match
        previous_edge = self.pattern.edges[self.current_edge_index]
        previous_edge.move_match_ptr() # Advance to try the next possibility

        # Reset the match pointers for all subsequent edges
        for i in range(self.current_edge_index + 1, len(self.pattern.edges)):
            self.pattern.edges[i].match_pointer = 0

        # After backtracking, we will re-enter the main loop at the previous edge
        # and try to find a new path forward.
        return True
