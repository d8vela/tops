from tops.model import Protein, Chain, SSE, HBond, HBondSet
from .model import Protein as TProtein
from .model import Chain as TChain
from .model import Helix as THelix
from .model import Strand as TStrand
from .model import Terminus as TTerminus
from .model import UnstructuredSegment as TUnstructuredSegment

def convert_protein(translation_protein: TProtein) -> Protein:
    """
    Converts a protein from the translation model to the main data model.
    """
    main_model_protein = Protein(translation_protein.id)
    for t_chain in translation_protein:
        main_model_chain = convert_chain(t_chain)
        main_model_protein.add_chain(main_model_chain)
    return main_model_protein


def convert_chain(t_chain: TChain) -> Chain:
    """
    Converts a chain from the translation model to the main data model.
    """
    main_model_chain = Chain(t_chain.label)

    # Map from translation model segments to main model SSEs
    segment_sse_map = {}

    # First, create the SSEs
    for i, segment in enumerate(t_chain):
        if isinstance(segment, (TUnstructuredSegment, TTerminus)):
            continue

        sse_type = None
        if isinstance(segment, THelix):
            sse_type = SSE.Type.ALPHA_HELIX
        elif isinstance(segment, TStrand):
            sse_type = SSE.Type.EXTENDED

        if sse_type:
            sse = SSE(i, sse_type)
            # A more complete implementation would copy residue info
            main_model_chain.add_sse(sse)
            segment_sse_map[segment] = sse

    # Second, create the H-bond sets from the sheets
    for sheet in t_chain.sheets:
        for t_edge in sheet.to_tops_edges(t_chain.domains[0] if t_chain.domains else None):
            sse1 = segment_sse_map.get(t_edge.first)
            sse2 = segment_sse_map.get(t_edge.second)

            if sse1 and sse2:
                # This is a simplification. The original model is more complex.
                # A real implementation would need to look at the underlying
                # residue-level H-bonds.
                hbond_set = HBondSet()
                hbond_set.start = sse1
                hbond_set.end = sse2
                # We don't have residue-level h-bonds here, so we can't populate them.
                main_model_chain.add_hbond_set(hbond_set)

    return main_model_chain
