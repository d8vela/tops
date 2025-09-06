from .sse_graph import SSEGraph

class Chain(SSEGraph):

    def __init__(self, name: str):
        super().__init__()
        self.name = name
