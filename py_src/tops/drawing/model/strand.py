from .sse import SSE

class Strand(SSE):

    def __init__(self, sse_number: int, is_up: bool):
        super().__init__()
        self.sse_number = sse_number
        self._is_up = is_up

    def get_sse_number(self) -> int:
        return self.sse_number

    def is_up(self) -> bool:
        return self._is_up

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Strand):
            return NotImplemented
        return self.sse_number == other.sse_number

    def __hash__(self):
        return hash(("Strand", self.sse_number))

    def __str__(self):
        return f"Strand {self.sse_number}({self.string_range})"
