from .model.chain import Chain as TChain
from .model.unstructured_segment import UnstructuredSegment
from .model.terminus import Terminus
from .model.domain import Domain

def to_tops_string(chain: TChain, domain: Domain = None) -> str:
    """
    Converts a translation model chain into a TOPS string.
    """
    if domain is None:
        domain = Domain(0) # Default to a single domain covering the whole chain

    name = f"{chain.label or '0'}{domain.get_id()}"

    if domain.is_empty():
        segments_in_domain = chain.backbone_segments
    else:
        segments_in_domain = domain.filter(chain.backbone_segments)

    # The original Java code adds termini here, which is a bit strange.
    # We will assume they are already present if needed.

    vertex_string = ""
    vertex_number = 0
    for segment in segments_in_domain:
        if not isinstance(segment, (UnstructuredSegment, Terminus)):
            segment.number = vertex_number
            vertex_string += segment.get_tops_symbol()
            vertex_number += 1

    edges = []
    for sheet in chain.sheets:
        edges.extend(sheet.to_tops_edges(domain))

    # Add chiralities
    edges.extend(chain.chiralities)

    edge_string = "".join(str(e) for e in sorted(edges))

    return f"{name} {vertex_string} {edge_string}"
