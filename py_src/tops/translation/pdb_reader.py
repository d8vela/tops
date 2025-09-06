from .model.protein import Protein
from .model.chain import Chain
from .model.residue import Residue

def read_pdb(filepath: str) -> Protein:
    """
    Reads a PDB file and returns a Protein object from the translation model.
    """
    atom_records = []
    pdb_id = "Unknown"
    with open(filepath) as f:
        for line in f:
            if line.startswith("HEADER"):
                pdb_id = line[62:66].strip()
            elif line.startswith("ATOM"):
                atom_records.append(line)

    protein = Protein(pdb_id)
    current_chain = None

    for atom_record in atom_records:
        new_chain = _parse_record(atom_record, current_chain)
        if new_chain is not current_chain:
            protein.add_chain(new_chain)
            current_chain = new_chain

    return protein

def _parse_record(atom_record: str, chain: Chain) -> Chain:
    """
    Parses a single ATOM record.
    """
    # Based on PDB format V3.3
    # https://www.wwpdb.org/documentation/file-format-content/format33/sect9.html#ATOM
    atom_type = atom_record[12:16].strip()
    residue_type = atom_record[17:20].strip()
    chain_label = atom_record[21:22].strip()
    residue_number = int(atom_record[22:26].strip())
    coords_str = atom_record[30:54].strip()

    if chain is None or chain_label != chain.label:
        chain = Chain(chain_label)

    residue = chain.get_residue_by_pdb_numbering(residue_number)
    if residue is None:
        residue = chain.create_residue(residue_number, residue_type)

    residue.set_atom_from_string(atom_type, coords_str)

    return chain
