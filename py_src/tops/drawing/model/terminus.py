from .sse import SSE

class Terminus(SSE):

    def __init__(self, label: str):
        super().__init__()
        self.label = label

    def get_sse_number(self) -> int:
        # Termini don't have SSE numbers
        return -1

    def is_up(self) -> bool:
        # Termini don't have an orientation
        return False

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Terminus):
            return NotImplemented
        return self.label == other.label

    def __hash__(self):
        return hash(("Terminus", self.label))

    def __str__(self):
        return f"Terminus {self.label}"
