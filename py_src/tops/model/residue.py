from dataclasses import dataclass
import numpy as np

@dataclass
class Residue:
    residue_name: str
    residue_number: int
    ca_position: np.ndarray
