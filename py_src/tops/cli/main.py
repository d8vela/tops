import argparse

from ..translation import pdb_reader
from ..translation import tops_string_converter
from ..engine.pattern import Pattern
from ..engine.linear_matcher import LinearMatcher

def main():
    parser = argparse.ArgumentParser(description="TOPS pattern matcher.")
    parser.add_argument("-p", "--pattern", required=True, help="Input pattern in TOPS string format.")
    parser.add_argument("-i", "--input", required=True, help="Input PDB file.")
    # In the future, we might need to specify which chain to use
    # parser.add_argument("-c", "--chain", default="A", help="Chain to use from the PDB file.")
    args = parser.parse_args()

    # 1. Create the pattern object from the input string
    pattern = Pattern(args.pattern)
    print(f"Pattern: {pattern}")

    # 2. Read the PDB file and create the target protein model
    # NOTE: This is a simplified pipeline. A full implementation would need to
    # run the secondary structure detection, H-bond analysis, etc.
    # For now, we assume the `pdb_reader` and `tops_string_converter` are sufficient
    # to get a basic TOPS string for demonstration.
    try:
        target_protein = pdb_reader.read_pdb(args.input)
    except FileNotFoundError:
        print(f"Error: PDB file not found at {args.input}")
        return
    except Exception as e:
        print(f"An error occurred while reading the PDB file: {e}")
        return

    if not target_protein.chains:
        print("No chains found in the PDB file.")
        return

    # 3. Convert the first chain of the target protein to a TOPS string
    # A more complete CLI would allow selecting a chain.
    target_chain = target_protein.chains[0]

    # This is a placeholder for the complex processing that would happen here
    # to fully populate the chain with SSEs, sheets, etc.
    # For now, we rely on the `to_tops_string` to do a basic conversion.
    target_tops_string = tops_string_converter.to_tops_string(target_chain)

    # 4. Create the target pattern object
    target = Pattern(target_tops_string)
    print(f"Target: {target}")

    # 5. Run the matcher
    print("\nMatching...")
    matcher = LinearMatcher(pattern, target)
    if matcher.matches():
        print("Match found!")
        print(f"Correspondence: {pattern.get_matches()}")
    else:
        print("No match found.")

if __name__ == "__main__":
    main()
