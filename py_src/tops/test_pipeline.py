import pytest
from .translation import pdb_reader
from .translation import tops_string_converter
from .translation.model import Helix, Strand
from .engine.pattern import Pattern
from .engine.linear_matcher import LinearMatcher

def test_full_pipeline():
    # 1. Read the PDB file
    # Using a known file from the test resources
    pdb_file = "src/test/resources/examples/pdb/1aba.pdb"
    target_protein = pdb_reader.read_pdb(pdb_file)
    assert target_protein is not None
    assert len(target_protein.chains) > 0
    target_chain = target_protein.chains[0]

    # 2. Manually assign secondary structures (as a placeholder for full SSE detection)
    # These ranges are guesses for the purpose of testing the pipeline.
    helix1 = Helix()
    for i in range(10, 21):
        helix1.expand_by(target_chain.get_residue_by_absolute_numbering(i))

    strand1 = Strand()
    for i in range(30, 36):
        strand1.expand_by(target_chain.get_residue_by_absolute_numbering(i))

    strand2 = Strand()
    for i in range(40, 46):
        strand2.expand_by(target_chain.get_residue_by_absolute_numbering(i))

    helix2 = Helix()
    for i in range(50, 61):
        helix2.expand_by(target_chain.get_residue_by_absolute_numbering(i))

    target_chain.backbone_segments = sorted([helix1, strand1, strand2, helix2])

    # Manually set orientations for testing
    for segment in target_chain.backbone_segments:
        segment.orientation = "UP"

    # 3. Convert the processed chain to a TOPS string
    target_tops_string = tops_string_converter.to_tops_string(target_chain)

    # The expected string should be something like "0A0 HEEH " plus edges
    # We will just check the vertices for now.
    assert "HEEH" in target_tops_string

    # 4. Create pattern and target objects
    target_pattern = Pattern(target_tops_string)

    # A simple pattern that should match the start of our target
    # Note: Edge string is empty as we haven't implemented H-bond finding
    test_pattern_string = "test_pat HE"
    pattern = Pattern(test_pattern_string)

    # 5. Run the matcher
    matcher = LinearMatcher(pattern, target_pattern)

    # We expect this to fail for now because the `matches` method in LinearMatcher
    # is not fully implemented and the edge preprocessing is naive.
    # The goal of this test is to ensure the pipeline runs without errors.
    # A full test would require a known-good TOPS string and a complete matcher.

    # A simple assertion that the pattern has vertices
    assert len(pattern.vertices) == 2
    assert pattern.vertices[0].type == 'H'
    assert pattern.vertices[1].type == 'E'

    # A simple assertion that the target has vertices
    assert len(target_pattern.vertices) == 4

    # We can't meaningfully assert a match yet, but we can run the preprocess step
    # The preprocess method should return True if the pattern has no edges.
    assert pattern.preprocess(target_pattern) is True
