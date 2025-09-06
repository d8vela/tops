from typing import List

from .sse_graph import SSEGraph
from .chain import Chain

class Protein(SSEGraph):

    def __init__(self, name: str = ""):
        super().__init__()
        self.name = name
        self.chains: List[Chain] = []

    def add_chain(self, chain: Chain):
        self.chains.append(chain)
