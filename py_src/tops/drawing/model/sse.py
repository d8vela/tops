from __future__ import annotations
from abc import ABC, abstractmethod

class SSE(ABC):

    def __init__(self):
        self.start = 0
        self.end = 0

    @property
    def string_range(self) -> str:
        return f"{self.start}-{self.end}"

    @abstractmethod
    def is_up(self) -> bool:
        pass

    def is_parallel_to(self, other: SSE) -> bool:
        return (self.is_up() and other.is_up()) or \
               (not self.is_up() and not other.is_up())

    @abstractmethod
    def get_sse_number(self) -> int:
        pass

    def is_number(self, n: int) -> bool:
        return self.get_sse_number() == n

    @abstractmethod
    def __eq__(self, other: object) -> bool:
        pass
